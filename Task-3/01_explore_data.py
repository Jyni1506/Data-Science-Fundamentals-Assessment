from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent          # folder that holds this script
df = pd.read_csv(HERE / "Churn_Modelling.csv")  # load the CSV into a table (DataFrame)


def title(text):
    print(f"\n{'=' * 60}\n{text}\n{'=' * 60}")


# 1. Structure: how many rows (customers) and columns (features)?
title("SHAPE AND FIRST 5 ROWS")
print(df.shape)
print(df.head().to_string())

# 2. Data types: numbers and text need different treatment.
title("DATA TYPES")
print(df.dtypes)

# 3. Summary statistics: centre (mean, median), spread (std) and range.
title("NUMERIC SUMMARY")
print(df.describe().T.round(2).to_string())

# 4. Distributions of categories. value_counts counts each distinct value.
title("CATEGORY DISTRIBUTIONS")
for col in ["Geography", "Gender", "NumOfProducts", "HasCrCard",
            "IsActiveMember", "Exited"]:
    print(f"\n{col}:\n{df[col].value_counts()}")

# 5. Skewness: 0 = symmetric, positive = long tail towards high values.
title("SKEWNESS")
print(df[["CreditScore", "Age", "Balance", "EstimatedSalary"]].skew().round(3))

# 6. Data quality: gaps and repeated records.
title("MISSING VALUES AND DUPLICATES")
print(df.isna().sum())
print("Fully duplicated rows:", df.duplicated().sum())
print("Repeated CustomerId  :", df["CustomerId"].duplicated().sum())
# RowNumber is unique by design, so also compare rows without the ID columns.
print("Duplicates ignoring IDs:",
      df.drop(columns=["RowNumber", "CustomerId"]).duplicated().sum())

# 7. Relationships: correlation runs from -1 to +1; 0 means no linear link.
title("CORRELATION WITH CHURN (Exited)")
corr = df.drop(columns=["RowNumber", "CustomerId"]).corr(numeric_only=True)
print(corr["Exited"].sort_values(ascending=False).round(3))
