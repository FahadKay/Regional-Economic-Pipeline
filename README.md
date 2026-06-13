# Automated Regional Economic Data Pipeline

## Project Overview
Real estate investors and regional planners need automated ways to screen geographic markets for high-yield, affordable investments. This project is a fully automated ETL (Extract, Transform, Load) pipeline that pulls live data from the US Census Bureau API, cleans and structures it in Python, and models it for business intelligence reporting.

## Architecture & Tools
* **Data Extraction:** Python (`requests`, `json`) via US Census ACS 5-Year API.
* **Data Transformation:** Python (`pandas`) for flattening nested JSON, handling missing values, and calculating business KPIs (Rent-to-Income Ratio).
* **Data Modeling:** Excel (Power Query) to establish a relational data model.
* **Visualization:** Tableau Public.

## Business Problem Solved
Instead of manually downloading and cleaning static `.csv` files every year, this pipeline extracts:
* Total Population
* Median Household Income
* Median Contract Rent
It automatically computes the **Rent-to-Income Ratio** across all 50 states, allowing analysts to instantly identify housing affordability bottlenecks and prime investment markets.

## How to Run Locally
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Add your Census API key to a `.env` file: `CENSUS_API_KEY=your_key_here`
4. Run the pipeline: `python scripts/etl_pipeline.py`