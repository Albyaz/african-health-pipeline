from extract import extract_who_data
from transform import transform_data
from load import load_data
from datetime import datetime

def run_pipeline():
    print("=" * 60)
    print("AFRICAN HEALTH DATA PIPELINE")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Step 1 - Extract
    print("\n[STEP 1/3] EXTRACTING...")
    df_raw = extract_who_data()
    
    # Step 2 - Transform
    print("\n[STEP 2/3] TRANSFORMING...")
    df_clean = transform_data(df_raw)
    
    # Step 3 - Load
    print("\n[STEP 3/3] LOADING...")
    load_data(df_clean)
    
    print("\n" + "=" * 60)
    print("PIPELINE COMPLETE!")
    print(f"Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

if __name__ == "__main__":
    run_pipeline()