import requests
import pandas as pd
import os

def extract_who_data():
    """
    Extracts real WHO health data for African countries.
    We're pulling:
    1. Life expectancy data
    2. Child mortality data  
    3. Malaria incidence data
    """
    
    print("Extracting WHO health data for Africa...")
    
    # WHO Global Health Observatory API - completely free, no key needed
    base_url = "https://ghoapi.azureedge.net/api"
    
    # African country codes
    african_countries = [
        "NGA", "GHA", "KEN", "ZAF", "ETH", "EGY", "TZA", 
        "UGA", "CIV", "SEN", "ZMB", "ZWE", "CMR", "AGO", "MOZ"
    ]
    
    # Indicators we want to pull
    indicators = {
        "WHOSIS_000001": "life_expectancy",
        "MDG_0000000007": "child_mortality_rate",
        "MALARIA_EST_INCIDENCE": "malaria_incidence"
    }
    
    all_data = []
    
    for indicator_code, indicator_name in indicators.items():
        print(f"  Fetching {indicator_name}...")
        try:
            url = f"{base_url}/{indicator_code}?$filter=SpatialDim in ({','.join([repr(c) for c in african_countries])})"
            response = requests.get(url, timeout=30)
            
            if response.status_code == 200:
                data = response.json()
                if "value" in data:
                    for record in data["value"]:
                        all_data.append({
                            "country_code": record.get("SpatialDim"),
                            "year": record.get("TimeDim"),
                            "indicator": indicator_name,
                            "value": record.get("NumericValue"),
                            "source": "WHO GHO API"
                        })
                    print(f"    ✓ Got {len(data['value'])} records for {indicator_name}")
            else:
                print(f"    ✗ Failed to fetch {indicator_name}: {response.status_code}")
                
        except Exception as e:
            print(f"    ✗ Error fetching {indicator_name}: {e}")
    
    df = pd.DataFrame(all_data)
    print(f"\nTotal records extracted: {len(df)}")
    return df

if __name__ == "__main__":
    df = extract_who_data()
    print(df.head(10))
    df.to_csv("raw_data.csv", index=False)
    print("\nRaw data saved to raw_data.csv")