import pytest
from payloads import PROJECT_FULL, PROJECT_DRAFT

PUBLIC_URL = "/api/projects"
ADMIN_URL = "/api/admin/projects"

@pytest.fixture
def two_projects(client, auth_header):
    for item in (PROJECT_FULL, PROJECT_DRAFT):
        r = client.post(ADMIN_URL,
            json=item,
            headers=auth_header
        )

        assert r.status_code == 201

def test_public_list(client, two_projects):
    r = client.get(PUBLIC_URL)
    assert r.status_code == 200
    public_list = r.json()
    
    list_1 = public_list[0]
    list_2 = public_list[1]
    
    assert list_1["hasDetail"] == True
    assert "detail" not in list_1

    assert list_2["hasDetail"] == False
    assert "detail" not in list_2

def test_public_page(client, two_projects):
    r = client.get(f"{PUBLIC_URL}/portfolio")
    assert r.status_code == 200

    json = r.json()
    assert json["specCode"] == PROJECT_FULL["detail"]["specCode"]

def test_public_page_without_detail(client, two_projects):
    r = client.get(f"{PUBLIC_URL}/project-03")
    assert r.status_code == 404

def test_admin_get(client, auth_header, two_projects):
    r = client.get(f"{ADMIN_URL}/portfolio", headers=auth_header)
    assert r.json() == PROJECT_FULL
    r2 = client.get(f"{ADMIN_URL}/project-03", headers=auth_header)
    assert r2.json() == PROJECT_DRAFT

def test_order(client, auth_header, two_projects):
    r = client.put(f"{ADMIN_URL}/order",
        json={"ids": ["project-03", "portfolio"]},
        headers=auth_header
    )

    assert r.status_code == 200
    assert r.json() == [PROJECT_DRAFT, PROJECT_FULL]

    public = client.get(PUBLIC_URL).json()
    assert [p["slug"] for p in public] == ["project-03", "portfolio"]

def test_update(client, auth_header, two_projects):
    changed = {**PROJECT_FULL, "slug": "new_portfolio", "detail": None}
    r = client.put(f"{ADMIN_URL}/portfolio",
        json=changed,
        headers=auth_header
    )
    assert r.status_code == 200

    r2 = client.get(f"{ADMIN_URL}/new_portfolio", headers=auth_header)
    new_portfolio = r2.json()
    assert new_portfolio == changed

    r3 = client.get(f"{ADMIN_URL}/portfolio", headers=auth_header)
    assert r3.status_code == 404

def test_update_taken_slug(client, auth_header, two_projects):
    r = client.put(f"{ADMIN_URL}/portfolio", 
        json={**PROJECT_FULL, "slug": "project-03"},
        headers=auth_header
    )

    assert r.status_code == 409

def test_delete(client, auth_header, two_projects):
    r = client.delete(f"{ADMIN_URL}/portfolio", headers=auth_header)
    assert r.status_code == 204

    assert client.get(ADMIN_URL, headers=auth_header).json() == [PROJECT_DRAFT]

    r2 = client.delete(f"{ADMIN_URL}/portfolio", headers=auth_header)
    assert r2.status_code == 404