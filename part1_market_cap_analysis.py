import yfinance as yf
import pandas as pd

# -------------------------------
# List of sample companies
# -------------------------------
companies = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Alphabet": "GOOGL",
    "Amazon": "AMZN",
    "NVIDIA": "NVDA",
    "Meta": "META",
    "Tesla": "TSLA",

    # 100–500B
    "Netflix": "NFLX",
    "Adobe": "ADBE",
    "Salesforce": "CRM",
    "Intel": "INTC",
    "AMD": "AMD",
    "Uber": "UBER",
    "Boeing": "BA",

    # <100B
    "Zoom": "ZM",
    "Snap": "SNAP",
    "Spotify": "SPOT",
    "Roku": "ROKU",
    "Pinterest": "PINS",
    "Etsy": "ETSY",
    "Dropbox": "DBX",
    "Lyft": "LYFT",
    "Zillow": "Z",
    "Peloton": "PTON"
}


# -------------------------------
# Fetch Market Capitalization
# -------------------------------
data = []

for name, symbol in companies.items():
    stock = yf.Ticker(symbol)
    info = stock.info

    market_cap = info.get("marketCap")

    if market_cap:
        market_cap_billion = market_cap / 1e9
        data.append([name, symbol, market_cap_billion])

# -------------------------------
# Create DataFrame
# -------------------------------
df = pd.DataFrame(data, columns=["Company", "Symbol", "Market Cap (USD)"])

print("\nCompany Market Capitalization (in Billion USD)\n")
print(df)

# -------------------------------
# Categorization based on Market Cap
# -------------------------------
df_sorted = df.sort_values(by="Market Cap (USD)", ascending=False)

magnificent_seven = df_sorted[df_sorted["Symbol"].isin(
    ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA"]
)]

above_500 = df_sorted[df_sorted["Market Cap (USD)"] > 500].head(5)

between_100_500 = df_sorted[
    (df_sorted["Market Cap (USD)"] >= 100) &
    (df_sorted["Market Cap (USD)"] <= 500)
].head(7)

below_100 = df_sorted[df_sorted["Market Cap (USD)"] < 100].head(10)

print("\n📌 Magnificent Seven")
print(magnificent_seven)

print("\n📌 Companies > 500 Billion USD (Top 5)")
print(above_500)

print("\n📌 Companies between 100–500 Billion USD (Top 7)")
print(between_100_500)

print("\n📌 Companies < 100 Billion USD (Top 10)")
print(below_100)


# -------------------------------
# Visualization
# -------------------------------

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))
plt.barh(df_sorted["Company"], df_sorted["Market Cap (USD)"])
plt.xticks(rotation=75)
plt.xlabel("Company")
plt.ylabel("Market Cap (Billion USD)")
plt.title("Market Capitalization Comparison of Companies")
plt.tight_layout()
plt.show()

# Category-wise visualization
categories = {
    "Magnificent Seven": magnificent_seven,
    ">500B Companies": above_500,
    "100–500B Companies": between_100_500,
    "<100B Companies": below_100
}

for name, data in categories.items():
    if not data.empty:
        plt.figure(figsize=(10, 5))
        plt.bar(data["Company"], data["Market Cap (USD)"])
        plt.xticks(rotation=45)
        plt.title(name)
        plt.ylabel("Market Cap (Billion USD)")
        plt.tight_layout()
        plt.show()
        df.to_csv("part1_market_cap.csv", index=False)
