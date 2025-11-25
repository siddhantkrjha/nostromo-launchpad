from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import health, projects

app = FastAPI(title="Nostromo Launchpad API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(projects.router, prefix="/api")

@app.get("/")
def root():
    return {"service": "nostromo-backend", "status": "ok"}
