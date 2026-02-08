import duckdb
import sys

def ingest_data():
    # 1. Connect and create the physical file
    con = duckdb.connect('warehouse.db')
    
    # 2. Setup the schema
    con.execute("CREATE SCHEMA IF NOT EXISTS blog_analysis;")
    
    # 3. Load data with deduplication (DISTINCT)
    # We use the path directly as required by the test
    con.execute("""
        CREATE OR REPLACE TABLE blog_analysis.votes AS 
        SELECT DISTINCT * FROM read_json_auto('uncommitted/votes.jsonl');
    """)
    
    con.close()
    print("Ingestion complete: warehouse.db created.")

# This block is CRITICAL. Without it, the test script runs your file 
# but nothing actually executes.
if __name__ == "__main__":
    ingest_data()