import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Company list
# -------------------------------
companies = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "NVIDIA": "NVDA",
    "Tesla": "TSLA"
}

results = []

# -------------------------------
# Fetch price data & calculate risk
# -------------------------------
for company, symbol in companies.items():
    try:
        stock = yf.Ticker(symbol)

        # 5 years of historical prices
        hist = stock.history(period="5y")

        # Daily returns
        daily_returns = hist["Close"].pct_change().dropna()

        # Risk (volatility) & return
        annual_volatility = daily_returns.std() * np.sqrt(252)
        annual_return = daily_returns.mean() * 252

        results.append([
            company,
            round(annual_return * 100, 2),
            round(annual_volatility * 100, 2)
        ])

    except Exception as e:
        print(f"⚠️ Error processing {company}: {e}")

# -------------------------------
# Create DataFrame
# -------------------------------
df_risk = pd.DataFrame(
    results,
    columns=["Company", "Annual Return (%)", "Annual Volatility (%)"]
)

print("\n📉 Risk & Volatility Analysis (5 Years)\n")
print(df_risk)

# -------------------------------
# Plot Risk vs Return
# -------------------------------
plt.figure(figsize=(10, 6))
plt.scatter(
    df_risk["Annual Volatility (%)"],
    df_risk["Annual Return (%)"],
    s=200
)

for i in range(len(df_risk)):
    plt.text(
        df_risk["Annual Volatility (%)"][i] + 0.3,
        df_risk["Annual Return (%)"][i] + 0.3,
        df_risk["Company"][i]
    )

plt.xlabel("Risk (Volatility %)")
plt.ylabel("Annual Return (%)")
plt.title("Risk vs Return Analysis (5 Years)")
plt.grid(True)
plt.show()
df_risk.to_csv("part3_risk_volatility.csv", index=False)
