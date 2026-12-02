from fastapi import FastAPI

app = FastAPI(title="Mi Primera API", version="0.1.0")

# Root endpoint for the API 
@app.get("/")
def read_root():
    return {"Hello": "World"}

# Endpoint for search functionality
@app.get("/search")
def search(q: str):
    return {"message": f"Search endpoint for query: {q}"}

@app.get("/search/{item_id}")
def read_item(item_id: int):
    return {"message": f"Item endpoint for item_id: {item_id}"}