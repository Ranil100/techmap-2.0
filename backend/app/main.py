
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.companies import router as companies_router

app = FastAPI(
    title="Chennai TechMap API",
    description="API for Chennai-based startups and MNCs",
    version="1.0.0"
)

# Allow requests from the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://techmap-2-0-1.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(companies_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Chennai TechMap API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

