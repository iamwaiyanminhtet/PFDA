"""Given helpers for the week 3 pipeline. Use them; do not edit them."""

import os

from sqlalchemy import create_engine


def check_missing(df):
    """Return the total number of missing values in the DataFrame."""
    return int(df.isna().sum().sum())


def check_duplicates(df):
    """Return the number of rows that repeat an earlier row in every column."""
    return int(df.duplicated().sum())


def get_engine():
    """Build a SQLAlchemy engine from the PG* environment variables.

    An engine is not a connection yet: it opens connections when a query runs.
    """
    host = os.environ["PGHOST"]
    port = os.environ["PGPORT"]
    user = os.environ["PGUSER"]
    password = os.environ["PGPASSWORD"]
    database = os.environ["PGDATABASE"]
    url = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{database}"
    return create_engine(url)


def save_to_database(df, table="green_trips"):
    """Write df to a table in the database.

    "replace" rebuilds the table, so running twice does not add the rows twice.
    """
    df.to_sql(table, get_engine(), if_exists="replace", index=False, chunksize=10_000)
