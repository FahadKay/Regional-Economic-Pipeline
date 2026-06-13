import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def run_census_pipeline():
    print("Starting Secure ETL Pipeline...")
    
    api_key = os.getenv("CENSUS_API_KEY")
    if not api_key:
        raise ValueError("CRITICAL ERROR: CENSUS_API_KEY not found in .env file.")
    
    # EXTRACTION
    url = "https://api.census.gov/data/2022/acs/acs5"
    params = {
        "get": "NAME,B01003_001E,B19013_001E,B25058_001E",
        "for": "state:*",
        "key": api_key
    }
    
    print("Fetching live data from US Census API...")
    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        raise Exception(f"API Request Failed: {response.status_code}. Response: {response.text}")
        
    raw_data = response.json()
    
    # TRANSFORMATION
    print("Flattening JSON and cleaning data...")
    headers = raw_data[0]
    rows = raw_data[1:]
    
    df = pd.DataFrame(rows, columns=headers)
    df = df.rename(columns={
        "NAME": "State_Name",
        "B01003_001E": "Total_Population",
        "B19013_001E": "Median_Household_Income",
        "B25058_001E": "Median_Contract_Rent"
    })
    
    # Enforce data types and handle Census missing value codes (negative numbers)
    numeric_cols = ["Total_Population", "Median_Household_Income", "Median_Contract_Rent"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        df.loc[df[col] < 0, col] = None
        
    # Calculate Business KPI
    df["Rent_to_Income_Ratio"] = (df["Median_Contract_Rent"] * 12) / df["Median_Household_Income"]
    df = df.drop(columns=["state"])
    
    # LOADING 
    # Ensure the data directory exists
    os.makedirs('../data', exist_ok=True)
    output_path = '../data/clean_regional_indicators.xlsx'
    
    print(f"Exporting clean dataset to {output_path}...")
    df.to_excel(output_path, index=False, sheet_name='Regional_Data')
    print("Pipeline Execution Complete!")

if __name__ == "__main__":
    run_census_pipeline()