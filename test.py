import numpy as np
import pandas as pd
import statsmodels.api as sm
import yfinance as yf
import matplotlib.pyplot as plt
import tickers
from scipy.stats import pearsonr

from sklearn.decomposition import PCA

from tickers import tech_stocks, finance_stocks, healthcare_stocks, consumer_discretionary_stocks, consumer_staples_stocks, energy_stocks, materials_stocks, industrials_stocks, utilities_stocks, comm_services_stocks

"""Open (price at market open)

High (highest price that day)

Low (lowest price that day)

Close (price at market close)

Volume (number of shares traded)"""
# head is first 5 dates (rows) tail is last 5 dates


#close_prices = data['Close']
#close_prices = close_prices.dropna(axis=1)
#returns = close_prices.pct_change().dropna()
#dropna drops missing values
#.pct_change calculates the percentage change between each day

#print(close_prices)


#PCA - technique used to reduce the dimensionality of a dataset while preserving as much variance as possible.
# It transforms your original variables into a new set of variables called principal components
#PC - uncorrelated (orthogonal) vectors ordered from most (smallest eigenvalue) to least (largest eigenvalue) variaence captured
# def calculate_pca(close_price_matrix):
#     """
#     steps:
#     given matrix (i,j) with rows are dates and cols are stocks with (i,j) = price at close at the date
#     calculate mean of each stock column
#     subtract mean of the columns from each entry in the column to get centered data matrix X
#     calculate covariance matrix:
#     COV(i,j) = 1/(n-1) times X^T X
#
#     covarience matrix is a square matrix with diagonal entries as variances of each stock
#
#     calculate eigenvalues and eigenvectors
#     sort eigenvectors by eigenvalues highest to lowest
#     get eigenvector matrix V
#     project data onto principal components Y = X x V
#
#     Y: each row is a day, each column is a principal component score for the day, each PC column represents a different pattern explaining varience with
#     the first column usually indicating overall market movement (largest source of variation)
#     The scores tell you how much each principal component is "active" or present on a given day
#
#
#     for eigen vector matrix (stocks (rows) PC(cols))
#     ach eigenvector shows the weights or loadings of each original stock on that principal component
#
#
#     """
#     rows, cols = close_price_matrix.shape
#     average_matrix = np.zeros((rows,cols))
#     for i in range(cols):
#         col_mean = np.mean(close_price_matrix[:, i])
#         for j in range(rows):
#             average_matrix[j, i] = col_mean
#
#     X = close_price_matrix - average_matrix
#
#     covariance_matrix = np.cov(X.T)
#     eigenvalues, eigenvectors = np.linalg.eigh(covariance_matrix)
#     #sort eigenvectors by eigenvalues highest to lowest
#     sorted_indices = np.argsort(eigenvalues)[::-1]
#     sorted_eigenvalues = eigenvalues[sorted_indices]
#     sorted_eigenvectors = eigenvectors[:, sorted_indices]
#     Y = np.dot(X, sorted_eigenvectors)
#     return Y, sorted_eigenvalues, sorted_eigenvectors

def calculate_pca(price_matrix):
    """
    price_matrix: numpy array of shape (days, stocks),
    expected to be standardized returns (zero mean, unit std per stock).

    Performs PCA on the correlation matrix (covariance of standardized data).
    """
    # price_matrix assumed standardized already
    covariance_matrix = np.cov(price_matrix.T)  # covariance of standardized data = correlation matrix
    eigenvalues, eigenvectors = np.linalg.eigh(covariance_matrix)  # symmetric matrix eigendecomposition

    # Sort eigenvalues and eigenvectors descending
    sorted_indices = np.argsort(eigenvalues)[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]

    # Project data onto PCs
    Y = np.dot(price_matrix, sorted_eigenvectors)

    return Y, sorted_eigenvalues, sorted_eigenvectors

def plot_pca_scores(Y, dates, sector_name=None):
    plt.figure(figsize=(14, 8))
    num_pcs = Y.shape[1]

    for i in range(num_pcs):
        plt.plot(dates, Y[:, i], label=f'PC{i + 1}')

    title = 'Principal Component Scores Over Time'
    if sector_name:
        title += f' - {sector_name}'
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('PC Score')
    plt.legend()
    plt.grid(True)
    plt.show()


# Convert close_prices to numpy matrix for PCA
#close_prices_matrix = close_prices.values

# Run PCA
#Y, sorted_eigenvalues, sorted_eigenvectors = calculate_pca(close_prices_matrix)

# Plot PCs vs time using close_prices index for dates
#plot_pca_scores(Y, close_prices.index)


