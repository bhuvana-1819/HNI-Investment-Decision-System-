import yfinance as yf
import pandas as pd

companies = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "NVIDIA": "NVDA",
    "Tesla": "TSLA"
}

results = []

for company, ticker in companies.items():
    stock = yf.Ticker(ticker)

    financials = stock.financials
    balance_sheet = stock.balance_sheet

    try:
        revenue = financials.loc["Total Revenue"].iloc[0]
        net_income = financials.loc["Net Income"].iloc[0]
        total_assets = balance_sheet.loc["Total Assets"].iloc[0]
        total_liabilities = balance_sheet.loc[
    "Total Liabilities Net Minority Interest"
].iloc[0]

        profit_margin = (net_income / revenue) * 100
        debt_ratio = (total_liabilities / total_assets) * 100

        results.append([
            company,
            round(revenue / 1e9, 2),
            round(net_income / 1e9, 2),
            round(profit_margin, 2),
            round(debt_ratio, 2)
        ])

    except Exception as e:
        print(f"⚠️ Error processing {company}: {e}")

df = pd.DataFrame(
    results,
    columns=[
        "Company",
        "Revenue (B USD)",
        "Net Income (B USD)",
        "Profit Margin (%)",
        "Debt Ratio (%)"
    ]
)

print("\n📊 Company Financial Health Analysis\n")
print(df)
df.to_csv("part2_financial_health.csv", index=False)

