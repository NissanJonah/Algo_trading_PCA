import numpy as np
import pandas as pd
import statsmodels.api as sm
import yfinance as yf
import matplotlib.pyplot as plt
import tickers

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
def calculate_pca(close_price_matrix):
    """
    steps:
    given matrix (i,j) with rows are dates and cols are stocks with (i,j) = price at close at the date
    calculate mean of each stock column
    subtract mean of the columns from each entry in the column to get centered data matrix X
    calculate covariance matrix:
    COV(i,j) = 1/(n-1) times X^T X

    covarience matrix is a square matrix with diagonal entries as variances of each stock

    calculate eigenvalues and eigenvectors
    sort eigenvectors by eigenvalues highest to lowest
    get eigenvector matrix V
    project data onto principal components Y = X x V

    Y: each row is a day, each column is a principal component score for the day, each PC column represents a different pattern explaining varience with
    the first column usually indicating overall market movement (largest source of variation)
    The scores tell you how much each principal component is "active" or present on a given day


    for eigen vector matrix (stocks (rows) PC(cols))
    ach eigenvector shows the weights or loadings of each original stock on that principal component


    """
    rows, cols = close_price_matrix.shape
    average_matrix = np.zeros((rows,cols))
    for i in range(cols):
        col_mean = np.mean(close_price_matrix[:, i])
        for j in range(rows):
            average_matrix[j, i] = col_mean

    X = close_price_matrix - average_matrix

    covariance_matrix = np.cov(X.T)
    eigenvalues, eigenvectors = np.linalg.eig(covariance_matrix)
    #sort eigenvectors by eigenvalues highest to lowest
    sorted_indices = np.argsort(eigenvalues)[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]
    Y = np.dot(X, sorted_eigenvectors)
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
    close_prices = data['Close'].dropna(axis=1)  # drop stocks with missing data

    # Calculate returns: percentage change, drop the first NaN row
    returns = close_prices.pct_change().dropna()

    # Convert returns to numpy matrix
    returns_matrix = returns.values

    # Run PCA on returns matrix
    Y, eigenvalues, eigenvectors = calculate_pca(returns_matrix)

    # Plot PC scores with return dates
    plot_pca_scores(Y, returns.index, sector_name)
    plot_loadings(eigenvectors, returns.columns.tolist(), sector_name)

    if sector_dict is not None:
        print("\nAnalyzing PCA loadings by sector:\n")
        analyze_pcs_by_sector(eigenvectors, returns.columns.tolist(), sector_dict)

def analyze_pcs_by_sector(eigenvectors, all_symbols, sector_dict, top_n=5):
    """
    Analyze the PCA eigenvectors (loadings) by sector.

    Args:
        eigenvectors (np.ndarray): Loadings matrix (stocks x PCs)
        all_symbols (list of str): List of all stocks in same order as rows of eigenvectors
        sector_dict (dict): {sector_name: list_of_symbols}
        top_n (int): number of top PCs to analyze

    Prints:
        Interpretation of PCs as overall market or sector-specific.
    """
    # Create a mapping from symbol to sector
    symbol_to_sector = {}
    print(f"Running analyze_pcs_by_sector for {top_n} PCs on {len(all_symbols)} stocks")
    for sector_name, symbols in sector_dict.items():
        for sym in symbols:
            symbol_to_sector[sym] = sector_name

    num_stocks, num_pcs = eigenvectors.shape
    # We'll analyze first top_n PCs
    for pc_idx in range(top_n):
        # Collect average absolute loading by sector for this PC
        sector_loadings = {}
        for sector_name in sector_dict.keys():
            # Get indices of stocks in this sector
            sector_indices = [i for i, sym in enumerate(all_symbols) if symbol_to_sector.get(sym) == sector_name]
            if not sector_indices:
                continue
            # Calculate average absolute loading for sector on this PC
            avg_abs_loading = np.mean(np.abs(eigenvectors[sector_indices, pc_idx]))
            sector_loadings[sector_name] = avg_abs_loading

        # Sort sectors by avg loading descending
        sorted_loadings = sorted(sector_loadings.items(), key=lambda x: x[1], reverse=True)

        if len(sorted_loadings) == 0:
            print(f"PC{pc_idx + 1}: No sector data available.")
            continue

        # Check if loadings are relatively even (e.g. top two within 20%)
        if len(sorted_loadings) > 1:
            ratio = sorted_loadings[0][1] / sorted_loadings[1][1]
        else:
            ratio = float('inf')

        # Define thresholds for interpretation
        even_threshold = 1.2  # if top two sectors within 20% → overall market
        dominance_threshold = 1.5  # if top sector > 1.5x next → sector pattern

        if ratio <= even_threshold:
            print(f"PC{pc_idx + 1} is an OVERALL MARKET pattern (loadings relatively balanced across sectors).")
        elif ratio >= dominance_threshold:
            print(f"PC{pc_idx + 1} is a DOMINANT {sorted_loadings[0][0]} SECTOR pattern (loading {ratio:.2f}x next highest).")
        else:
            print(f"PC{pc_idx + 1} is a MIXED pattern, dominated by {sorted_loadings[0][0]} sector but not strongly.")

        # Optional: print sector loading values for detail
        # print(f"  Sector loadings: {sector_loadings}")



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


sector_lists = {
    "Technology": "XLK",
    "Finance": "XLF",
    "Healthcare": "XLV",
    "Consumer Discretionary": "XLY",
    "Consumer Staples": "XLP",
    "Energy": "XLE",
    "Materials": "XLB",
    "Industrials": "XLI",
    "Utilities": "XLU",
    "Communication Services": "XLC",
}
all_etfs = list(sector_lists.values())
run_pca_and_plot(all_etfs, "All Sector ETFs")


print("done")