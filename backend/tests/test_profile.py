import pytest
from payloads import PROFILE_1

PUBLIC_URL = "/api/profile"
ADMIN_URL = "/api/admin/profile"

@pytest.fixture
def profile(client, auth_header):
    r = client.put(ADMIN_URL, 
        json=PROFILE_1,
        headers=auth_header
    )

    assert r.status_code == 200

def test_empty(client, auth_header):
    r = client.get(PUBLIC_URL)
    assert r.status_code == 404

def test_create(client, auth_header, profile):
    r = client.get(PUBLIC_URL)
    assert r.status_code == 200
    assert r.json() == PROFILE_1

def test_put_update(client, auth_header, profile):
    changed = {**PROFILE_1, "status": {"ru": "Занят", "en": "Busy"}}
    r = client.put(ADMIN_URL,
        json=changed,
        headers=auth_header
    )
    assert r.status_code == 200
    assert client.get(PUBLIC_URL).json() == changed


def test_put_invalid(client, auth_header, profile):
    r = client.put(ADMIN_URL,
        json={"name": "x"},
        headers=auth_header
    )

    assert r.status_code == 422