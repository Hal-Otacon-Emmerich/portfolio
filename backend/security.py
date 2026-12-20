from pwdlib import PasswordHash

from datetime import datetime, timedelta, timezone
import jwt
from config import settings

ALGORITHM = "HS256"
TOKEN_LIFETIME_SECONDS = 3600

password_hasher = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(password: str, password_hash: str) -> bool:
    return password_hasher.verify(password, password_hash)

def create_access_token(username: str) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(seconds=TOKEN_LIFETIME_SECONDS)
    return jwt.encode({"sub": username, "exp": expires_at}, settings.jwt_secret, algorithm=ALGORITHM)