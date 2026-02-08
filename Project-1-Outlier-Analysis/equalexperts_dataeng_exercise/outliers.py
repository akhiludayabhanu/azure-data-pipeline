import duckdb
import sys

def calculate_outliers():
    con = duckdb.connect('warehouse.db')
    try:
        con.execute("CREATE SCHEMA IF NOT EXISTS blog_analysis")
        
        # We use TRY_CAST to safely convert the string to a timestamp
        sql = """
        CREATE OR REPLACE VIEW blog_analysis.outlier_weeks AS 
        WITH weekly_counts AS (
            SELECT 
                CAST(date_part('year', TRY_CAST("CreationDate" AS TIMESTAMP)) AS INTEGER) AS Year,
                CAST(date_part('week', TRY_CAST("CreationDate" AS TIMESTAMP)) AS INTEGER) AS WeekNumber,
                COUNT(*) AS VoteCount
            FROM blog_analysis.votes
            GROUP BY 1, 2
        ),
        stats AS (
            SELECT AVG(VoteCount) AS avg_votes FROM weekly_counts
        )
        SELECT Year, WeekNumber, VoteCount
        FROM weekly_counts, stats
        WHERE stats.avg_votes > 0 
          AND ABS(1.0 - (CAST(VoteCount AS DOUBLE) / stats.avg_votes)) > 0.2
        ORDER BY Year, WeekNumber
        """
        
        con.execute(sql)
        print("Success: outlier_weeks view created.")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        con.close()

if __name__ == "__main__":
    calculate_outliers()