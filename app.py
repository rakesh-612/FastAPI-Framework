from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="FastAPI Simple Crash Course")

# BASIC GET 

@app.get("/")
def root():
    return { "message": "Hello, FastAPI" }


# GET BY ID

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return { "user_id": user_id, "type": str(type(user_id)) }


# GET BY SEARCH

@app.get("/search")
def search(queyParam: str, page: int = 1, limit: int = 10):
    return { "queyParam": queyParam, "page": page, "limit": limit }


# USING pydantic

class UserCreate(BaseModel):
    name: str
    email: str
    age: int | None = None

@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate):
    return { "created": True, "user": payload.model_dump() }


# USING pydantic with Validations

class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate):
    return payload.model_dump()


# USING HTTPException

FAKE_DB = { 1: "Rock", 2: "John cena", 3: "Rey" }

@app.get("/users/db/{user_id}")
def user_from_db(user_id: int):
    if user_id not in FAKE_DB:
        raise HTTPException(status_code=404, detail="No record found")
    return { "id": user_id, "name": FAKE_DB[user_id] }