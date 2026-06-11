from fastapi.security import OAuth2PasswordBearer

from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from app.auth.auth_handler import verify_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    payload = verify_token(token)

    if payload is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    return payload["sub"]