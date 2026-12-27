from pydantic import BaseModel, Field

# Model for one bakery item
class Item(BaseModel):
    name: str
    quantity: int = Field(ge=1, le=20)

# Model for customer information
class Customer(BaseModel):
    name: str
    phone: str

# Model for the complete bakery order
class Order(BaseModel):
    customer: Customer
    items: list[Item]
    delivery_type: str
    address: str | None = None
    special_instructions: str | None = None
    not_on_menu: list[str] = Field(default_factory=list)

# Model for data received by FastAPI
class OrderRequest(BaseModel):
    text: str

# Model for data returned by FastAPI
class OrderResponse(BaseModel):
    order: Order