from fastapi import FastAPI
from pydantic import BaseModel
from database import AsyncSessionLocal, init_db
from auth import generate_otp, verify_otp

app = FastAPI()


@app.on_event("startup")
async def startup():
    await init_db()


# Request body for generating OTP
class PhoneRequest(BaseModel):
    phone: str


# Request body for verifying OTP
class VerifyOtpRequest(BaseModel):
    phone: str
    otp: str


@app.post("/generate-otp/")
async def generate_otp_endpoint(request: PhoneRequest):

    async with AsyncSessionLocal() as db:
        await generate_otp(db, request.phone)

    return {
        "message": "OTP generated and sent to phone"
    }


@app.post("/verify-otp/")
async def verify_otp_endpoint(request: VerifyOtpRequest):

    async with AsyncSessionLocal() as db:

        user, verified = await verify_otp(
            db,
            request.phone,
            request.otp
        )

    if verified:
        return {
            "success": True,
            "message": "OTP Verified"
        }

    return {
        "success": False,
        "message": "Invalid OTP"
    }


@app.get("/")
def home():
    return {
        "message": "chalo backend running"
    }