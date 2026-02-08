import duckdb
from pathlib import Path


def get_connection():
    """
    Returns a DuckDB connection to the warehouse database.
    The database file must live in the project root as `warehouse.db`.
    """
    return duckdb.connect("warehouse.db")
