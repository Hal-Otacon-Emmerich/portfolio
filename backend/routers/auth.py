import schemas

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordRequestForm

from config import settings
from rate_limit import login_limiter
from security import verify_password, create_access_token, get_current_user, TOKEN_LIFETIME_SECONDS

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], request: Request) -> schemas.Token:
    client_ip = request.client.host
    
    if login_limiter.is_blocked(client_ip):
        raise HTTPException(status_code=429, detail="Too many requests!", headers={"Retry-After": str(login_limiter.window_seconds)})

    is_password_verified = verify_password(form.password, settings.admin_password_hash)

    if form.username == settings.admin_username and is_password_verified:
        login_limiter.reset(client_ip)
        
        return schemas.Token(
            access_token=create_access_token(form.username),
            token_type="bearer",
            expires_in=TOKEN_LIFETIME_SECONDS
        )
    
    login_limiter.add_failure(client_ip)
    raise HTTPException(status_code=401, detail="Login or password are incorrect!")

@router.get("/me")
def get_me(username: Annotated[str, Depends(get_current_user)]) -> schemas.User:
    return schemas.User(username=username)