# Body - Fields
# Learn to add validation and metadata to Pydantic model fields

from typing import Union
from fastapi import Body, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# TODO: Create the Item model with Field validation
# Use Field() to add validation and metadata to model attributes:
# - name: str (no Field needed for simple required fields)
# - description: Union[str, None] with Field(default=None, title="The description of the item", max_length=300)
# - price: float with Field(gt=0, description="The price must be greater than zero")
# - tax: Union[float, None] = None (no Field needed)

class Item(BaseModel):
    # TODO: Add the fields with proper Field() validation
    name: str
    description: Union[str, None] = Field(
        default = None, title="The description of the item", max_length=300
    )
    price: float = Field(gt=0, description="The price must be greater than zero")
    tax: Union[float, None] = None

# TODO: Create the update_item endpoint
# - PUT /items/{item_id}
# - Parameters: item_id (int), item (Item = Body(embed=True))
# - Return: {"item_id": item_id, "item": item}
def build_item_response(item_id: int, item:Item):
    return {"item_id":item_id,"item":item}

@app.put("/items/{item_id}")
def update_item(item_id:int, item:Item = Body(embed=True),):
    return build_item_response(item_id=item_id, item=item)


"""Validation Benefits
Field validation provides:
    Automatic validation: Invalid data returns HTTP 422 with detailed error messages
    Type conversion: Automatic conversion between compatible types
    Documentation: Metadata appears in OpenAPI schema and interactive docs
    IDE support: Better autocomplete and type checking

Technical Details
    Query, Path, Body create objects of subclasses of Param class
    Param is a subclass of Pydantic's FieldInfo class
    Field returns an instance of FieldInfo directly
    All use the same underlying validation system
"""