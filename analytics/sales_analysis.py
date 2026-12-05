from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

DB_USER = "postgres"
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "retail_db"

from sqlalchemy.engine import URL

DATABASE_URL = URL.create(
    drivername="postgresql+pg8000",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)
engine = create_engine(DATABASE_URL)

with engine.connect() as connection:

    result = connection.execute(text("""
        SELECT
            COUNT(*) AS total_orders,
            COALESCE(SUM(total_amount), 0) AS total_revenue,
            COALESCE(SUM(quantity), 0) AS total_quantity
        FROM orders
    """))

    row = result.fetchone()

    print("\n===== RETAIL SALES ANALYTICS =====")
    print("Total Orders:", row.total_orders)
    print("Total Revenue:", row.total_revenue)
    print("Total Quantity Sold:", row.total_quantity)	
    daily_sales = connection.execute(text("""
        SELECT
            DATE(created_at) AS sales_date,
            COUNT(*) AS total_orders,
            SUM(total_amount) AS daily_revenue,
            SUM(quantity) AS total_quantity
        FROM orders
        GROUP BY DATE(created_at)
        ORDER BY sales_date
    """))

    print("\n===== DAILY SALES REPORT =====")

    for sale in daily_sales:
        print(
            "Date:", sale.sales_date,
            "| Orders:", sale.total_orders,
            "| Revenue:", sale.daily_revenue,
            "| Quantity:", sale.total_quantity
        )