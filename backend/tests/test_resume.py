import pytest
from payloads import PROFILE_1

PDF = b"%PDF-1.4 test"

URL = "/api/admin/resume"

@pytest.fixture
def uploads(monkeypatch):
    calls = []

    def fake_upload(key, data):
        calls.append((key, data))
        return f"https://s3.test/{key}"

    monkeypatch.setattr("routers.profile.upload_pdf", fake_upload)
    return calls

@pytest.fixture
def profile (client, auth_header):
    r = client.put("/api/admin/profile", json=PROFILE_1, headers=auth_header)
    assert r.status_code == 200

def test_uploads(client, auth_header, uploads, profile):
    r = client.post(f"{URL}/ru",
        files={"file": ("cv.pdf", PDF, "application/pdf")},
        headers=auth_header
    )
    assert r.status_code == 200
    assert uploads == [("Igor_Smetanin_ru.pdf", PDF)]

    resume = client.get("/api/profile").json()["resumeUrl"]
    assert resume["ru"] == "https://s3.test/Igor_Smetanin_ru.pdf"
    assert resume["en"] == PROFILE_1["resumeUrl"]["en"]


def test_not_pdf(client, auth_header, uploads, profile):
    r = client.post(f"{URL}/ru",
        files={"file": ("cv.pdf", b"hello", "application/pdf")},
        headers=auth_header
    )

    assert r.status_code == 415
    assert uploads == []

def test_too_large(client, auth_header, uploads, profile):
    r = client.post(f"{URL}/ru",
        files={"file": ("cv.pdf", PDF + b"0" * 4 * 1024 * 1024, "application/pdf")},
        headers=auth_header
    )

    assert r.status_code == 413
    assert uploads == []

def test_unknown_lang(client, auth_header, uploads, profile):
    r = client.post(f"{URL}/de",
        files={"file": ("cv.pdf", PDF , "application/pdf")},
        headers=auth_header
    )

    assert r.status_code == 422

def test_not_profile(client, auth_header, uploads):
    r = client.post(f"{URL}/ru",
        files={"file": ("cv.pdf", b"hello", "application/pdf")},
        headers=auth_header
    )

    assert r.status_code == 404
    assert uploads == []

def test_requires_token(client, uploads):
    r = client.post(f"{URL}/en",
        files={"file": ("cv.pdf", PDF , "application/pdf")},
    )

    assert r.status_code == 401
    assert uploads == []