def plot_loadings(eigenvectors, stock_names):
    """
    Plot the loadings of stocks on each principal component.

    Args:
        eigenvectors (np.ndarray): Loadings matrix (stocks x PCs)
        stock_names (list of str): Names of the stocks corresponding to rows
    """
    num_stocks, num_pcs = eigenvectors.shape
    x = np.arange(num_stocks)  # stock positions

    plt.figure(figsize=(12, 6))

    bar_width = 0.15
    for i in range(num_pcs):
        plt.bar(x + i * bar_width, eigenvectors[:, i], width=bar_width, label=f'PC{i + 1}')

    plt.xticks(x + bar_width * (num_pcs - 1) / 2, stock_names)
    plt.xlabel('Stocks')
    plt.ylabel('Loadings')
    plt.title('Stock Loadings on Principal Components')
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_loadings(eigenvectors, stock_names, sector_name):
    num_stocks, num_pcs = eigenvectors.shape
    x = np.arange(num_stocks)
    plt.figure(figsize=(12, 6))
    bar_width = 0.15
    for i in range(min(num_pcs, 5)):  # limit to first 5 PCs
        plt.bar(x + i * bar_width, eigenvectors[:, i], width=bar_width, label=f'PC{i + 1}')
    plt.xticks(x + bar_width * 2, stock_names, rotation=90)
    plt.xlabel('Stocks')
    plt.ylabel('Loadings')
    plt.title(f'Stock Loadings on Principal Components - {sector_name}')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
def run_pca_and_plot(symbol_list, sector_name, sector_dict=None):
    print(f"Downloading data for sector: {sector_name} with {len(symbol_list)} stocks...")
    data = yf.download(symbol_list, start='2020-08-14', end='2025-08-08', auto_adjust=True)
    close_prices = data['Close'].dropna(axis=1)

    # Filter symbols to those present after download
    filtered_symbols = [sym for sym in symbol_list if sym in close_prices.columns]
    if len(filtered_symbols) < len(symbol_list):
        print(f"Filtered symbols from {len(symbol_list)} to {len(filtered_symbols)} due to missing data.")

    # Calculate returns
    returns = close_prices[filtered_symbols].pct_change().dropna()

    # Standardize returns: (returns - mean) / std per stock (column)
    returns_standardized = (returns - returns.mean()) / returns.std()

    # Convert to numpy matrix
    price_matrix = returns_standardized.values

    # Run PCA on standardized returns (correlation matrix)
    Y, eigenvalues, eigenvectors = calculate_pca(price_matrix)

    plot_pca_scores(Y, returns_standardized.index, sector_name)
    plot_loadings(eigenvectors, returns_standardized.columns.tolist(), sector_name)

    if sector_dict is not None:
        print("\nAnalyzing PCA loadings by sector:\n")
        filtered_sector_dict = {
            sector: [sym for sym in syms if sym in filtered_symbols]
            for sector, syms in sector_dict.items()
        }
        analyze_pcs_by_sector(eigenvectors, returns_standardized.columns.tolist(), filtered_sector_dict)

        top_n = min(5, eigenvectors.shape[1])
        for pc_idx in range(top_n):
            plot_sector_vs_market_pc(returns_standardized, eigenvectors, returns_standardized.columns.tolist(), filtered_sector_dict, pc_idx)
        dominant_sectors = analyze_pcs_by_sector(eigenvectors, returns_standardized.columns.tolist(),
                                                 filtered_sector_dict)

        # Now correlate PCs with dominant sectors returns
        correlate_pc_with_sector_returns(Y, returns_standardized, dominant_sectors,
                                         returns_standardized.columns.tolist(), filtered_sector_dict)


def analyze_pcs_by_sector(eigenvectors, all_symbols, sector_dict, top_n=5):
    """
    Same as before, but now returns a dict:
    { pc_idx: dominant_sector_name or None }
    """
    symbol_to_sector = {}
    for sector_name, symbols in sector_dict.items():
        for sym in symbols:
            symbol_to_sector[sym] = sector_name

    dominant_sectors = {}

    for pc_idx in range(top_n):
        sector_loadings = {}
        for sector_name in sector_dict.keys():
            sector_indices = [i for i, sym in enumerate(all_symbols) if symbol_to_sector.get(sym) == sector_name]
            if not sector_indices:
                continue
            avg_abs_loading = np.mean(np.abs(eigenvectors[sector_indices, pc_idx]))
            sector_loadings[sector_name] = avg_abs_loading

        if not sector_loadings:
            print(f"PC{pc_idx + 1}: No sector data available.")
            dominant_sectors[pc_idx] = None
            continue

        sorted_loadings = sorted(sector_loadings.items(), key=lambda x: x[1], reverse=True)

        if len(sorted_loadings) > 1:
            ratio = sorted_loadings[0][1] / sorted_loadings[1][1]
        else:
            ratio = float('inf')

        even_threshold = 1.2
        dominance_threshold = 1.5

        if ratio <= even_threshold:
            print(f"PC{pc_idx + 1} is an OVERALL MARKET pattern (loadings relatively balanced across sectors).")
            dominant_sectors[pc_idx] = None
        elif ratio >= dominance_threshold:
            print(f"PC{pc_idx + 1} is a DOMINANT {sorted_loadings[0][0]} SECTOR pattern (loading {ratio:.2f}x next highest).")
            dominant_sectors[pc_idx] = sorted_loadings[0][0]
        else:
            print(f"PC{pc_idx + 1} is a MIXED pattern, dominated by {sorted_loadings[0][0]} sector but not strongly.")
            dominant_sectors[pc_idx] = None

    return dominant_sectors

