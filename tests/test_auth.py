"""Tests for SD-1 (register) and SD-2 (log in)."""


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_register_creates_account(client):
    r = client.post("/auth/register", json={"email": "Anna@Example.com", "password": "secret123"})
    assert r.status_code == 201
    assert r.json()["email"] == "anna@example.com"
    assert r.json()["role"] == "user"
    assert "password" not in r.text


def test_register_rejects_short_password(client):
    r = client.post("/auth/register", json={"email": "anna@example.com", "password": "123"})
    assert r.status_code == 422


def test_register_rejects_duplicate_email(client):
    body = {"email": "anna@example.com", "password": "secret123"}
    client.post("/auth/register", json=body)
    assert client.post("/auth/register", json=body).status_code == 409


def test_login_returns_token(client):
    client.post("/auth/register", json={"email": "anna@example.com", "password": "secret123"})
    r = client.post("/auth/login", data={"username": "anna@example.com", "password": "secret123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.json()["email"] == "anna@example.com"


def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "anna@example.com", "password": "secret123"})
    r = client.post("/auth/login", data={"username": "anna@example.com", "password": "wrong-pass"})
    assert r.status_code == 401


def test_protected_endpoint_needs_token(client):
    assert client.get("/auth/me").status_code == 401
