# Automated Regional Economic Data Pipeline

## Project Overview
Real estate investors and regional planners need automated ways to screen geographic markets for high-yield, affordable investments. This project bridges the gap between data engineering and data analytics by providing a fully automated ETL (Extract, Transform, Load) pipeline. It pulls live data from the US Census Bureau API, cleans and structures it in Python, and models it for business intelligence reporting.

**Goal:** Built to showcase end-to-end data competency—from raw API extraction to visualization for technical internship recruitment.

## The Dashboard
* **Live Interactive Dashboard:** https://public.tableau.com/app/profile/fahad.kayani/viz/USRegionalHousingAffordabilityAnalysis/Dashboard?publish=yes

<img width="1422" height="805" alt="Tableau-Dashboard-US-Regional-Housing-Affordability- -Market-Opportunity" src="https://github.com/user-attachments/assets/817a7ff2-fb59-4fd8-9586-dc1ecb1684d9" />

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
3. Request a free US Census API key from the [official Census Developer Portal](https://api.census.gov/data/key_signup.html).
4. Add your Census API key to a `.env` file in the root directory: `CENSUS_API_KEY=your_key_here`
5. Run the pipeline: `python scripts/etl_pipeline.py`
