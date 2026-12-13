# Validating Partner ID

def validate_partner_id(product):
    partner_id = product.get("partner_id")
    if isinstance(partner_id, str):
        partner_id = partner_id.strip()
        if partner_id == "":
            return None, "Partner ID is missing or invalid"
        product["partner_id"] = partner_id
        return product, None
    return None, "Partner ID is missing or invalid"

# Validating Partner Product ID

def validate_partner_product_id(product):
    partner_product_id = product.get("partner_product_id")
    if isinstance(partner_product_id, bool):
        return None, "Partner product ID cannot be boolean"

    try:
        if isinstance(partner_product_id, int):
            pass
        elif isinstance(partner_product_id, float):
            if partner_product_id.is_integer():
                partner_product_id = int(partner_product_id)
            else:
                return None, "Partner Product ID is invalid"

        elif isinstance(partner_product_id, str):
            partner_product_id = int(partner_product_id.strip())
        else:
            return None, "Partner Product ID must be a valid numerical value"
    except (ValueError, TypeError):
        return None, "Partner product ID must be a valid numerical value"

    if partner_product_id <= 0:
        return None, "Partner product ID must be greater than zero"

    product["partner_product_id"] = partner_product_id
    return product, None

# Validating Category

def validate_category(product):
    category = product.get("category")
    if isinstance(category, str):
        category = category.strip()
        if category == "":
            return None, "Category is missing or invalid"
        product["category"] = category
        return product, None

    return None, "Category is missing or invalid"

# Validating Product Name

def validate_product(product):
    name = product.get("product_name")
    if isinstance(name, str):
        name = name.strip()
        if name == "":
            return None, "Product name is missing or invalid"
        product["product_name"] = name
        return product, None
    return None, "Product name is missing or invalid"

# Validating Product Price

def validate_price(product):
    price = product.get("price")

    if isinstance(price, bool):
        return None, "Price cannot be boolean"
    
    try:
        price = float(price)
    except (ValueError, TypeError):
        return None, "Price must be a valid numerical value"

    if price <= 0:
        return None, "Price must be greater than zero"

    product["price"] = price
    return product, None

# Check duplicates

def check_duplicate_product(product, seen_products):
    partner_id = product.get("partner_id")
    partner_product_id = product.get("partner_product_id")
    item = (partner_id, partner_product_id)

    if item in seen_products:
        return None, "Product already exists"
    else:
        seen_products.add(item)

    return product, None

def validate_single_catalog(product, seen_products):
    prod, name_rejection_reason = validate_product(product)
    if prod is None:
        return None, name_rejection_reason
    
    price, price_rejection_reason = validate_price(prod)
    if price is None:
        return None, price_rejection_reason

    partner_id, partner_id_rejection_reason = validate_partner_id(price)
    if partner_id is None:
        return None, partner_id_rejection_reason

    partner_product_id, partner_product_id_rejection_reason = validate_partner_product_id(partner_id)
    if partner_product_id is None:
        return None, partner_product_id_rejection_reason

    category, category_rejection_reason = validate_category(partner_product_id)
    if category is None:
        return None, category_rejection_reason

    duplicacy, duplicate_rejection_reason = check_duplicate_product(category, seen_products)
    if duplicacy is None:
        return None, duplicate_rejection_reason
    

    validated_product = duplicacy
    return validated_product, None

def validate_product_catalog(universal_catalog):
    valid_products = []
    invalid_products = []
    seen_products = set()

    for item in universal_catalog:
        original_product = item.copy()
        product, reason_for_rejection = validate_single_catalog(item, seen_products)

        if reason_for_rejection is None:
            valid_products.append(product)
        else:
            invalid_products.append({
                "product": original_product,
                "rejection_reason": reason_for_rejection
            })

    return valid_products, invalid_products