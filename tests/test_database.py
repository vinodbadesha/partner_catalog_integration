from src.database import create_products_table, insert_product


def test_insert_product(tmp_path):
    import sqlite3

    connection = sqlite3.connect(tmp_path / "test_catalog.db")

    create_products_table(connection)

    product = {
        "partner_id": "partner_a",
        "partner_product_id": 1999,
        "product_name": "face cream",
        "description": "used for face",
        "category": "accessories",
        "price": 100,
        "image_url": ""
    }

    result = insert_product(connection, product)

    assert result == "inserted"

    connection.close()