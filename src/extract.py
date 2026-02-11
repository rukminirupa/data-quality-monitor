import pandas as pd
from src.db_connection import get_connection

def extract_transactions():
    conn = get_connection()
    query = """
        SELECT *
        FROM transactions
        WHERE transaction_date >= CURRENT_DATE - INTERVAL '30 days';
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df