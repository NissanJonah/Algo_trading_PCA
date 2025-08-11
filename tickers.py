
dow_symbols = [
    'AAPL', 'AMGN', 'AXP', 'BA', 'CAT', 'CRM', 'CSCO', 'CVX', 'DIS', 'DOW',
    'GS', 'HD', 'HON', 'IBM', 'INTC', 'JNJ', 'JPM', 'KO', 'MCD', 'MMM',
    'MRK', 'MSFT', 'NKE', 'PG', 'TRV', 'UNH', 'V', 'VZ', 'WBA', 'WMT'
]

tech_stocks = [
    'AAPL', 'MSFT', 'GOOGL', 'GOOG', 'NVDA', 'ADBE', 'INTC', 'CSCO', 'CRM', 'ORCL',
    'IBM', 'TXN', 'QCOM', 'AVGO', 'AMD', 'NOW', 'SNOW', 'WDAY', 'TEAM', 'TWLO',
    'DOCU', 'OKTA', 'FSLY', 'PANW', 'CRWD', 'NET', 'ZM', 'DDOG', 'PLTR', 'SHOP',
    'SQ', 'UBER', 'LYFT', 'MDB', 'WDAY', 'SNPS', 'ANSS', 'CTSH', 'CDNS', 'VRSN',
    'V', 'MA', 'ADSK', 'WDC', 'LRCX', 'KLAC', 'NTAP', 'HPE', 'XLNX', 'ZS'
]

finance_stocks = [
    'JPM', 'BAC', 'WFC', 'C', 'GS', 'MS', 'AXP', 'BK', 'BLK', 'SCHW',
    'ICE', 'SPGI', 'PLD', 'CB', 'MMC', 'AIG', 'CME', 'MET', 'PFG', 'ALL',
    'AMP', 'IVZ', 'STT', 'FRC', 'FITB', 'CFG', 'RJF', 'TFC', 'MCO', 'CINF',
    'CMA', 'ZION', 'KEY', 'HBAN', 'NTRS', 'ETFC', 'PNC', 'PRU', 'TRV', 'AFL',
    'HIG', 'L', 'CBOE', 'BRK-B', 'TROW', 'BEN', 'NDAQ', 'DFS', 'CPT', 'SIVB'
]
healthcare_stocks = [
    'JNJ', 'PFE', 'MRK', 'ABBV', 'TMO', 'UNH', 'ABT', 'BMY', 'DHR', 'MDT',
    'AMGN', 'CVS', 'GILD', 'LLY', 'VRTX', 'ZBH', 'SYK', 'BDX', 'ISRG', 'HCA',
    'CNC', 'CERN', 'REGN', 'ALGN', 'BIIB', 'EW', 'ILMN', 'IQV', 'MTD', 'PKI',
    'SIVB', 'LH', 'TFX', 'VAR', 'WAT', 'XRAY', 'HUM', 'INCY', 'HOLX', 'MCK',
    'STE', 'CNC', 'CAH', 'CNC', 'HSIC', 'BAX', 'COO', 'PODD', 'IDXX', 'RMD'
]
consumer_discretionary_stocks = [
    'AMZN', 'TSLA', 'HD', 'MCD', 'NKE', 'SBUX', 'LOW', 'LVS', 'BKNG', 'ROST',
    'TJX', 'GM', 'F', 'KMX', 'NCLH', 'YUM', 'MAR', 'RCL', 'LEG', 'DAL',
    'UAL', 'AZO', 'AAP', 'CZR', 'SYY', 'GRMN', 'TTWO', 'DIS', 'NFLX', 'CMG',
    'VFC', 'NVR', 'WHR', 'HOG', 'WYNN', 'HLT', 'YUMC', 'DRI', 'KSS', 'PVH',
    'LULU', 'TIF', 'HAS', 'MGM', 'DHI', 'LEN', 'HD', 'EBAY', 'CAR', 'URI'
]

consumer_staples_stocks = [
    'PG', 'KO', 'PEP', 'WMT', 'COST', 'MO', 'PM', 'CL', 'KMB', 'GIS',
    'STZ', 'EL', 'CHD', 'KR', 'HSY', 'MDLZ', 'TAP', 'SJM', 'HRL', 'KHC',
    'CPB', 'WBA', 'CVS', 'CAG', 'ADM', 'TSN', 'KR', 'BUD', 'MNST', 'CLX',
    'BF-B', 'KDP', 'MKC', 'KR', 'SYY', 'KR', 'HSY', 'GIS', 'WMT', 'COST',
    'TGT', 'FDO', 'FLO', 'COTY', 'K', 'HSY', 'KMB', 'KR', 'WMT', 'COST'
]

