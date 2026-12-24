import pytest
from payloads import EXPERIENCE_1, EXPERIENCE_2

PUBLIC_URL = "/api/experience"
ADMIN_URL = "/api/admin/experience"

@pytest.fixture
def two_items(client, auth_header):
    for item in (EXPERIENCE_1, EXPERIENCE_2):
        r = client.post(ADMIN_URL, json=item, headers=auth_header)
        assert r.status_code == 201

def test_create(client, two_items):
    assert client.get(PUBLIC_URL).json() == [EXPERIENCE_1, EXPERIENCE_2]

def test_order(client, auth_header, two_items):
    r = client.put(
        f"{ADMIN_URL}/order",
        json={"ids": ["E-002", "E-001"]},
        headers=auth_header
    )

    assert r.status_code == 200
    assert client.get(PUBLIC_URL).json() == [EXPERIENCE_2, EXPERIENCE_1]

def test_get_unknown(client, auth_header, two_items):
    r = client.get(f"{ADMIN_URL}/NOPE", headers=auth_header)
    assert r.status_code == 404

def test_order_incomplete(client, auth_header, two_items):
    r = client.put(f"{ADMIN_URL}/order",
        json={"ids": ["E-002"]},
        headers=auth_header
    )

    assert r.status_code == 400

def test_update(client, auth_header, two_items):
    changed = {**EXPERIENCE_1, "id": "E-009", "recommendationUrl": "https://example.com"}

    r = client.put(f"{ADMIN_URL}/E-001", 
        json=changed,
        headers=auth_header
    )

    assert r.status_code == 200
    assert client.get(PUBLIC_URL).json() == [changed, EXPERIENCE_2]
    
def test_update_taken_id(client, auth_header, two_items):
    changed = {**EXPERIENCE_1, "id": "E-002"}

    r = client.put(f"{ADMIN_URL}/E-001", 
        json=changed,
        headers=auth_header
    )

    assert r.status_code == 409

def test_delete(client, auth_header, two_items):
    r = client.delete(f"{ADMIN_URL}/E-001", headers=auth_header)
    assert r.status_code == 204
    assert client.get(PUBLIC_URL).json() == [EXPERIENCE_2]
    
    r2 = client.delete(f"{ADMIN_URL}/E-001", headers=auth_header)
    assert r2.status_code == 404

