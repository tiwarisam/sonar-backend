from fastapi import APIRouter
from pydantic import BaseModel
import json
import os

router = APIRouter()

class Inquiry(BaseModel):
    product: str
    name: str
    company: str | None = ""
    phone: str
    email: str
    message: str | None = ""

FILE_PATH = "app/data/inquiries.json"

@router.post("/inquiry")
def submit_inquiry(inquiry: Inquiry):
    data = inquiry.model_dump()

    print("Received inquiry:", data)

    ...

    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            inquiries = json.load(f)
    else:
        inquiries = []

    inquiries.append(data)

    with open(FILE_PATH, "w") as f:
        json.dump(inquiries, f, indent=4)

    return {
        "success": True,
        "message": "Inquiry submitted successfully!"
    }

@router.get("/inquiries")
def get_inquiries():

    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            return json.load(f)

    return []