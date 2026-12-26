# Sales Performance & Business Insights Analysis

A portfolio-ready Business Analytics project using a synthetic retail sales dataset. It demonstrates data cleaning, KPI analysis, SQL querying, Python analysis, visualization, and business recommendations.

## Business problem
A retail business wants to understand what drives revenue and profit, which regions and product categories perform best, and where management should focus improvement efforts.

## Tools
- Python (pandas, matplotlib)
- SQL (portable SQL; tested conceptually for SQLite/PostgreSQL)
- CSV dataset
- Optional: Excel or Power BI for an interactive dashboard

## Repository structure
```text
business-analytics-sales-project/
├── data/
│   └── sales_data.csv
├── outputs/
│   └── (generated charts and summary CSVs appear here)
├── sql/
│   └── analysis_queries.sql
├── src/
│   └── analyze_sales.py
├── requirements.txt
└── README.md
```

## Dataset
The included dataset is synthetic and created for learning/portfolio demonstration. It contains 600 order records from 2024–2025 with:
- Order ID and order date
- Region, category, and product
- Quantity, unit price, and discount
- Revenue, cost, and profit
- New vs returning customer type

Do not describe this as real company data.

## Run the analysis
1. Install Python 3.9+.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   python src/analyze_sales.py
   ```
4. Check the `outputs/` folder for KPI summary, category/region summaries, and charts.

## Key questions
1. What are total revenue, total profit, and overall profit margin?
2. Which product categories contribute the most revenue and profit?
3. Which regions perform best?
4. How does revenue change month by month?
5. Do returning customers contribute a larger share of revenue?
6. How do discounts relate to profit?

## SQL practice
Open `sql/analysis_queries.sql` and run the queries against a table named `sales`. For SQLite, import `data/sales_data.csv` as a table named `sales`.

## Business recommendations
After running the analysis, write recommendations based on the actual outputs. Examples of areas to investigate:
- Invest in consistently profitable categories and regions.
- Review discounting where higher discounts coincide with weaker profit margins.
- Build retention campaigns if returning customers have higher value.
- Investigate low-performing regions before reallocating sales resources.

## Suggested Power BI dashboard
Create four sections:
- KPI cards: Revenue, Profit, Profit Margin, Orders
- Monthly trend: Revenue and profit by month
- Product analysis: Revenue/profit by category and product
- Regional analysis: Revenue and profit by region

Suggested slicers: Order Date, Region, Category, Customer Type.

## Portfolio note
This project uses generated sample data. In an interview, explain your workflow, the assumptions in the dataset, the metrics you calculated, and how your recommendations follow from the analysis.
