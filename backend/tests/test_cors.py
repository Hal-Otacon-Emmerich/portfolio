def test_allowed_origin(client):
    r = client.get("/api/health",
        headers={"Origin": "https://site.test"}
    )
    assert r.status_code == 200
    assert r.headers["access-control-allow-origin"] == "https://site.test"

def test_foreign_origin(client):
    r = client.get("/api/health",
        headers={"Origin": "https://evil.test"}
    )

    assert "access-control-allow-origin" not in r.headers