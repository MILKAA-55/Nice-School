from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://nice-school-app.vercel.app"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/ping")          
def ping():
    return {"message": "Hello World"}   