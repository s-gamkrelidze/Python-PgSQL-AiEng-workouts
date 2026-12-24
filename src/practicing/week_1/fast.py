from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
import logging


app=FastAPI()

data = [
    {
        "id" : 1,
        "name" : "Shalva",
        "surname" : "Gamkrelidze",

    },

    {
        "id" : 2,
        "name" : "Giorgi",
        "surname" : "Grigoladze",
    }
]


@app.get('/', response_class=HTMLResponse)
def home():
    return {"name", "admin"}


@app.get("/users/{user_id}", response_class=HTMLResponse)
def get_user(user_id: int):
    user = next((u for u in data if u["id"] == user_id), None)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {"name": user["name"]}

logging.info
