from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # save to files without opening windows
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(HERE / "churn_cleaned.csv")
df["Status"] = df["Exited"].map({0: "Stayed", 1: "Left"})
sns.set_theme(style="whitegrid")
colors = {"Stayed": "#4C72B0", "Left": "#DD8452"}


def save(name):
    plt.tight_layout()
    plt.savefig(OUT / name, dpi=150)
    plt.close()


# 1. Bar charts: churn rate by group (dashed line = overall average)
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
for ax, col in zip(axes.flat, ["Geography", "Gender", "NumOfProducts", "IsActiveMember"]):
    rate = df.groupby(col)["Exited"].mean() * 100
    bars = ax.bar(rate.index.astype(str), rate.values, color="#4C72B0")
    ax.bar_label(bars, fmt="%.1f%%")
    ax.axhline(df["Exited"].mean() * 100, ls="--", color="grey")
    ax.set(title=f"Churn rate by {col}", ylabel="Churn %", ylim=(0, rate.max() * 1.15))
save("1_bar_churn_rates.png")

# 2. Histograms: shape of each distribution, split by outcome
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
for ax, col in zip(axes.flat, ["Age", "CreditScore", "Balance", "EstimatedSalary"]):
    sns.histplot(df, x=col, hue="Status", palette=colors, bins=30, ax=ax)
    ax.set_title(f"Distribution of {col}")
save("2_histograms.png")

# 3. Box plots: line = median, box = middle 50%, dots = outliers
fig, axes = plt.subplots(1, 3, figsize=(13, 5))
for ax, col in zip(axes, ["Age", "CreditScore", "Balance"]):
    sns.boxplot(df, x="Status", y=col, hue="Status", palette=colors, ax=ax)
    ax.set_title(f"{col} by outcome")
save("3_boxplots.png")

# 4. Line chart: churn trend with age (ages with few customers are skipped)
by_age = df.groupby("Age")["Exited"].agg(["mean", "size"]).query("size >= 20")
plt.figure(figsize=(10, 5))
plt.plot(by_age.index, by_age["mean"] * 100, marker="o")
plt.title("Churn rate by age (ages with 20+ customers)")
plt.xlabel("Age")
plt.ylabel("Churn %")
save("4_line_age.png")

# 5. Scatter plot: age against balance, coloured by outcome
plt.figure(figsize=(10, 6))
sns.scatterplot(df.sample(min(2000, len(df)), random_state=1),
                x="Age", y="Balance", hue="Status", palette=colors, alpha=0.6)
plt.title("Age vs Balance (random sample of 2,000)")
save("5_scatter_age_balance.png")

# 6. Heatmap: all pairwise correlations
plt.figure(figsize=(10, 8))
cols = ["CreditScore", "Age", "Tenure", "Balance", "NumOfProducts",
        "HasCrCard", "IsActiveMember", "EstimatedSalary", "Exited"]
sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlation heatmap")
save("6_heatmap.png")

print("Charts saved in", OUT)
