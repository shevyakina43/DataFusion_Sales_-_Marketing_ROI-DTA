import pandas as pd
from sqlalchemy import create_engine

def get_postgres_engine(pg_url: str):
    engine = create_engine(
        pg_url, echo=False, future=True)
    return engine

def load_orders_postgres(engine):
    query = '''
            SELECT
            FROM orders
            LIMIT 5;
            '''
    df = pd.read_sql(query, con=engine)  # считай мой запрос до
    return df