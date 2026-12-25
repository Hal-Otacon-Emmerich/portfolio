import time

class LoginLimiter():
    def __init__(self, max_attempts: int, window_seconds: int):
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self.failures = {}

    def is_blocked(self, ip: str) -> bool:
        now = time.monotonic()
        ip_failures = self.failures.get(ip, [])
        recent = [t for t in ip_failures if now - t < self.window_seconds]
        self.failures[ip] = recent
        
        return len(recent) >= self.max_attempts

    def add_failure(self, ip: str) -> None:
        self.failures.setdefault(ip, []).append(time.monotonic())

    def reset(self, ip: str) -> None:
        self.failures.pop(ip, None)

login_limiter = LoginLimiter(max_attempts=5, window_seconds=300)