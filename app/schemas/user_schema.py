from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):

    name: str

    email: EmailStr

    password: str

    business_name: str


class UserLogin(BaseModel):

    email: EmailStr

    password: str