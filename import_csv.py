import csv
import sqlite3
import os

DB_NAME = 'trustshield.db'
CSV_DIR = 'csv'

FILES = {
    'trustshield_users.csv': 'users',
    'trustshield_risk_rules.csv': 'risk_rules',
    'trustshield_risk_profiles.csv': 'risk_profiles',
    'trustshield_events.csv': 'events'
}

def import_data():
    if not os.path.exists(DB_NAME):
        print(f"Database {DB_NAME} not found!")
        return

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for csv_file, table_name in FILES.items():
        file_path = os.path.join(CSV_DIR, csv_file)
        if not os.path.exists(file_path):
            print(f"Skipping {csv_file} (Not found)")
            continue

        print(f"Importing {csv_file} into {table_name}...")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            # Get columns from first row headers
            columns = reader.fieldnames
            placeholders = ', '.join(['?'] * len(columns))
            col_names = ', '.join(columns)
            
            query = f"INSERT OR IGNORE INTO {table_name} ({col_names}) VALUES ({placeholders})"
            
            count = 0
            for row in reader:
                # Prepare values in order of columns
                values = [row[col] for col in columns]
                try:
                    cursor.execute(query, values)
                    count += 1
                except Exception as e:
                    print(f"Error inserting row in {table_name}: {e}")
            
            print(f"  - Processed {count} rows.")

    conn.commit()
    conn.close()
    print("Import complete.")

if __name__ == "__main__":
    import_data()
