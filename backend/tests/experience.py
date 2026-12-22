import pytest
from payloads import EXPERIENCE_1, EXPERIENCE_2


PUBLIC_URL = "/api/experience"
ADMIN_URL = "/api/admin/experience"

@pytest.fixture
def two_items(client, auth_header):
    for item in (EXPERIENCE_1, EXPERIENCE_2):
        r = client.post(ADMIN_URL, json=item, headers=auth_header)
        assert r.status_code == 200

def test_create(client, two_items):
    assert client.get(PUBLIC_URL).json() == [EXPERIENCE_1, EXPERIENCE_2]
