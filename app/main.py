from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg
from psycopg.rows import dict_row
import time
from sqlalchemy.orm import Session
from . import models, schemas, utils
from .database import engine, get_db
from .routers import post, user



models.Base.metadata.create_all(bind=engine)

app = FastAPI()

while True:
    try:
        conn = psycopg.connect(host='localhost', dbname='fastapi', user='postgres', password='', row_factory=dict_row)
        cursor = conn.cursor()
        print("database connection was sucessful!")
        break
    except Exception as error:
        print("connection to database was failed")
        print(f"Error was f{error}")
        time.sleep(2)

my_posts = [
    {"title": "title 1", "content":" content of title 1", "id": 1},
    {"title": "title 1", "content":" content of title 1", "id": 2}
]

def find_post(id):
    for p in my_posts:
        if p['id'] == id:
            return p
        
def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i

app.include_router(post.router)
app.include_router(user.router)
        
@app.get("/")
async def root():
    return {"message": "Hello World"}
