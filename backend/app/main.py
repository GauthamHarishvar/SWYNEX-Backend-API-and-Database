from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pymongo.errors import PyMongoError

from app.database import check_database_connection
from app.routes import issues

app = FastAPI(
    title="CampusFix API",
    version="1.0.0",
    description="Backend REST API for CampusFix campus issue reporting and management.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(PyMongoError)
async def pymongo_exception_handler(_request: Request, _exc: PyMongoError):
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"detail": "Database connection error"},
    )


@app.get(
    "/api/v1/health",
    tags=["Health"],
    summary="Health check",
    description="Check API status and MongoDB database connectivity.",
)
def health_check():
    db_connected = check_database_connection()
    return {
        "status": "ok" if db_connected else "degraded",
        "database": "connected" if db_connected else "disconnected",
    }


app.include_router(issues.router, prefix="/api/v1")
