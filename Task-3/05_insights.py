from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "churn_cleaned.csv")
overall = df["Exited"].mean()

# Combine three factors and measure the churn rate of every combination.
seg = (df.groupby(["Geography", "AgeGroup", "IsActiveMember"])["Exited"]
         .agg(customers="size", churners="sum", churn_rate="mean")
         .reset_index())
seg = seg[seg["customers"] >= 50].copy()       # ignore very small groups
seg["lift"] = seg["churn_rate"] / overall      # 2.0 = twice the average risk
seg = seg.sort_values("churn_rate", ascending=False)
seg.to_csv(HERE / "risk_segments.csv", index=False)

print(f"Average churn: {overall:.1%}\n\nTop 8 high-risk segments:")
print(seg.head(8).round(3).to_string(index=False))

print("""
RECOMMENDATIONS (ideas to test; correlation does not prove cause)
1. Run a retention programme for customers aged 41-60.
2. Investigate service, pricing and competition in Germany.
3. Re-engage inactive members, and measure the effect with an A/B test.
4. Review customers holding 3 or 4 products: are the products suitable?
""")
