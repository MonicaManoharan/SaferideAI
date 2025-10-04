import pyodbc
import pandas as pd

# Same config as in create_db.py
server = "localhost\\SQLEXPRESS"   # Your SQL Server instance
username = "sa"                    # Your SQL Server username
password = "yourpassword"          # Your SQL Server password
driver = "ODBC Driver 17 for SQL Server"
database = "SafeRideAI"

def get_connection():
    return pyodbc.connect(
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password}"
    )

# Insert a fake detection
def insert_test_record():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Detections (class_name, confidence, image_name) VALUES (?, ?, ?)",
        ("Without Helmet", 0.95, "test.jpg")
    )
    conn.commit()
    conn.close()
    print("✅ Test detection inserted!")

# Fetch recent detections
def fetch_records():
    conn = get_connection()
    df = pd.read_sql("SELECT TOP 5 * FROM Detections ORDER BY timestamp DESC", conn)
    conn.close()
    print("📊 Recent Records:")
    print(df)

if __name__ == "__main__":
    insert_test_record()
    fetch_records()
