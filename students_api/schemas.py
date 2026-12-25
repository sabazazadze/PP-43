from pydantic import BaseModel, ConfigDict, Field, field_validator


class StudentCreate(BaseModel):
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    email: str = Field(min_length=5, max_length=100)
    age: int = Field(ge=16, le=100)
    gpa: float = Field(ge=0.0, le=4.0)

    @field_validator("first_name", "last_name", mode="before")
    @classmethod
    def normalize_name(cls, value):
        if isinstance(value, str):
            return value.strip().capitalize()
        return value

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        _, at, domain = value.partition("@")
        if not at or "." not in domain:
            raise ValueError("email უნდა შეიცავდეს @-ს და @-ის შემდეგ წერტილს")
        return value.lower()


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    email: str
    age: int
    gpa: float
