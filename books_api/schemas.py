from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

MAX_PRICE = 99_999_999.99


class BookCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1)
    price: float = Field(ge=0, le=MAX_PRICE)

    @field_validator("year")
    @classmethod
    def year_not_in_future(cls, value):
        if value is not None and value > date.today().year:
            raise ValueError("წელი მომავალში ვერ იქნება")
        return value


class BookUpdate(BookCreate):
    title: str | None = Field(None, min_length=1, max_length=200)
    author: str | None = Field(None, min_length=1, max_length=100)
    year: int | None = Field(None, ge=1)
    price: float | None = Field(None, ge=0, le=MAX_PRICE)
    @field_validator("title", "author", "year", "price", mode="before")
    @classmethod
    def no_null(cls, value):
        if value is None:
            raise ValueError("ველი null ვერ იქნება")
        return value


class BookRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str
    year: int
    price: float


class BookFilter(BaseModel):
    price_from: float | None = Field(None, ge=0, le=MAX_PRICE)
    price_to: float | None = Field(None, ge=0, le=MAX_PRICE)
    page: int = Field(1, ge=1, le=1_000_000)
    size: int = Field(10, ge=1, le=100)

    @model_validator(mode="after")
    def check_price_range(self):
        if (
            self.price_from is not None
            and self.price_to is not None
            and self.price_from > self.price_to
        ):
            raise ValueError("price_from არ უნდა აღემატებოდეს price_to-ს")
        return self
