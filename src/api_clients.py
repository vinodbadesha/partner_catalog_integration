import requests
import logging

logger = logging.getLogger(__name__)

PARTNER_A_URL = "https://dummyjson.com/products"
PARTNER_B_URL = "https://fakestoreapi.com/products"

def fetch_partner_a():
    try:
        response = requests.get(PARTNER_A_URL, timeout=15)
        response.raise_for_status()
        data = response.json()

        logger.info("Partner A successfully fetched %s products", len(data["products"]))
        
        return data
    except requests.RequestException as error:
        logger.exception("Partner A API fetch failed: %s", error)
        return None

def fetch_partner_b():
    try:
        response = requests.get(PARTNER_B_URL, timeout=15)
        response.raise_for_status()

        data = {"products": response.json()}
        logger.info("Partner B successfully fetched %s products", len(data["products"]))

        return data
    except requests.RequestException as error:
        logger.exception("Partner B API fetch failed: %s", error)
        return None
