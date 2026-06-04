import pandas as pd
import numpy as np

# Country code to full name mapping
COUNTRY_NAMES = {
    "NGA": "Nigeria",
    "GHA": "Ghana",
    "KEN": "Kenya",
    "ZAF": "South Africa",
    "ETH": "Ethiopia",
    "EGY": "Egypt",
    "TZA": "Tanzania",
    "UGA": "Uganda",
    "CIV": "Ivory Coast",
    "SEN": "Senegal",
    "ZMB": "Zambia",
    "ZWE": "Zimbabwe",
    "CMR": "Cameroon",
    "AGO": "Angola",
    "MOZ": "Mozambique"
}

# African regions
COUNTRY_REGIONS = {
    "NGA": "West Africa",
    "GHA": "West Africa",
    "CIV": "West Africa",
    "SEN": "West Africa",
    "KEN": "East Africa",
    "ETH": "East Africa",
    "TZA": "East Africa",
    "UGA": "East Africa",
    "MOZ": "East Africa",
    "ZAF": "Southern Africa",
    "ZMB": "Southern Africa",
    "ZWE": "Southern Africa",
    "AGO": "Southern Africa",
    "EGY": "North Africa",
    "CMR": "Central Africa"
}

def transform_data(df):
    print("Transforming data...")

    # 1. Drop rows with no value
    before = len(df)
    df = df.dropna(subset=["value", "year", "country_code"])
    print(f"  ✓ Removed {before - len(df)} rows with missing values")

    # 2. Filter to years 2000 onwards
    df = df[df["year"] >= 2000]
    print(f"  ✓ Filtered to year 2000+: {len(df)} records remaining")

    # 3. Add country full names
    df["country_name"] = df["country_code"].map(COUNTRY_NAMES)
    df = df.dropna(subset=["country_name"])
    print(f"  ✓ Added country names")

    # 4. Add region
    df["region"] = df["country_code"].map(COUNTRY_REGIONS)
    print(f"  ✓ Added regions")

    # 5. Round values to 2 decimal places
    df["value"] = df["value"].round(2)

    # 6. Rename columns clearly
    df = df.rename(columns={"year": "year", "value": "metric_value"})

    # 7. Add data quality flag
    df["data_quality"] = "validated"

    # 8. Sort by country and year
    df = df.sort_values(["country_name", "indicator", "year"])

    # 9. Reset index
    df = df.reset_index(drop=True)

    print(f"\nTransformation complete! {len(df)} clean records ready.")
    print(f"\nSample of clean data:")
    print(df.head(10))

    print(f"\nCountries included: {df['country_name'].nunique()}")
    print(f"Year range: {df['year'].min()} - {df['year'].max()}")
    print(f"Indicators: {df['indicator'].unique()}")

    return df

if __name__ == "__main__":
    df_raw = pd.read_csv("raw_data.csv")
    df_clean = transform_data(df_raw)
    df_clean.to_csv("clean_data.csv", index=False)
    print("\nClean data saved to clean_data.csv")