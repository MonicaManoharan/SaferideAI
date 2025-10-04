import pyodbc

# Connection to SQL Server (master DB first, since SafeRideAI might not exist yet)
server = "localhost\\SQLEXPRESS"   # or your SQL Server instance
username = "sa"                    # your SQL Server username
password = "yourpassword"          # your SQL Server password
driver = "ODBC Driver 17 for SQL Server"

# Connect to master first
conn = pyodbc.connect(
    f"DRIVER={{{driver}}};SERVER={server};DATABASE=master;UID={username};PWD={password}"
)
cursor = conn.cursor()

# Step 1: Create database if it doesn’t exist
cursor.execute("IF DB_ID('SafeRideAI') IS NULL CREATE DATABASE SafeRideAI;")
conn.commit()

# Step 2: Switch to SafeRideAI DB
conn.close()
conn = pyodbc.connect(
    f"DRIVER={{{driver}}};SERVER={server};DATABASE=SafeRideAI;UID={username};PWD={password}"
)
cursor = conn.cursor()

# Step 3: Create table if it doesn’t exist
cursor.execute("""
IF OBJECT_ID('Detections', 'U') IS NULL
CREATE TABLE Detections (
    id INT IDENTITY(1,1) PRIMARY KEY,
    class_name NVARCHAR(50),
    confidence FLOAT,
    image_name NVARCHAR(255),
    timestamp DATETIME DEFAULT GETDATE()
);
""")
conn.commit()

print("✅ Database and table setup complete!")

conn.close()
