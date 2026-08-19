# 📊 Retail Sales Performance Dashboard

An end-to-end analytics project: synthetic-but-realistic retail transaction data → cleaning pipeline → interactive dashboard (Streamlit) with insights derived from the data.

## Problem
A retail business wants visibility into sales performance across regions, categories, and time, plus a read on whether discounting strategy is helping or hurting profit.

## Approach
1. **Generate/clean data** (`generate_data.py`) — simulates realistic order-level transactions (6,000 rows) across 3 years, 5 regions, 3 categories, with intentional messiness (duplicates, nulls) that gets cleaned in a documented, reproducible way.
2. **Analyze** — KPIs (sales, profit, margin, AOV), monthly trend, regional performance, category mix, and discount-vs-profit relationship.
3. **Visualize** — two options included:
   - `app.py`: interactive Streamlit dashboard (Python, deployable for free)
   - `DAX_measures.md`: full Power BI setup guide with DAX measures, if you prefer to build it natively in Power BI Desktop

## Key Findings
- Clear regional performance gap — see dashboard "Key Insights" panel (auto-generated from filtered data)
- Discounts above 20% show a measurable profit trade-off worth investigating
- Sales show seasonal peaks — useful for inventory/staffing planning

## How to Run

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd retail-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Re)generate the dataset
python generate_data.py

# 4. Launch the dashboard
streamlit run app.py
```

Dashboard opens at `http://localhost:8501`.


## Tech Stack
`pandas` · `numpy` · `streamlit` · `plotly`

## Project Structure
```
retail-dashboard/
├── generate_data.py        # data generation + cleaning pipeline
├── retail_sales_data.csv   # cleaned dataset 
├── retail_sales_data_raw.csv  # raw/messy version, shows the "before"
├── app.py                  # Streamlit dashboard      
├── requirements.txt
└── README.md
```
