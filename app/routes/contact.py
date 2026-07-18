from fastapi import APIRouter
from pydantic import BaseModel
import json
import os

router = APIRouter()

class Contact(BaseModel):
    name: str
    company: str | None = ""
    phone: str
    email: str
    message: str

FILE_PATH = "app/data/contacts.json"


@router.post("/contact")
async def submit_contact(contact: Contact):

    data = contact.model_dump()

    if os.path.exists(FILE_PATH):

        with open(FILE_PATH, "r") as f:
            contacts = json.load(f)

    else:
        contacts = []

    contacts.append(data)

    with open(FILE_PATH, "w") as f:
        json.dump(contacts, f, indent=4)

    return {
        "success": True,
        "message": "Message sent successfully."
    }


@router.get("/contacts")
async def get_contacts():

    if os.path.exists(FILE_PATH):

        with open(FILE_PATH, "r") as f:
            return json.load(f)

    return []