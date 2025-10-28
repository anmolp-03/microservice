from fastapi import FastAPI, HTTPException

app = FastAPI()

# in-memory DB
inventory = {
    "book": 10,
    "pen": 100,
    "mouse": 5
}

@app.get("/inventory/{item}")
def check_inventory(item: str):
    qty = inventory.get(item)
    if qty is None:
        raise HTTPException(404, "Item not found")
    return {"item": item, "stock": qty}

@app.post("/reserve/{item}")
def reserve(item: str, qty: int = 1):
    stock = inventory.get(item)
    if stock is None:
        raise HTTPException(404, "Item not found")
    if stock < qty:
        raise HTTPException(400, "Not enough stock")
    inventory[item] -= qty
    return {"item": item, "reserved": qty, "remaining": inventory[item]}
