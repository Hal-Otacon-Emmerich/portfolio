import pytest

from conftest import TEST_PASSWORD, TEST_USERNAME

def test_login_wrong_password(client):
    r = client.post("/api/auth/login",
        data = {
            "username": TEST_USERNAME,
            "password": "Wrong-password"
        }
    )

    assert r.status_code == 401

def test_me(client, auth_header):
    r = client.get("/api/auth/me", headers=auth_header)
    assert r.status_code == 200
    
    json = r.json()
    assert json == {"username": "admin"}

def test_me_junk_token(client):
    r = client.get("/api/auth/me",
        headers={"Authorization": "Bearer junk"}
    )

    assert r.status_code == 401


@pytest.mark.parametrize("method, path", [
    ("GET", "/api/admin/profile"),
    ("PUT", "/api/admin/profile"),

    ("GET", "/api/admin/experience"),
    ("GET", "/api/admin/experience/x"),
    ("POST", "/api/admin/experience"),
    ("PUT", "/api/admin/experience/order"),
    ("PUT", "/api/admin/experience/x"),
    ("DELETE", "/api/admin/experience/x"),

    ("GET", "/api/admin/projects"),
    ("GET", "/api/admin/projects/x"),
    ("POST", "/api/admin/projects"),
    ("PUT", "/api/admin/projects/order"),
    ("PUT", "/api/admin/projects/x"),
    ("DELETE", "/api/admin/projects/x"),

    ("GET", "/api/admin/stack"),
    ("GET", "/api/admin/stack/x"),
    ("POST", "/api/admin/stack"),
    ("PUT", "/api/admin/stack/order"),
    ("PUT", "/api/admin/stack/x"),
    ("DELETE", "/api/admin/stack/x"),
])
def test_admin_requires_token(client, method, path):
    r = client.request(method, path)
    assert r.status_code == 401