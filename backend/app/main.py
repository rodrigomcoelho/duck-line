from fastapi import FastAPI
from .models.items import Item

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, str | int | None]:
    return Item(id: item_id, q: q).dump()
