# Request Body - Following the Official FastAPI Tutorial
# Learn how to handle POST requests with data in the request body

from fastapi import FastAPI
# TODO: Import BaseModel from pydantic
from pydantic import BaseModel


app = FastAPI()

# Step 1: Create a Pydantic model (from official tutorial)
# TODO: Create a class called 'Item' that inherits from BaseModel
# TODO: Add these fields:
#   - name: str
#   - description: str | None = None
#   - price: float
#   - tax: float | None = None
class ItemList(BaseModel):
    name:str
    description:str | None = None
    price:float
    tax: float | None = None


# Step 2: Use the model in a POST endpoint
# TODO: Create a POST endpoint at "/items/"
# TODO: Add parameter: item: Item
# TODO: Return the item (FastAPI will serialize it automatically)
@app.post("/items/")
def create_item(item:ItemList):
    return item
# Step 3: Use the model with additional data
# TODO: Create a POST endpoint at "/items/{item_id}"
# TODO: Add path parameter: item_id: int
# TODO: Add body parameter: item: Item
# TODO: Return: {"item_id": item_id, **item.model_dump()}
@app.post("/items/{item_id}")
def create_item_with_id(item_id:int,item:ItemList):
    return {"item_id":item_id, **item.model_dump()}



#--------------------------------------------------------------------------------



# Advanced Pydantic Features

from pydantic import BaseModel, Field

class Item(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float = Field(..., gt=0)  # Greater than 0
    tax: float | None = Field(None, ge=0)  # Greater than or equal to 0
    
    
# Nested Models
class Image(BaseModel):
    url: str
    name: str

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: list[str] = []
    images: list[Image] | None = None
    
    
# Model Configuration

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Foo",
                "description": "A very nice Item",
                "price": 35.4,
                "tax": 3.2,
            }
        }
        
    
#  Wrong Optional Syntax
# Wrong - old syntax
from typing import Optional

class Item(BaseModel):
    description: Optional[str] = None

# Correct - modern syntax
class Item(BaseModel):
    description: str | None = None


# Not Using the Model Parameter

# Wrong - expecting raw dict
@app.post("/items/")
def create_item(data: dict):  # Should use Pydantic model
    return data

# Correct - using Pydantic model
@app.post("/items/")
def create_item(item: Item):
    return item
