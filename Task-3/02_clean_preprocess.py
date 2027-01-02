from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "Churn_Modelling.csv")
start_rows = len(df)

# 1. Inconsistent text: remove stray spaces and unify capital letters,
#    so that "france " and "France" count as the same country.
df["Surname"] = df["Surname"].str.strip()
for col in ["Geography", "Gender"]:
    df[col] = df[col].str.strip().str.title()

# 2. Duplicates: the same customer must appear only once.
df = df.drop_duplicates(subset="CustomerId", keep="first")
print("Duplicates removed:", start_rows - len(df))

# 3. Missing values: median for numbers (not pulled by extremes),
#    most frequent value (mode) for categories.
print("Missing values found:", int(df.isna().sum().sum()))
for col in ["CreditScore", "Age", "Tenure", "Balance", "EstimatedSalary"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Geography", "Gender", "NumOfProducts", "HasCrCard", "IsActiveMember"]:
    df[col] = df[col].fillna(df[col].mode()[0])
df = df.dropna(subset=["Exited"])  # never guess the outcome we are studying

# 4. Impossible values: report anything outside sensible limits.
invalid = ((~df["Age"].between(18, 100)) | (df["Balance"] < 0)
           | (df["EstimatedSalary"] < 0) | (~df["Exited"].isin([0, 1])))
print("Invalid records removed:", int(invalid.sum()))
df = df[~invalid].copy()

# 5. Data types: labels stored as text become categories.
df["Geography"] = df["Geography"].astype("category")
df["Gender"] = df["Gender"].astype("category")

# 6. Outliers (IQR rule): a value is unusual if it lies more than 1.5 x IQR
#    below Q1 or above Q3, where IQR = Q3 - Q1.
#    We FLAG them but keep them: an 80-year-old customer is real, not an error.
print("\nOutliers by the IQR rule:")
for col in ["CreditScore", "Age", "Tenure", "Balance", "EstimatedSalary"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    low, high = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    flag = ~df[col].between(low, high)
    print(f"  {col:16s} {int(flag.sum()):4d}  (allowed {low:,.1f} to {high:,.1f})")
    if col in ["Age", "CreditScore"]:
        df[f"{col}_Outlier"] = flag.astype(int)

# 7. Feature engineering: groups are easier to compare than raw numbers.
df["AgeGroup"] = pd.cut(df["Age"], [17, 30, 40, 50, 60, 100],
                        labels=["18-30", "31-40", "41-50", "51-60", "61+"])
df["BalanceStatus"] = (df["Balance"] > 0).map({True: "Has balance", False: "Zero balance"})

# 8. Drop columns that identify a person but do not explain behaviour.
df = df.drop(columns=["RowNumber", "CustomerId", "Surname"])

df.to_csv(HERE / "churn_cleaned.csv", index=False)
print("\nSaved churn_cleaned.csv with shape", df.shape)
