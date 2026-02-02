from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# ✅ CORS (REQUIRED)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    name: str
    description: str
    price: float

class ItemOut(Item):
    id: int

items: List[ItemOut] = []

@app.post("/items", response_model=ItemOut)
def create_item(item: Item):
    new_item = ItemOut(id=len(items) + 1, **item.model_dump())
    items.append(new_item)
    return new_item

@app.get("/items", response_model=List[ItemOut])
def get_items():
    return items

@app.put("/items/{item_id}", response_model=ItemOut)
def update_item(item_id: int, item: Item):
    for i in items:
        if i.id == item_id:
            i.name = item.name
            i.description = item.description
            i.price = item.price
            return i
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    global items
    items = [i for i in items if i.id != item_id]
    return {"message": "Deleted"}
