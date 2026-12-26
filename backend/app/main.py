
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.supabase import supabase

# ==========================================
# UNIEXCHANGE - FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="UniExchange API",
    description="Backend API for the JAC College Network",
    version="1.0.0"
)

# ==========================================
# CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# HOME ENDPOINT
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to UniExchange API!",
        "status": "running"
    }

# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "project": "UniExchange"
    }

# ==========================================
# SUPABASE CONNECTION TEST
# ==========================================

@app.get("/api/test-supabase")
def test_supabase():
    try:
        response = (
            supabase
            .table("profiles")
            .select("id")
            .limit(1)
            .execute()
        )

        return {
            "status": "connected",
            "message": "FastAPI successfully connected to Supabase!",
            "data": response.data
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
