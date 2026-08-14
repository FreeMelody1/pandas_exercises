"""Build Exercises.ipynb and Solutions.ipynb for the visualization reference template."""
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parent


def md(text):
    return nbf.v4.new_markdown_cell(text.strip("\n") + "\n")


def code(text, empty=False):
    source = "" if empty else text.strip("\n") + "\n"
    return nbf.v4.new_code_cell(source)


INTRO = """
# Data Analysis Visualization Reference Template

A reusable pandas + matplotlib + seaborn template for exploratory data analysis.

Copy this folder, swap in your CSV, and follow the same steps. Each chart type is a
self-contained block you can lift into another notebook.

**Dataset:** `sample_sales.csv` — 480 retail orders in 2024, with region, category,
channel, customer type, quantity, price, revenue, and satisfaction.

| Column | Meaning |
| --- | --- |
| `date` | Order date |
| `region` | East / West / North / South |
| `category` | Electronics / Clothing / Home / Food |
| `channel` | Online / Store |
| `customer_type` | New / Returning |
| `quantity`, `unit_price`, `revenue` | Order metrics |
| `satisfaction` | Score from 1 to 5 |

### How to adapt this template

1. Replace `sample_sales.csv` with your file.
2. Rename columns in **Step 3** (or `rename()` them to match this notebook).
3. Keep the chart blocks; only change `x=`, `y=`, `hue=`, and titles.

### Step 1. Import the necessary libraries
"""

