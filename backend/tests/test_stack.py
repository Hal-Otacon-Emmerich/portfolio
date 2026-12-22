GROUP = {"id": "A1", "category": "Frontend", "lines": ["React", "JavaScript"]}


def test_public_stack_empty(client):
    r = client.get("/api/stack")
    assert r.status_code == 200
    assert r.json() == []

def test_admin_requires_token(client):
    r = client.get("/api/admin/stack")
    assert r.status_code == 401

def test_create_group(client, auth_header):
    r = client.post("/api/admin/stack", json=GROUP, headers=auth_header)
    assert r.status_code == 201
    stack = client.get('/api/stack/A1')
    assert stack.json() == GROUP

def test_create_duplicates(client, auth_header):
    r = client.post("/api/admin/stack", json=GROUP, headers=auth_header)
    assert r.status_code == 201
    new_r = client.post("/api/admin/stack", json=GROUP, headers=auth_header)
    assert new_r.status_code == 409

def test_unknown_group(client):
    r = client.get("/api/stack/NOPE")
    assert r.status_code == 404