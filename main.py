import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# 1. Generate sample data with NumPy and create a pandas DataFrame
rng = np.random.default_rng(42)

df = pd.DataFrame({
    "Category": ["Electronics", "Clothing", "Home", "Books", "Sports"],
    "Q1_Sales": rng.integers(120, 400, size=5),
    "Q2_Sales": rng.integers(150, 450, size=5),
})

# Calculate each category's average across Q1 and Q2
df["Average_Sales"] = df[["Q1_Sales", "Q2_Sales"]].mean(axis=1)

# Overall average across all categories
overall_avg = np.mean(df["Average_Sales"])
print(df)
print(f"\nOverall Average Sales: {overall_avg:.2f}")

# 2. Display a bar plot with Seaborn and Matplotlib
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))

ax = sns.barplot(
    data=df,
    x="Category",
    y="Average_Sales",
    hue="Category",
    palette="viridis",
    legend=False,
)

# Add a dashed reference line for the overall average
plt.axhline(
    overall_avg,
    color="crimson",
    linestyle="--",
    linewidth=1.5,
    label=f"Overall Avg ({overall_avg:.1f})",
)

# Add value labels on top of each bar
for container in ax.containers:
  ax.bar_label(container, fmt="%.1f", padding=3)

plt.title("Average Sales by Category (Q1–Q2)", fontsize=14, weight="bold")
plt.xlabel("Category")
plt.ylabel("Average Sales")
plt.legend()
plt.tight_layout()
print( "updated in branch")
plt.show()