from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Annotated

from auth_routes import auth_router
from order_routes import order_router


app = FastAPI()
app.include_router(auth_router)
app.include_router(order_router)

@app.get('/')
def home():
    return {"data" : {"name" : "paras"},}

@app.get('/about')
def about():
    return {"about" : "this is the about page"}