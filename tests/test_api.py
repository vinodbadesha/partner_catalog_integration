from src.api_clients import fetch_partner_a, fetch_partner_b

partner_a_data = fetch_partner_a()
partner_b_data = fetch_partner_b()

print("Partner A")
print(type(partner_a_data))
print("Number of products: ", len(partner_a_data["products"]))
print("First Product: ", partner_a_data["products"][0])

print("\n PARTNER B")
print(type(partner_b_data))
print("Number of products: ", len(partner_b_data))
print("First Product: ", partner_b_data[0])