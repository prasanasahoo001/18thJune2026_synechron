from playwright.sync_api import APIRequestContext


def test_get_products(before_each_test: APIRequestContext):
    response = before_each_test.get("/products", headers={"Content-Type": "application/json"})
    assert response.status == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) > 0
    assert "id" in body[0]
    assert "name" in body[0]
