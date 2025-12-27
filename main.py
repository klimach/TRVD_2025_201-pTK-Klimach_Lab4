from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database.database import engine, Base
import os
import web_ssr.pages_router
from api.api_router import api_router

app = FastAPI(title="Social network 'Friendline'")

Base.metadata.create_all(bind=engine)

os.makedirs("static/uploads", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(web_ssr.pages_router.router)
app.include_router(api_router)

