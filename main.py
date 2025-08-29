from fastapi import FastAPI
from routes import router

app = FastAPI(title="Todo App with FastAPI")

app.include_router(router)