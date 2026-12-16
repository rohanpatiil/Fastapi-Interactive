# Path Parameters
# Learn to create dynamic URLs that capture values from the URL path

from fastapi import FastAPI

app = FastAPI()

# TODO: Create a GET endpoint at "/items/{item_id}" 
# The function should:
# - Accept item_id as a parameter (no type hint initially)
# - Return {"item_id": item_id}
# Hint: @app.get("/items/{item_id}")

# TODO: Create a GET endpoint at "/items/{item_id}/typed"
# The function should:
# - Accept item_id as an integer (use type hint: item_id: int)
# - Return {"item_id": item_id}
# This demonstrates automatic type conversion!

# TODO: Create a GET endpoint at "/users/me"
# The function should:
# - Take no parameters
# - Return {"user_id": "the current user"}
# This must come BEFORE the variable path!

# TODO: Create a GET endpoint at "/users/{user_id}"
# The function should:
# - Accept user_id as a string parameter
# - Return {"user_id": user_id}
