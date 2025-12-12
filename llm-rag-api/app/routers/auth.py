from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.auth.jwt_handler import create_access_token


router = APIRouter()


# Minimal user store (in-memory) - replace with MongoDB in production
USERS = {"alice@example.com": {"password": "password123", "id": "user_1"}}


class LoginSchema(BaseModel):
email: str
password: str


@router.post("/login")
async def login(payload: LoginSchema):
user = USERS.get(payload.email)
if not user or user.get("password") != payload.password:
raise HTTPException(status_code=401, detail="Invalid credentials")


token = create_access_token({"sub": payload.email, "user_id": user["id"]})
return {"access_token": token, "token_type": "bearer"}