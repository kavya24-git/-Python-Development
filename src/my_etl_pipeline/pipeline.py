import sqlite3
import logging
from typing import List, Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class ETLError(Exception):
    """Custom exception class for ETL pipeline errors."""
    pass

class SimpleETLPipeline:
    def __init__(self, db_name: str = "etl_output.db"):
        self.db_name = db_name

    def extract_data(self, sample_records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Extract step: Validates input records."""
        logging.info(f"Extracting {len(sample_records)} records...")
        if not isinstance(sample_records, list):
            raise ETLError("Input data must be a list of dictionaries!")
        return sample_records

    def transform_data(self, records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Transform step: Cleans text and formats numbers."""
        logging.info("Transforming data...")
        transformed = []
        for row in records:
            cleaned_row = {
                "name": str(row.get("name", "")).strip().capitalize(),
                "val": float(row.get("val", 0)) * 1.1 # Apply 10% adjustment/tax
            }
            transformed.append(cleaned_row)
        return transformed

    def load_data(self, records: List[Dict[str, Any]]) -> None:
        """Load step: Saves transformed data into SQLite DB."""
        logging.info(f"Loading {len(records)} records into database '{self.db_name}'...")
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS etl_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    val REAL
                )
            ''')
            for r in records:
                cursor.execute("INSERT INTO etl_records (name, val) VALUES (?, ?)", (r["name"], r["val"]))
            conn.commit()
            conn.close()
            logging.info("Data loaded successfully!")
        except Exception as e:
            raise ETLError(f"Database insertion failed: {e}")

    def run(self, raw_data: List[Dict[str, Any]]) -> None:
        """Runs the entire pipeline."""
        extracted = self.extract_data(raw_data)
        transformed = self.transform_data(extracted)
        self.load_data(transformed)