sector_lists_individual = {
    "Technology": ["XLK"],               # SPDR Technology Select Sector ETF
    "Finance": ["XLF"],                   # SPDR Financial Select Sector ETF
    "Healthcare": ["XLV"],                # SPDR Health Care Select Sector ETF
    "Consumer Discretionary": ["XLY"],    # SPDR Consumer Discretionary Select Sector ETF
    "Consumer Staples": ["XLP"],          # SPDR Consumer Staples Select Sector ETF
    "Energy": ["XLE"],                     # SPDR Energy Select Sector ETF
    "Materials": ["XLB"],                  # SPDR Materials Select Sector ETF
    "Industrials": ["XLI"],                # SPDR Industrial Select Sector ETF
    "Utilities": ["XLU"],                  # SPDR Utilities Select Sector ETF
    "Communication Services": ["XLC"]      # SPDR Communication Services Select Sector ETF
}
"""ETFs are already:

Weighted by market cap

Continuously rebalanced

Smoothed by having many constituents

Designed specifically to track that sector’s price movement
cut out noise of averaging 50 stocks"""


def plot_sector_vs_market_pc(returns_df, eigenvectors, all_symbols, sector_dict, pc_idx):
    """
    For a given PC index:
    - project sector returns onto that PC's eigenvector (restricted to sector stocks)
    - plot sector PC score overlaid with market PC score

    Args:
        returns_df (pd.DataFrame): returns data (dates x all_symbols)
        eigenvectors (np.ndarray): loadings matrix (stocks x PCs)
        all_symbols (list of str): all stock tickers in returns_df.columns
        sector_dict (dict): {sector_name: list_of_symbols}
        pc_idx (int): zero-based PC index to analyze and plot
    """
    # Get market-wide PC scores (full returns projected on full eigenvector)
    X = returns_df.values
    market_pc_scores = np.dot(X, eigenvectors[:, pc_idx])
    dates = returns_df.index

    # Identify dominant sector for this PC (reuse analyze logic)
    symbol_to_sector = {}
    for sector_name, symbols in sector_dict.items():
        for sym in symbols:
            symbol_to_sector[sym] = sector_name

    sector_loadings = {}
    for sector_name in sector_dict.keys():
        sector_indices = [i for i, sym in enumerate(all_symbols) if symbol_to_sector.get(sym) == sector_name]
        if not sector_indices:
            continue
        avg_abs_loading = np.mean(np.abs(eigenvectors[sector_indices, pc_idx]))
        sector_loadings[sector_name] = avg_abs_loading

    if not sector_loadings:
        print(f"PC{pc_idx + 1}: No sector data to plot.")
        return

    # Sort loadings descending
    sorted_loadings = sorted(sector_loadings.items(), key=lambda x: x[1], reverse=True)
    top_sector, top_loading = sorted_loadings[0]
    # Ratio for dominance check
    if len(sorted_loadings) > 1:
        ratio = top_loading / sorted_loadings[1][1]
    else:
        ratio = float('inf')

    # Plot only if dominant or meaningful sector pattern
    dominance_threshold = 1.5
    even_threshold = 1.2

    if ratio >= dominance_threshold:
        # Project sector returns onto PC eigenvector restricted to sector stocks
        sector_syms = sector_dict[top_sector]
        sector_indices = [i for i, sym in enumerate(all_symbols) if sym in sector_syms]
        # Get sector returns matrix
        sector_returns = returns_df.iloc[:, sector_indices].values
        # Restrict eigenvector weights to sector stocks
        sector_eigenvector = eigenvectors[sector_indices, pc_idx]
        # Project sector returns onto sector eigenvector
        sector_pc_scores = np.dot(sector_returns, sector_eigenvector)

        plt.figure(figsize=(14, 7))
        plt.plot(dates, market_pc_scores, label=f'Market PC{pc_idx + 1} Score', alpha=0.7)
        plt.plot(dates, sector_pc_scores, label=f'{top_sector} Sector PC{pc_idx + 1} Score', alpha=0.9)
        plt.title(f'PC{pc_idx + 1} Scores: Market vs {top_sector} Sector')
        plt.xlabel('Date')
        plt.ylabel('PC Score')
        plt.legend()
        plt.grid(True)
        plt.show()

    else:
        print(f"PC{pc_idx + 1} is not dominated by any sector strongly enough to plot separately (ratio {ratio:.2f}).")
