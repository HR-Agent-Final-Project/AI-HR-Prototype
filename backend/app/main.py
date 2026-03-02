from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings
from app.db.mongodb import connect_to_mongo, close_mongo_connection
from app.db.redis import connect_to_redis, close_redis_connection
from app.db.chromadb import connect_to_chroma
from app.db.session import engine
from app.models.employee import Base
from app.models.salary import SalaryRecord
from app.models.compensation import CompensationRecord
from app.models.attendance import AttendanceRecord
from app.models.leave import LeaveApplication
from app.models.performance import PerformanceEvaluation
from app.models.recruitment import JobPosting, Candidate
from app.models.audit import AuditLog

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME, version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()
    await connect_to_redis()
    await connect_to_chroma()
    
    print(" ChromaDB connected!")
    print(" MongoDB connected!")
    print(" Redis connected!")
    

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()
    await close_redis_connection()

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    return {"message": "Welcome to AI HR Manager API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