energy_stocks = [
    'XOM', 'CVX', 'COP', 'SLB', 'EOG', 'PSX', 'OXY', 'VLO', 'MPC', 'HAL',
    'PXD', 'KMI', 'CVE', 'FTI', 'OKE', 'WMB', 'EQT', 'CLR', 'DVN', 'HES',
    'PBR', 'BKR', 'XEC', 'XOM', 'CVX', 'COP', 'SLB', 'EOG', 'PSX', 'OXY',
    'VLO', 'MPC', 'HAL', 'PXD', 'KMI', 'CVE', 'FTI', 'OKE', 'WMB', 'EQT',
    'CLR', 'DVN', 'HES', 'PBR', 'BKR', 'XEC', 'XOM', 'CVX', 'COP', 'SLB'
]

industrials_stocks = [
    'BA', 'CAT', 'GE', 'DE', 'MMM', 'HON', 'LMT', 'RTX', 'GD', 'NSC',
    'CSX', 'UPS', 'FDX', 'EMR', 'DOV', 'ROK', 'PH', 'ITW', 'EMR', 'TXT',
    'MAS', 'PCAR', 'WM', 'ZBRA', 'RSG', 'CPRT', 'URI', 'RHI', 'AOS', 'IEX',
    'XYL', 'SNA', 'HII', 'FTV', 'JCI', 'NOC', 'PNR', 'BLL', 'ETN', 'JCI',
    'SWK', 'IR', 'GWW', 'TDG', 'MAS', 'PH', 'EMR', 'TXT', 'ROK', 'DOV'
]

utilities_stocks = [
    'NEE', 'DUK', 'SO', 'D', 'AEP', 'EXC', 'SRE', 'ES', 'EIX', 'PEG',
    'ED', 'XEL', 'FE', 'PPL', 'WEC', 'CMS', 'AES', 'NRG', 'LNT', 'PCG',
    'PWR', 'ECL', 'VST', 'ES', 'ATO', 'GXP', 'AVA', 'WTRG', 'ED', 'FE',
    'CMS', 'LNT', 'NRG', 'AES', 'PCG', 'PEG', 'D', 'SO', 'DUK', 'NEE',
    'EIX', 'PPL', 'XEL', 'WEC', 'SRE', 'AEP', 'EXC', 'AES', 'NRG', 'ED'
]

materials_stocks = [
    'LIN', 'SHW', 'ECL', 'APD', 'NEM', 'DD', 'PPG', 'CF', 'MLM', 'VMC',
    'BLL', 'FMC', 'OLN', 'WRK', 'MOS', 'FMC', 'NUE', 'PKG', 'BALL', 'LYB',
    'RPM', 'IEX', 'MLM', 'EMN', 'AVY', 'PKG', 'ECL', 'FMC', 'SHW', 'LIN',
    'DD', 'PPG', 'VMC', 'BLL', 'FMC', 'OLN', 'WRK', 'MOS', 'NUE', 'PKG',
    'BALL', 'RPM', 'IEX', 'MLM', 'EMN', 'AVY', 'PKG', 'ECL', 'FMC', 'SHW'
]

comm_services_stocks = [
    'GOOGL', 'GOOG', 'META', 'T', 'VZ', 'DIS', 'CMCSA', 'NFLX', 'CHTR', 'FOXA',
    'FOXA', 'DISH', 'TTWO', 'EA', 'LYV', 'IPG', 'OMC', 'DISCA', 'SIRI', 'TMO',
    'VZ', 'T', 'DIS', 'CMCSA', 'NFLX', 'CHTR', 'GOOGL', 'GOOG', 'META', 'TTWO',
    'EA', 'LYV', 'IPG', 'OMC', 'DISCA', 'SIRI', 'DISH', 'FOXA', 'T', 'VZ',
    'DIS', 'CMCSA', 'NFLX', 'CHTR', 'GOOGL', 'GOOG', 'META', 'TTWO', 'EA', 'LYV'
]
