import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Step 1: Load CSV files from Part 1, 2, 3
# -------------------------------

market_cap = pd.read_csv("part1_market_cap.csv")
financial_health = pd.read_csv("part2_financial_health.csv")
risk_volatility = pd.read_csv("part3_risk_volatility.csv")

# -------------------------------
# Step 2: Merge all data
# -------------------------------

df = market_cap.merge(financial_health, on="Company")
df = df.merge(risk_volatility, on="Company")

print("\n📊 Combined Company Data\n")
print(df)

# -------------------------------
# Step 3: Scoring logic for recommendation
# -------------------------------

def calculate_score(row):
    score = 0

    # Market Cap strength
    if row["Market Cap (USD)"] > 500:
        score += 2
    elif row["Market Cap (USD)"] > 100:
        score += 1

    # Profitability
    if row["Profit Margin (%)"] > 15:
        score += 2
    elif row["Profit Margin (%)"] > 5:
        score += 1

    # Risk (lower volatility = better)
    if row["Annual Volatility (%)"] < 30:
        score += 2
    elif row["Annual Volatility (%)"] < 45:
        score += 1

    return score

df["Investment Score"] = df.apply(calculate_score, axis=1)

# -------------------------------
# Step 4: Top 10 Portfolio Recommendation
# -------------------------------

top_10 = df.sort_values(by="Investment Score", ascending=False).head(10)

print("\n💼 Top 10 Portfolio Recommendations for HNI\n")
print(top_10[[
    "Company",
    "Investment Score",
    "Market Cap (USD)",
    "Profit Margin (%)",
    "Annual Return (%)",
    "Annual Volatility (%)"
]])

# -------------------------------
# Step 5: Visualization
# -------------------------------

plt.figure(figsize=(10, 6))
plt.bar(top_10["Company"], top_10["Investment Score"])
plt.xlabel("Company")
plt.ylabel("Investment Score")
plt.title("Top 10 Investment Recommendations")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
