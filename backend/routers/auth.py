import schemas

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from config import settings
from security import verify_password, create_access_token, get_current_user, TOKEN_LIFETIME_SECONDS

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]) -> schemas.Token:
    is_password_verified = verify_password(form.password, settings.admin_password_hash)
    if form.username == settings.admin_username and is_password_verified:
        return schemas.Token(
            access_token=create_access_token(form.username),
            token_type="bearer",
            expires_in=TOKEN_LIFETIME_SECONDS
        )
    raise HTTPException(status_code=401, detail="Login or password are incorrect!")

@router.get("/me")
def get_me(username: Annotated[str, Depends(get_current_user)]) -> schemas.User:
    return schemas.User(username=username)