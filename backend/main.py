from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from .api.routes import upload, analyze

app = FastAPI(title="CarbonFlux V2 API", version="2.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(analyze.router, prefix="/api", tags=["Analysis"])

# Static Files
import os
os.makedirs("backend/data/uploads", exist_ok=True)
os.makedirs("backend/data/outputs", exist_ok=True)

# Mount uploads and outputs
app.mount("/files/outputs", StaticFiles(directory="backend/data/outputs"), name="outputs")
app.mount("/files", StaticFiles(directory="backend/data/uploads"), name="uploads")

@app.get("/health")
def health_check():
    return {"status": "healthy", "version": "2.0"}
