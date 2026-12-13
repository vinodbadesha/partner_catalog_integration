import sqlite3
import logging

logger = logging.getLogger(__name__)

def create_connection():
    connection = sqlite3.connect("catalog.db")

    logger.info("Database is connected successfully")
    return connection

def create_products_table(connection):
    connection.execute("""
        create table if not exists products(
            catalog_product_id integer primary key autoincrement,
            partner_id text,
            partner_product_id integer,
            product_name text,
            description text,
            category text,
            price real,
            image_url text,
            unique(partner_id, partner_product_id)
        )
    """)

    logger.info("Products table is ready")

    connection.commit()

def insert_product(connection, product):
    values = (
        product["partner_id"],
        product["partner_product_id"],
        product["product_name"],
        product["description"],
        product["category"], 
        product["price"], 
        product["image_url"]
    )

    try:
        connection.execute("""
            insert into products (
                partner_id, partner_product_id, product_name, description, category, price, image_url
            )
            values (?, ?, ?, ?, ?, ?, ?)
        """, values)

        connection.commit()
        return "inserted"
    except sqlite3.IntegrityError as error:
        if "UNIQUE constraint failed" in str(error):
            return "already exists"

        logger.exception("Database integrity error")
        return "integrity error"