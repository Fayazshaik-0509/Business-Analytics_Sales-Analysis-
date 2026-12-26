from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])

# Basic validation and cleaning
df = df.drop_duplicates(subset="order_id")
df = df.dropna(subset=["order_date", "region", "category", "revenue", "profit"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["profit_margin_pct"] = (df["profit"] / df["revenue"].replace(0, pd.NA)) * 100

# Core KPIs
kpis = pd.DataFrame([{
    "orders": df["order_id"].nunique(),
    "units_sold": int(df["quantity"].sum()),
    "total_revenue": round(df["revenue"].sum(), 2),
    "total_cost": round(df["cost"].sum(), 2),
    "total_profit": round(df["profit"].sum(), 2),
    "profit_margin_pct": round(df["profit"].sum() / df["revenue"].sum() * 100, 2),
    "average_order_value": round(df["revenue"].sum() / df["order_id"].nunique(), 2),
}])
kpis.to_csv(OUT / "kpi_summary.csv", index=False)

category = df.groupby("category", as_index=False).agg(
    orders=("order_id", "nunique"),
    units_sold=("quantity", "sum"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum")
)
category["profit_margin_pct"] = category["profit"] / category["revenue"] * 100
category.sort_values("revenue", ascending=False).to_csv(OUT / "category_summary.csv", index=False)

region = df.groupby("region", as_index=False).agg(
    orders=("order_id", "nunique"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum")
)
region["profit_margin_pct"] = region["profit"] / region["revenue"] * 100
region.sort_values("revenue", ascending=False).to_csv(OUT / "region_summary.csv", index=False)

monthly = df.groupby("month", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
monthly.to_csv(OUT / "monthly_summary.csv", index=False)

customer = df.groupby("customer_type", as_index=False).agg(
    orders=("order_id", "nunique"), revenue=("revenue", "sum"), profit=("profit", "sum")
)
customer.to_csv(OUT / "customer_summary.csv", index=False)

# Charts
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", label="Revenue")
plt.plot(monthly["month"], monthly["profit"], marker="o", label="Profit")
plt.title("Monthly Revenue and Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=60, ha="right")
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "monthly_revenue_profit.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 5))
cat_plot = category.sort_values("revenue", ascending=True)
plt.barh(cat_plot["category"], cat_plot["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig(OUT / "revenue_by_category.png", dpi=160)
plt.close()

plt.figure(figsize=(8, 5))
reg_plot = region.sort_values("profit", ascending=True)
plt.barh(reg_plot["region"], reg_plot["profit"])
plt.title("Profit by Region")
plt.xlabel("Profit")
plt.tight_layout()
plt.savefig(OUT / "profit_by_region.png", dpi=160)
plt.close()

print("Analysis complete. See the outputs/ folder.")
print(kpis.to_string(index=False))
