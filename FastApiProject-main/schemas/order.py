from pydantic import BaseModel, ConfigDict, Field


class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int = Field(default=1, ge=1)


class OrderUpdate(BaseModel):
    # მხოლოდ quantity იცვლება, სხვა ველის გამოგზავნა 422-ს აბრუნებს
    model_config = ConfigDict(extra="forbid")

    quantity: int = Field(ge=1)


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    product_id: int
    quantity: int
