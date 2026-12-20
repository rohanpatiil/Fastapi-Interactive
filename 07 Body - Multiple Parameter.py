# Body - Multiple Parameters - Complete Tutorial
# Following the official FastAPI tutorial - all 5 concepts

from typing import Union
from fastapi import FastAPI, Path, Body
from pydantic import BaseModel

app = FastAPI()

# Pydantic models for request bodies
class Item(BaseModel):
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None

class User(BaseModel):
    username: str
    full_name: Union[str, None] = None

# TODO 1: Mix Path, Query and body parameters
# Create endpoint PUT /items/{item_id}/basic
# Parameters: item_id (Path with validation), q (optional query), item (optional body)
# Use Path(title="The ID of the item to get", ge=0, le=1000) for item_id
# Return results dict with item_id, and conditionally add q and item if provided
def build_basic_response(item_id:int , q: str | None = None, item:Item | None = None):
    results:dict = {"item_id":item_id}
    if q:
        results["q"]=q
    if item is not None:
        results["item"] = item
    return results

@app.put("/items/{item_id}/basic")
def update_response(item_id: int = Path(title="The ID of the item to get", ge=0,le=1000), q:str | None = None, item: Item | None = Body(default=None),):
    return build_basic_response(item_id=item_id, q=q, item=item)
# TODO 2: Multiple body parameters (main concept)
# Create endpoint PUT /items/{item_id}
# Parameters: item_id (int), item (Item), user (User)
# Return: {"item_id": item_id, "item": item, "user": user}

def build_item_user_response(item_id: int, item:Item,user:User):
    return {"item_id":item_id, "item":item, "user":user}

@app.put("/items/{item_id}")
def update_item(item_id: int , item:Item,user:User):
    return build_item_user_response(item_id=item_id,item=item,user=user)

# TODO 3: Singular values in body
# Create endpoint PUT /items/{item_id}/importance
# Parameters: item_id, item (Item), user (User), importance (int = Body())
# Return: dict with all parameters
def build_importance_response(item_id: int, item:Item,user :User,importance:int,):
    return{"item_id":item_id,"item":item,"user":user, "importance":importance,}


@app.put("/items/{item_id}/importance")
def update_item_importance(
    item_id: int,
    item: Item,
    user: User,
    importance: int = Body(),
):
    return build_importance_response(
        item_id=item_id, item=item, user=user, importance=importance
    )

# TODO 4: Multiple body params and query
# Create endpoint PUT /items/{item_id}/full
# Parameters: item_id, item, user, importance (Body(gt=0)), q (optional query)
# Use * to force keyword-only arguments
# Return: dict with all params, conditionally add q
def build_full_response(
    item_id: int,
    item: Item,
    user: User,
    importance: int,
    q: str | None = None,
):
    results = {
        "item_id": item_id,
        "item": item,
        "user": user,
        "importance": importance,
    }
    if q:
        results["q"] = q
    return results



@app.put("/items/{item_id}/full")
def update_item_full(
    *,
    item_id: int = Path(title="The ID of the item to get", ge=0, le=1000),
    item: Item,
    user: User,
    importance: int = Body(gt=0),
    q: str | None = None,
):
    return build_full_response(
        item_id=item_id,
        item=item,
        user=user,
        importance=importance,
        q=q,
    )

#ODO 5: Embed single body parameter
# Create endpoint PUT /items/{item_id}/embed
# Parameters: item_id, item (Item = Body(embed=True))
# Return: {"item_id": item_id, "item": item}

def build_embed_response(item_id: int, item: Item):
    return {"item_id": item_id, "item": item}

@app.put("/items/{item_id}/embed")
def update_item_embed(
    item_id: int,
    item: Item = Body(embed=True),
):
    return build_embed_response(item_id=item_id, item=item)