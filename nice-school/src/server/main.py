from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from ping import router as ping_router
from auth import router as auth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://nice-school-app.vercel.app"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(ping_router)
app.include_router(auth_router)