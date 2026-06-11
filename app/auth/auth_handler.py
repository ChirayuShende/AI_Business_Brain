# from datetime import datetime, timedelta
# from jose import jwt

# from passlib.context import CryptContext

# from jose import JWTError
# from fastapi import Depends, HTTPException
# from fastapi.security import OAuth2PasswordBearer

# import os
# from dotenv import load_dotenv

# load_dotenv()

# SECRET_KEY = os.getenv("SECRET_KEY")

# ALGORITHM = os.getenv("ALGORITHM")

# ACCESS_TOKEN_EXPIRE_MINUTES = int(
#     os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
# )

# # Password hashing
# pwd_context = CryptContext(
#     schemes=["pbkdf2_sha256"],
#     deprecated="auto"
# )


# oauth2_scheme = OAuth2PasswordBearer(
#     tokenUrl="auth/login"
# )

# # -----------------------------------
# # Hash password
# # -----------------------------------

# def hash_password(password: str):

#     return pwd_context.hash(password)


# # -----------------------------------
# # Verify password
# # -----------------------------------

# def verify_password(
#     plain_password,
#     hashed_password
# ):

#     return pwd_context.verify(
#         plain_password,
#         hashed_password
#     )


# # -----------------------------------
# # Create JWT token
# # -----------------------------------

# def create_access_token(data: dict):

#     to_encode = data.copy()

#     expire = datetime.utcnow() + timedelta(
#         minutes=ACCESS_TOKEN_EXPIRE_MINUTES
#     )

#     to_encode.update({"exp": expire})

#     encoded_jwt = jwt.encode(
#         to_encode,
#         SECRET_KEY,
#         algorithm=ALGORITHM
#     )

#     return encoded_jwt

# # -----------------------------------
# # Verify JWT Token
# # -----------------------------------

# def verify_token(token: str):

#     try:

#         payload = jwt.decode(
#             token,
#             SECRET_KEY,
#             algorithms=[ALGORITHM]
#         )

#         email = payload.get("sub")

#         if email is None:
#             return None

#         return email

#     except JWTError:
#         return None


# # -----------------------------------
# # Get current logged-in user
# # -----------------------------------

# def get_current_user(
#     token: str = Depends(oauth2_scheme)
# ):

#     email = verify_token(token)

#     if email is None:

#         raise HTTPException(
#             status_code=401,
#             detail="Invalid or expired token"
#         )

#     return email

from datetime import datetime
from datetime import timedelta

from jose import jwt
from jose import JWTError

from passlib.context import CryptContext


SECRET_KEY = "AI_BUSINESS_BRAIN_SECRET"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# -----------------------------------
# Password Hash
# -----------------------------------

def hash_password(password: str):

    password = password[:72]

    return pwd_context.hash(password)


# -----------------------------------
# Verify Password
# -----------------------------------

def verify_password(
    plain_password,
    hashed_password
):

    plain_password = plain_password[:72]

    return pwd_context.verify(
        plain_password,
        hashed_password
    )


# -----------------------------------
# Create JWT Token
# -----------------------------------

def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update(
        {
            "exp": expire
        }
    )

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


# -----------------------------------
# Verify JWT Token
# -----------------------------------

def verify_token(token: str):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:

        return None