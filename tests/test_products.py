"""Tests for the product shelf: SD-3 (add), SD-4 (edit/remove), SD-5 (expiry)."""

from datetime import date, timedelta

PRODUCT = {
    "name": "Gentle Cleanser",
    "brand": "CeraVe",
    "type": "cleanser",
    "opened_on": "2026-12-01",
    "months_after_opening": 12,
}


def test_add_product_calculates_expiry(client, auth_headers):
    r = client.post("/products", json=PRODUCT, headers=auth_headers)
    assert r.status_code == 201
    assert r.json()["expires_on"] == "2027-12-01"


def test_shelf_lists_only_my_products(client, auth_headers):
    client.post("/products", json=PRODUCT, headers=auth_headers)
    client.post("/auth/register", json={"email": "bob@example.com", "password": "secret123"})
    token = client.post(
        "/auth/login", data={"username": "bob@example.com", "password": "secret123"}
    ).json()["access_token"]
    bob = {"Authorization": f"Bearer {token}"}
    assert client.get("/products", headers=bob).json() == []
    assert len(client.get("/products", headers=auth_headers).json()) == 1


def test_edit_product(client, auth_headers):
    pid = client.post("/products", json=PRODUCT, headers=auth_headers).json()["id"]
    r = client.patch(f"/products/{pid}", json={"opened_on": "2027-01-01"}, headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["expires_on"] == "2028-01-01"


def test_delete_product(client, auth_headers):
    pid = client.post("/products", json=PRODUCT, headers=auth_headers).json()["id"]
    assert client.delete(f"/products/{pid}", headers=auth_headers).status_code == 204
    assert client.get("/products", headers=auth_headers).json() == []


def test_expired_product_is_marked(client, auth_headers):
    old = dict(PRODUCT, opened_on=str(date.today() - timedelta(days=400)))
    r = client.post("/products", json=old, headers=auth_headers)
    assert r.json()["status"] == "expired"


def test_cannot_touch_someone_elses_product(client, auth_headers):
    pid = client.post("/products", json=PRODUCT, headers=auth_headers).json()["id"]
    client.post("/auth/register", json={"email": "bob@example.com", "password": "secret123"})
    token = client.post(
        "/auth/login", data={"username": "bob@example.com", "password": "secret123"}
    ).json()["access_token"]
    bob = {"Authorization": f"Bearer {token}"}
    assert client.delete(f"/products/{pid}", headers=bob).status_code == 404
