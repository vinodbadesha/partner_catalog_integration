from src.api_clients import fetch_partner_a, fetch_partner_b


def test_partner_a_response():
    data = fetch_partner_a()

    assert data is not None
    assert "products" in data
    assert len(data["products"]) > 0


def test_partner_b_response():
    data = fetch_partner_b()

    assert data is not None
    assert "products" in data
    assert len(data["products"]) > 0