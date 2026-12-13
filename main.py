import sqlite3
import logging
from src.logging_config import startup_logging
from src.api_clients import fetch_partner_a, fetch_partner_b
from src.transformers import transform_partner_b, transform_partner_a
from src.validators import validate_product_catalog
from src.database import insert_product, create_products_table, create_connection

startup_logging()
logger = logging.getLogger(__name__)

def run_pipeline():
    logger.info("==========PIPELINE STARTED==========")

    # Fetching Partner Data from APIs
    partner_a_data = None
    partner_b_data = None

    try:
        partner_a_data = fetch_partner_a()
    except Exception:
        logger.exception("Unexpected error occured while fetching partner A")

    try:
        partner_b_data = fetch_partner_b()
    except Exception:
        logger.exception("Unexpected error occured while fetching partner B")

    # Transfer Partner Data 
    partner_a_products = []
    partner_b_products = []

    if partner_a_data is not None: # makes sure fetching data from partner B is not affected
        for product in partner_a_data["products"]:
            try:
                transformed_product = transform_partner_a(product)
                partner_a_products.append(transformed_product)
            except(KeyError, TypeError, ValueError) as error:
                logger.exception("Partner A product transformation failed: %s", error)

        logger.info("Partner A transformation completed: %s products", len(partner_a_products))
    else:
        logger.warning("Skipping Partner A: No Data Available")

    if partner_b_data is not None: # makes sure of fetching data from partner A is not affected
        for product in partner_b_data["products"]:
            try:
                transformed_product = transform_partner_b(product)
                partner_b_products.append(transformed_product)
            except(TypeError, ValueError, KeyError) as error:
                logger.exception("Partner B product transformation failed: %s", error)
        logger.info("Partner B transformation completed: %s products", len(partner_b_products))
    else:
        logger.warning("Skipping Partner B: No Data Available")
        

    # Combine products from both partners
    universal_catalog = partner_a_products + partner_b_products

    logger.info("Total transformed products: %s", len(universal_catalog))

    # Validate Products
    valid_products, invalid_products = validate_product_catalog(universal_catalog)

    logger.info("Valid Products: %s", len(valid_products))
    logger.info("Invalid Products: %s", len(invalid_products))

    # Store valid products in database
    connection = None

    inserted = 0
    updated = 0
    integrity_error_count = 0

    try:
        connection = create_connection()
        create_products_table(connection)

        
        for product in valid_products:
            result = insert_product(connection, product)

            if result == "inserted":
                inserted += 1
            elif result == "updated":
                updated += 1
            elif result == "integrity error":
                integrity_error_count += 1
            else:
                logger.warning("Unexpected database result: %s", result)
    except sqlite3.Error:
        logger.exception("Database operation failed")
    finally:
        if connection is not None:
            connection.close()
            logger.info("Database connection closed")

    # EXECUTION SUMMARY
    logger.info("==========PIPELINE SUMMARY==========")
    logger.info("Total fetched and transformed: %s", len(universal_catalog))
    logger.info("Valid Products: %s", len(valid_products))
    logger.info("Invalid Products: %s", len(invalid_products))
    logger.info("Inserted: %s", inserted)
    logger.info("Updated: %s", updated)
    logger.info("Integrity Errors: %s", integrity_error_count)
    logger.info("==========PIPELINE COMPLETED==========")

    
if __name__ == "__main__":
    run_pipeline()
