from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles
import os


from app.api.routes import router

# Load env variables
load_dotenv()

# ✅ Create app FIRST
app = FastAPI(title="Cognitive Parser")

# ✅ Add CORS AFTER app is defined
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routes
app.include_router(router)

# Path to your built frontend
frontend_path = os.path.join(os.getcwd(), "../frontend/dist")

# ✅ Serve frontend
app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