def correlate_pc_with_sector_returns(Y, returns_df, dominant_sectors, all_symbols, sector_dict):
    """
    Y: np.array (dates x PCs) - market PCA scores
    returns_df: pd.DataFrame (dates x stocks) - standardized returns used in PCA
    dominant_sectors: dict { pc_idx: dominant_sector_name or None }
    all_symbols: list of all stock symbols (in same order as columns of returns_df)
    sector_dict: dict { sector_name: list_of_symbols }

    For each PC with dominant sector, computes correlation between PC time series and average sector returns.
    """
    for pc_idx, sector_name in dominant_sectors.items():
        if sector_name is None:
            continue

        # Get sector symbols filtered to those present in returns_df
        sector_syms = [s for s in sector_dict[sector_name] if s in returns_df.columns]
        if len(sector_syms) == 0:
            print(f"PC{pc_idx + 1} dominant sector {sector_name} has no stocks in returns data.")
            continue

        # Calculate average returns of the sector over time
        sector_avg_returns = returns_df[sector_syms].mean(axis=1).values

        # PC time series from Y
        pc_series = Y[:, pc_idx]

        # Compute Pearson correlation
        corr, _ = pearsonr(pc_series, sector_avg_returns)

        print(f"Correlation between market PC{pc_idx + 1} and average returns of dominant sector '{sector_name}': {corr:.3f}")



"""a) Use returns (percentage or log returns) instead of raw prices
Returns remove price scale and trend effects, making PCA focus on co-movement rather than level differences.

PCA on returns often yields PC1 as the "market factor" — a common movement shared broadly across stocks.

b) Standardize (z-score) your data per stock
Subtract mean and divide by standard deviation per stock before PCA.

This puts all stocks on the same variance scale, avoiding domination by high-price or high-volatility stocks.
Different stocks have different return volatilities.

Without standardization, stocks with higher volatility will dominate the variance captured by PCA.
Standardizing to mean=0 and std=1 per stock puts all on the same footing so PCA reveals patterns in co-movements rather than volatility differences.

d) Examine correlation matrix PCA instead of covariance
PCA on correlation matrix (equivalent to PCA on standardized data) can reveal better sector/market structure.
PCA on correlation matrix treats all variables as equally important, ignoring scale differences.

This often reveals clearer sector or market structure.

PCA on covariance matrix may be dominated by a few stocks or sectors with large variances.

"""




if __name__ == "__main__":
    # Combine all sector stocks into one big list (whole market)
    all_market_stocks = []
    for sector_stocks in sector_lists_individual.values():
        all_market_stocks.extend(sector_stocks)

    # Remove duplicates just in case
    all_market_stocks = list(set(all_market_stocks))

    # Run PCA and plotting on the whole market
    run_pca_and_plot(all_market_stocks, "Whole Market", sector_lists_individual)
"""Pros:
Stationarity: Returns tend to be more stationary (their statistical properties don’t change much over time), which is good for PCA and correlation-based methods.

Removes price scale effects: Different stocks trade at vastly different price levels (e.g., $5 vs $500), so returns normalize the data making them comparable.

Focus on co-movement: PCA on returns captures relationships based on how stocks move relative to each other, rather than absolute price levels.

De-trends the data: Returns remove long-term trends and price growth, so PCA focuses on the day-to-day patterns.

Common practice in finance: Most quantitative finance methods analyze returns, since returns reflect realized gains/losses.

Cons:
Noise sensitivity: Daily returns can be noisy and volatile, which sometimes makes patterns harder to interpret.

Loss of level info: Returns lose information about price levels, which might be useful for some analyses.

Handling missing data: Returns calculation requires consecutive days, so missing data can cause dropouts."""



"""Instead of guessing which PC corresponds to which sector, you test it directly:

Take the time series of a principal component (PC1, PC2, etc.).

Regress it against the return series of the sector ETF — for example:"""

"""What is Varimax rotation?
PCA finds principal components that are orthogonal (uncorrelated), ordered by variance explained.

However, each PC may load moderately on many stocks — the PCs are “mixed” and hard to interpret.

Varimax rotation is a mathematical procedure that rotates the PC axes in factor space to:

Make each PC load strongly on fewer stocks (loadings closer to 0 or 1),

And load weakly on others.

It does not reduce variance explained or correlation structure, only makes loadings easier to interpret (more “sparse”).

"""