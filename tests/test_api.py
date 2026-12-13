from unittest.mock import patch, Mock
from src.api_clients import fetch_partner_a, fetch_partner_b


@patch("src.api_clients.requests.get")
def test_partner_a_response(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "products": [{"id": 1, "title": "Test Product"}]
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    data = fetch_partner_a()

    assert data is not None
    assert "products" in data
    assert len(data["products"]) > 0


@patch("src.api_clients.requests.get")
def test_partner_b_response(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = [
        {"id": 1, "title": "Test Product"}
    ]
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    data = fetch_partner_b()

    assert data is not None
    assert "products" in data
    assert len(data["products"]) > 0