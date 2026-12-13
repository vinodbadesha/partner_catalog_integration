from src.database import create_connection, create_products_table, insert_product

connection = create_connection()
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

print(insert_product(connection, product))
print("Success")

c = connection.execute("select * from products")
print(c.fetchall())

connection.close()