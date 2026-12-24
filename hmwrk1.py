from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

messages = []


class ContactCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    message: str = Field(min_length=10, max_length=500)
    phone: str | None = None


@app.post("/contact", status_code=201)
def create_contact(contact: ContactCreate):
    messages.append(contact)
    return {"message": f"მადლობა, {contact.name}! პასუხს მოგწერთ: {contact.email}"}


@app.get("/contact/count")
def count_contacts():
    return {"count": len(messages)}
