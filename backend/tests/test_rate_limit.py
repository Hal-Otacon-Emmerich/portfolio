from conftest import TEST_PASSWORD, TEST_USERNAME

from rate_limit import LoginLimiter

def test_blocked_after_five(client):
    for x in range(5):
        r = client.post("/api/auth/login", 
            data = {
                "username": TEST_USERNAME,
                "password": "Wrong-password"
            }
        )
        assert r.status_code == 401
    r = client.post("/api/auth/login", 
        data = {
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    )
    assert r.status_code == 429
    assert "Retry-After" in r.headers

def test_success_resets(client):
    for x in range(4):
        r = client.post("/api/auth/login", 
            data = {
                "username": TEST_USERNAME,
                "password": "Wrong-password"
            }
        )
        assert r.status_code == 401

    r = client.post("/api/auth/login",
        data = {
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
    )
    assert r.status_code == 200
    
    for x in range(4):
        r = client.post("/api/auth/login", 
            data = {
                "username": TEST_USERNAME,
                "password": "Wrong-password"
            }
        )
        assert r.status_code == 401

def test_window_expires(db):
    login_limiter = LoginLimiter(max_attempts=1, window_seconds=0)
    login_limiter.add_failure(db, '1.1.1.1')
    assert login_limiter.is_blocked(db, '1.1.1.1') == False

def test_ips_are_separate(db):
    login_limiter = LoginLimiter(max_attempts=1, window_seconds=60)
    login_limiter.add_failure(db, '1.1.1.1')

    assert login_limiter.is_blocked(db, '1.1.1.1') == True
    assert login_limiter.is_blocked(db, '2.2.2.2') == False
        





    