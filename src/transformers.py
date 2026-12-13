def transform_partner_a(product):
    standardised_product = {
        "partner_id": "partner_a",
        "partner_product_id": product["id"],
        "product_name": product["title"],
        "description": product["description"],
        "category": product["category"],
        "price": product["price"],
        "image_url": product["images"][0]
    }

    return standardised_product

def transform_partner_b(product):
    standardised_product = {
            "partner_id": "partner_b",
            "partner_product_id": product["id"],
            "product_name": product["title"],
            "description": product["description"],
            "category": product["category"],
            "price": product["price"],
            "image_url": product["image"]
        }
    
    return standardised_product

