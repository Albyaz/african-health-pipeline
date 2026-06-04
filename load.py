import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()

def load_data(df):
    print("Loading data into PostgreSQL (Neon)...")
    
    DATABASE_URL = os.getenv("DATABASE_URL")
    
    if not DATABASE_URL:
        print("ERROR: DATABASE_URL not found in .env file")
        return
    
    # Create engine
    engine = create_engine(DATABASE_URL)
    
    # Create tables
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS health_metrics (
                id SERIAL PRIMARY KEY,
                country_code VARCHAR(10),
                country_name VARCHAR(100),
                region VARCHAR(50),
                year INTEGER,
                indicator VARCHAR(100),
                metric_value FLOAT,
                source VARCHAR(100),
                data_quality VARCHAR(50),
                loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Clear existing data before reload
        conn.execute(text("DELETE FROM health_metrics"))
        conn.commit()
        print("  ✓ Table created/cleared")
    
    # Load data
    df.to_sql(
        "health_metrics",
        engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=500
    )
    
    # Verify
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM health_metrics"))
        count = result.fetchone()[0]
        print(f"  ✓ {count} records loaded into database")
        
        print("\nSample from database:")
        result = conn.execute(text("""
            SELECT country_name, year, indicator, metric_value, region
            FROM health_metrics
            ORDER BY country_name, year
            LIMIT 10
        """))
        for row in result:
            print(f"  {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
    
    print("\nLoad complete!")

if __name__ == "__main__":
    df = pd.read_csv("clean_data.csv")
    load_data(df)