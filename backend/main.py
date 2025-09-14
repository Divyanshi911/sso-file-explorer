from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import files  # import files router

app = FastAPI(title="SSO File Explorer API")

# ✅ Correct CORS setup for session cookies
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register router
app.include_router(files.router)

@app.get("/")
def root():
    return {"message": "SSO File Explorer Backend Running"}