STEPS = [
    (
        "### Step 2. Import the dataset from `sample_sales.csv`",
        None,
        False,
    ),
    (
        "### Step 3. Assign it to a variable called `sales` and parse `date`",
        """
sales = pd.read_csv("sample_sales.csv", parse_dates=["date"])
sales.head()
""",
        True,
    ),
    (
        "### Step 4. Inspect shape, dtypes, summary stats, and missing values",
        """
print("shape:", sales.shape)
print()
sales.info()
print()
print("numeric summary:")
print(sales.describe())
print()
print("missing values:")
print(sales.isna().sum())
sales.head(10)
""",
        True,
    ),
    (
        "### Step 5. Set a consistent seaborn / matplotlib style\n\n"
        "Use this cell as the default look for every later chart.",
        """
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.labelsize"] = 11
""",
        True,
    ),
    (
        "### Step 6. Histogram + KDE of `revenue` (univariate numeric)",
        """
fig, ax = plt.subplots()
sns.histplot(data=sales, x="revenue", bins=30, kde=True, ax=ax)
ax.set_title("Revenue Distribution")
ax.set_xlabel("Revenue")
ax.set_ylabel("Count")
sns.despine()
plt.show()
""",
        True,
    ),
    (
        "### Step 7. Box plot of `revenue` by `category` (distribution by group)",
        """
fig, ax = plt.subplots()
sns.boxplot(data=sales, x="category", y="revenue", ax=ax)
ax.set_title("Revenue by Category")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue")
plt.show()
""",
        True,
    ),
    (
        "### Step 8. Count plot of orders by `region` (categorical frequency)",
        """
order = sales["region"].value_counts().index
fig, ax = plt.subplots()
sns.countplot(data=sales, x="region", order=order, ax=ax)
ax.set_title("Orders by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Number of orders")
plt.show()
""",
        True,
    ),
    (
        "### Step 9. Pie chart of revenue share by `channel`",
        """
channel_share = sales.groupby("channel")["revenue"].sum()

fig, ax = plt.subplots()
ax.pie(
    channel_share,
    labels=channel_share.index,
    autopct="%1.1f%%",
    startangle=90,
    counterclock=False,
)
ax.set_title("Revenue Share by Channel")
plt.show()
""",
        True,
    ),
    (
        "### Step 10. Scatter plot of `quantity` vs `revenue`, colored by `channel`",
        """
fig, ax = plt.subplots()
sns.scatterplot(
    data=sales,
    x="quantity",
    y="revenue",
    hue="channel",
    alpha=0.75,
    ax=ax,
)
ax.set_title("Quantity vs Revenue by Channel")
ax.legend(title="Channel")
plt.show()
""",
        True,
    ),
    (
        "### Step 11. Bar chart of total revenue by `category`",
        """
rev_by_cat = (
    sales.groupby("category", as_index=False)["revenue"]
    .sum()
    .sort_values("revenue", ascending=False)
)

fig, ax = plt.subplots()
sns.barplot(data=rev_by_cat, x="category", y="revenue", ax=ax)
ax.set_title("Total Revenue by Category")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue")
plt.show()

rev_by_cat
""",
        True,
    ),
    (
        "### Step 12. Correlation heatmap of numeric columns",
        """
numeric_cols = ["quantity", "unit_price", "revenue", "satisfaction"]

fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(
    sales[numeric_cols].corr(numeric_only=True),
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    ax=ax,
)
ax.set_title("Correlation Heatmap")
plt.show()
""",
        True,
    ),
    (
        "### Step 13. Violin plot of `satisfaction` by `customer_type` and `channel`",
        """
fig, ax = plt.subplots()
sns.violinplot(
    data=sales,
    x="customer_type",
    y="satisfaction",
    hue="channel",
    split=True,
    inner="quartile",
    ax=ax,
)
ax.set_title("Satisfaction by Customer Type and Channel")
ax.set_xlabel("Customer type")
ax.set_ylabel("Satisfaction")
ax.legend(title="Channel")
plt.show()
""",
        True,
    ),
    (
        "### Step 14. Line chart of monthly revenue (time series)",
        """
sales = sales.copy()
sales["month"] = sales["date"].dt.to_period("M").dt.to_timestamp()
monthly = sales.groupby("month", as_index=False)["revenue"].sum()

fig, ax = plt.subplots()
sns.lineplot(data=monthly, x="month", y="revenue", marker="o", ax=ax)
ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
plt.xticks(rotation=45)
fig.tight_layout()
plt.show()
""",
        True,
    ),
    (
        "### Step 15. Multi-line chart of monthly revenue by `region`",
        """
monthly_region = (
    sales.groupby(["month", "region"], as_index=False)["revenue"].sum()
)

fig, ax = plt.subplots()
sns.lineplot(
    data=monthly_region,
    x="month",
    y="revenue",
    hue="region",
    marker="o",
    ax=ax,
)
ax.set_title("Monthly Revenue by Region")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.legend(title="Region")
plt.xticks(rotation=45)
fig.tight_layout()
plt.show()
""",
        True,
    ),
    (
        "### Step 16. Pair plot of numeric fields, colored by `channel`",
        """
pair_df = sales[["quantity", "unit_price", "revenue", "channel"]]
g = sns.pairplot(pair_df, hue="channel", corner=True, diag_kind="kde")
g.fig.suptitle("Numeric Relationships by Channel", y=1.02)
plt.show()
""",
        True,
    ),
    (
        "### Step 17. Faceted bar charts: revenue by category in each region\n\n"
        "#### Hint: `sns.catplot` with `col='region'`.",
        """
g = sns.catplot(
    data=sales,
    x="category",
    y="revenue",
    col="region",
    kind="bar",
    estimator=sum,
    errorbar=None,
    col_wrap=2,
    height=3.6,
    aspect=1.1,
    sharey=True,
)
g.set_axis_labels("Category", "Revenue")
g.fig.suptitle("Revenue by Category across Regions", y=1.03)
plt.show()
""",
        True,
    ),
    (
        "### Step 18. Combine four views into one dashboard with `plt.subplots`",
        """
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

sns.histplot(data=sales, x="revenue", kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Revenue Distribution")

sns.barplot(data=rev_by_cat, x="category", y="revenue", ax=axes[0, 1])
axes[0, 1].set_title("Revenue by Category")
axes[0, 1].tick_params(axis="x", rotation=15)

sns.boxplot(data=sales, x="channel", y="revenue", ax=axes[1, 0])
axes[1, 0].set_title("Revenue by Channel")

sns.lineplot(
    data=monthly_region,
    x="month",
    y="revenue",
    hue="region",
    ax=axes[1, 1],
)
axes[1, 1].set_title("Monthly Revenue by Region")
axes[1, 1].tick_params(axis="x", rotation=45)

fig.suptitle("Sales Overview Dashboard", fontsize=16)
fig.tight_layout()
plt.show()
""",
        True,
    ),
    (
        "### Step 19. Annotate the bar chart and save the dashboard as a PNG\n\n"
        "Add value labels, call out the top category, then export `figures/sales_dashboard.png`.",
        """
from pathlib import Path

fig, ax = plt.subplots()
sns.barplot(data=rev_by_cat, x="category", y="revenue", ax=ax)
ax.bar_label(ax.containers[0], fmt="%.0f")
top = rev_by_cat.iloc[0]
ax.annotate(
    f"Top: {top['category']}",
    xy=(0, top["revenue"]),
    xytext=(0.6, top["revenue"] * 0.9),
    arrowprops=dict(arrowstyle="->", color="black"),
)
ax.set_title("Total Revenue by Category (annotated)")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue")
plt.show()

figures = Path("figures")
figures.mkdir(exist_ok=True)

fig, axes = plt.subplots(2, 2, figsize=(12, 9))
sns.histplot(data=sales, x="revenue", kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Revenue Distribution")
sns.barplot(data=rev_by_cat, x="category", y="revenue", ax=axes[0, 1])
axes[0, 1].set_title("Revenue by Category")
sns.boxplot(data=sales, x="channel", y="revenue", ax=axes[1, 0])
axes[1, 0].set_title("Revenue by Channel")
sns.lineplot(
    data=monthly_region, x="month", y="revenue", hue="region", ax=axes[1, 1]
)
axes[1, 1].set_title("Monthly Revenue by Region")
fig.suptitle("Sales Overview Dashboard", fontsize=16)
fig.tight_layout()
out = figures / "sales_dashboard.png"
fig.savefig(out, dpi=150, bbox_inches="tight")
print(f"Saved {out.resolve()}")
plt.show()
""",
        True,
    ),
    (
        "### BONUS: Ask a question about this dataset and answer it with a chart.\n\n"
        "Example: Do returning customers generate more revenue per order than new customers?",
        """
fig, ax = plt.subplots()
sns.barplot(
    data=sales,
    x="customer_type",
    y="revenue",
    hue="channel",
    estimator="mean",
    errorbar="sd",
    ax=ax,
)
ax.set_title("Average Order Revenue by Customer Type and Channel")
ax.set_xlabel("Customer type")
ax.set_ylabel("Average revenue")
ax.legend(title="Channel")
plt.show()
""",
        True,
    ),
]

IMPORTS = """
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# show charts inside the notebook
%matplotlib inline
"""


def build(include_solutions: bool) -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "pygments_lexer": "ipython3",
        },
    }
    cells = [md(INTRO), code(IMPORTS, empty=not include_solutions)]
    for title, solution, has_code in STEPS:
        cells.append(md(title))
        if has_code:
            cells.append(code(solution, empty=not include_solutions))
    nb["cells"] = cells
    return nb


def main():
    exercises = build(include_solutions=False)
    solutions = build(include_solutions=True)
    nbf.write(exercises, ROOT / "Exercises.ipynb")
    nbf.write(solutions, ROOT / "Solutions.ipynb")
    print("Wrote Exercises.ipynb and Solutions.ipynb")


if __name__ == "__main__":
    main()
