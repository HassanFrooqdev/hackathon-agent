from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from backend.db import connect_to_mongo, close_mongo_connection, db
from backend.telemetry import TelemetryMiddleware, logger
from backend.settings import settings

# --- Routers ---
from backend.routers import auth, users, students, chat, tools, activity_logs

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    app.state.mongodb_client = db.client
    yield
    await close_mongo_connection()

app = FastAPI(
    title="AI Campus Admin Agent API",
    description="API for managing campus administration tasks with AI assistance.",
    version="0.1.0",
    lifespan=lifespan,
)

# --- Middleware ---
app.add_middleware(TelemetryMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Global Exception Handler ---
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc} (URL: {request.url.path})", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "message": "An unexpected error occurred. Please try again later.",
            "detail": str(exc),
        },
    )

# --- Health Check Endpoint ---
@app.get("/health", summary="Health Check", response_model=dict)
async def health_check():
    mongo_status = "disconnected"
    try:
        if app.state.mongodb_client and await app.state.mongodb_client.admin.command("ping"):
            mongo_status = "connected"
    except Exception:
        pass

    # TODO: Add OpenAI health check
    openai_status = "unknown"

    return {
        "status": "ok",
        "mongodb_status": mongo_status,
        "openai_status": openai_status,
        "version": app.version,
    }

# --- Include Routers ---
# app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# app.include_router(users.router, prefix="/users", tags=["Users"])
# app.include_router(students.router, prefix="/students", tags=["Students"])
# app.include_router(chat.router, prefix="/chat", tags=["Chat"])
# app.include_router(tools.router, prefix="/tools", tags=["Tools"])
# app.include_router(activity_logs.router, prefix="/activity-logs", tags=["Activity Logs"])

# Placeholder for root endpoint
@app.get("/", include_in_schema=False)
async def root():
    return {"message": "Welcome to the AI Campus Admin Agent API. Visit /docs for API documentation."}




app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(students.router, prefix="/students", tags=["Students"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])
app.include_router(tools.router, prefix="/tools", tags=["Tools"])
app.include_router(activity_logs.router, prefix="/activity-logs", tags=["Activity Logs"])


