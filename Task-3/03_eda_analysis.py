from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "churn_cleaned.csv")

print(f"Overall churn rate: {df['Exited'].mean() * 100:.2f}%")

# 1. Churn rate inside each group. Always read the rate WITH the group size,
#    because a high rate in a tiny group is less reliable.
for col in ["Geography", "Gender", "AgeGroup", "NumOfProducts",
            "IsActiveMember", "HasCrCard", "BalanceStatus", "Tenure"]:
    table = df.groupby(col)["Exited"].agg(customers="size", churn_pct="mean")
    table["churn_pct"] = (table["churn_pct"] * 100).round(2)
    print(f"\n--- {col} ---\n{table.to_string()}")

# 2. Compare the typical stayer with the typical leaver.
num = ["CreditScore", "Age", "Tenure", "Balance", "EstimatedSalary"]
print("\n--- Means: stayed (0) vs left (1) ---")
print(df.groupby("Exited")[num].mean().T.round(2).to_string())

# 3. Welch t-test: is the difference in means bigger than chance would give?
#    p < 0.05 is the usual threshold for "statistically significant".
print("\n--- t-tests ---")
for col in num:
    left, stayed = df.loc[df.Exited == 1, col], df.loc[df.Exited == 0, col]
    p = stats.ttest_ind(left, stayed, equal_var=False).pvalue
    # Cohen's d measures the SIZE of the difference (0.2 small, 0.8 large).
    d = (left.mean() - stayed.mean()) / np.sqrt((left.var() + stayed.var()) / 2)
    print(f"{col:16s} p = {p:.2e}   Cohen's d = {d:+.2f}")

# 4. Chi-square test: is a category related to churn?
print("\n--- Chi-square tests ---")
for col in ["Geography", "Gender", "NumOfProducts", "IsActiveMember", "HasCrCard"]:
    chi2, p, _, _ = stats.chi2_contingency(pd.crosstab(df[col], df["Exited"]))
    print(f"{col:16s} chi2 = {chi2:8.1f}   p = {p:.2e}")

# 5. Two factors together can reveal high-risk segments.
print("\n--- Churn % by country and activity ---")
print((df.pivot_table(values="Exited", index="Geography",
                      columns="IsActiveMember", aggfunc="mean") * 100).round(1))

print("\n--- Correlation with Exited ---")
print(df.corr(numeric_only=True)["Exited"].sort_values(ascending=False).round(3))
