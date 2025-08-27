from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import Base, engine
from .routers import auth, me

app = FastAPI(title="FastAPI Login API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS, allow_methods=["*"], allow_headers=["*"], allow_credentials=True
)

Base.metadata.create_all(bind=engine)

@app.get("/", tags=["index"])
def index(): return {"status": "ok", "docs": "/docs"}

app.include_router(auth.router)
app.include_router(me.router)
