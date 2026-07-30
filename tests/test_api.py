def test_last_price_not_found(client):
    response = client.get(
        "/prices/last-price?ticker=test"
    )

    assert response.status_code == 404

def test_api_returns_price(client):
    response = client.get(
        "/prices/last-price?ticker=btc_usd"
    )

    assert response.status_code == 200