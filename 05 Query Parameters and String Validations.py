# Query Parameters and String Validations - Following Official FastAPI Tutorial
# Learn how to add validation and constraints to query parameters

from fastapi import FastAPI, Query
# TODO: Import Query from fastapi

app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# Step 1: Add validation to query parameters
# TODO: Create a GET endpoint at "/items/"
# TODO: Add parameter: q: str | None = Query(default=None, max_length=50)
# TODO: Return a plain list (not a dict): the items whose "item_name"
#       contains q when q is given, or all of fake_items_db when q is None
# Hint: Use Query() instead of just setting default values
def filter_items(q: str | None = None):
    if q is None:
        return fake_items_db
    return [item for item in fake_items_db if q.lower() in item["item_name"].lower()]



@app.get("/items/")
def read_items(q: str | None = Query(default=None, max_length=50)):
    return filter_items(q=q)

# Step 2: Add more validation constraints
# TODO: Create a GET endpoint at "/items/search/"
# TODO: Add parameter: q: str = Query(min_length=3, max_length=50, description="Search query")
# TODO: Add parameter: skip: int = Query(0, ge=0, description="Number of items to skip")
# TODO: Add parameter: limit: int = Query(10, ge=1, le=100, description="Maximum number of items")
# TODO: Return a plain list: the items whose "item_name" contains q,
#       then skip the first `skip` of those and keep at most `limit`
# Hint: ge=1 means "greater than or equal to 1"
def search_items_helper(q: str ,skip: int =0, limit:int =10):
    matched = [item for item in fake_items_db if q.lower() in item["item_name"].lower()]
    return matched[skip:skip+limit]

@app.get("/items/search/")
def search_items(q:str = Query(min_length = 3, max_length = 50, description= "Search quesry(3-50 charasters)",),skip: int = Query(0, ge=0,description="Number of items to skip",),limit: int = Query(10, ge=1, le=100,description= "Maximum number of items to return (1-100)",),):
    return search_items_helper(q=q, skip=skip, limit=limit)