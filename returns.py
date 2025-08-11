import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
import statsmodels.api as sm
import matplotlib.dates as mdates


# -----------------------------
# 1. Define sector ETFs & stocks
# -----------------------------
sector_lists = {
    "Technology": ["XLK"],
    "Finance": ["XLF"],
    "Healthcare": ["XLV"],
    "Consumer Discretionary": ["XLY"],
    "Consumer Staples": ["XLP"],
    "Energy": ["XLE"],
    "Materials": ["XLB"],
    "Industrials": ["XLI"],
    "Real Estate": ["XLRE"],
    "Utilities": ["XLU"],
    "Communication Services": ["XLC"]
}
# sector_lists = {
#     "Value": ["IWD"],
#     "Growth": ["IWF"]
# }
# -----------------------------
# 2. Download and preprocess data
# -----------------------------
all_etfs = [etf for etfs in sector_lists.values() for etf in etfs]
data = yf.download(all_etfs, period="5y", auto_adjust=True)
data = data['Close']
print(f"Using {len(data.columns)} ETFs after filtering.")

# Compute daily returns for ETFs
returns = data.pct_change().dropna()

# Standardize ETF returns for PCA input
returns_std = (returns - returns.mean()) / returns.std()

# -----------------------------
# 3. PCA
# -----------------------------
pca = PCA()
Y = pca.fit_transform(returns_std)  # Scores
V = pca.components_.T               # Loadings

# -----------------------------
# 4. Plot Y (scores) & V (loadings) with axes
# -----------------------------
plt.figure(figsize=(12,6))
for i in range(Y.shape[1]):
    plt.plot(returns_std.index, Y[:, i], label=f'PC{i+1} Score')
plt.title("PC Scores (Y) - All PCs")
plt.xlabel("Date")
plt.ylabel("Score Value")
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
plt.bar(range(len(V[:,0])), V[:,0])
plt.title("PC1 Loadings (V)")
plt.xlabel("ETF Index")
plt.ylabel("Loading Value")
plt.xticks(range(len(data.columns)), data.columns, rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 5. Identify which PC represents market movement
# We'll check PC1 explained variance ratio and loadings signs
explained_var = pca.explained_variance_ratio_
print(f"Explained variance by PC1: {explained_var[0]:.2%}")

# Heuristic: PC1 often represents overall market movement if loadings mostly have the same sign
loadings_signs = np.sign(V[:,0])
if (loadings_signs == loadings_signs[0]).all():
    print("PC1 likely represents overall market movement (all loadings have the same sign).")
else:
    print("PC1 may not represent overall market movement (mixed loading signs).")

# -----------------------------
# 6. Correlation and Regression simplification
# -----------------------------
pc_df = pd.DataFrame(Y, index=returns_std.index,
                     columns=[f"PC{i+1}" for i in range(Y.shape[1])])

print("\nCorrelation (R^2) between PCs and sector ETFs:")
r2_threshold = 0.4  # Define what counts as a 'high' R^2
print("\nTop 3 PCs by R² for each ETF:")

for etf in returns.columns:
    y = returns[etf].loc[pc_df.index]
    r2_list = []
    for pc in pc_df.columns:
        X = sm.add_constant(pc_df[pc])
        model = sm.OLS(y, X).fit()
        r2_list.append((pc, model.rsquared))
    # Sort descending by R²
    r2_list.sort(key=lambda x: x[1], reverse=True)

    print(f"\nETF {etf}:")
    for pc, r2 in r2_list[:3]:
        print(f"  {pc} with R² = {r2:.2f}")


print("\nSummary:")
print(f"PC1 explains {explained_var[0]:.2%} of variance and " +
      ("likely" if (loadings_signs == loadings_signs[0]).all() else "may not") +
      " represent overall market movement.")


def plot_pca_r2_over_time(returns, sector_lists, window_size=63, etfs_to_plot=None, num_graphs=3):
    """
    Same as before but titles show sector name + ETF ticker.

    Parameters:
    - returns: pd.DataFrame of daily returns (indexed by date)
    - sector_lists: dict mapping sector names to list of ETF tickers
    - window_size: int, window length in trading days
    - etfs_to_plot: list of ETFs to plot, default first `num_graphs`
    - num_graphs: int, number of ETF graphs to produce (default 3)
    """
    # Create ticker -> sector name lookup
    ticker_to_sector = {}
    for sector, tickers in sector_lists.items():
        for ticker in tickers:
            ticker_to_sector[ticker] = sector

    total_windows = len(returns) // window_size
    if etfs_to_plot is None:
        etfs_to_plot = returns.columns[:num_graphs]
    else:
        etfs_to_plot = etfs_to_plot[:num_graphs]

    r2_over_time = {etf: {f'PC{i + 1}': [] for i in range(len(returns.columns))} for etf in etfs_to_plot}
    window_dates = []

    for w in range(total_windows):
        start = w * window_size
        end = start + window_size
        window_returns = returns.iloc[start:end]
        window_returns_std = (window_returns - window_returns.mean()) / window_returns.std()

        pca = PCA()
        Y = pca.fit_transform(window_returns_std)
        pc_df = pd.DataFrame(Y, index=window_returns_std.index,
                             columns=[f'PC{i + 1}' for i in range(Y.shape[1])])

        mid_date = window_returns_std.index[window_size // 2]
        window_dates.append(mid_date)

        for etf in etfs_to_plot:
            y = window_returns[etf].loc[pc_df.index]
            for pc in pc_df.columns:
                X = sm.add_constant(pc_df[pc])
                model = sm.OLS(y, X).fit()
                r2_over_time[etf][pc].append(model.rsquared)

    for etf in etfs_to_plot:
        sector_name = ticker_to_sector.get(etf, "Unknown Sector")
        plt.figure(figsize=(12, 5))
        for pc in r2_over_time[etf]:
            plt.plot(window_dates, r2_over_time[etf][pc], marker='o', label=pc)
        plt.title(f"{sector_name} ({etf}) — R² over time vs PCs")
        plt.xlabel("Date")
        plt.ylabel("R²")
        plt.ylim(0, 1)
        plt.legend(title="PC")
        plt.grid(True)
        plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        plt.gca().xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

plot_pca_r2_over_time(returns, sector_lists, window_size=63, num_graphs=11)
