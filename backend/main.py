from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import os
from backend.engine import ControlEngine

app = FastAPI(title="ControlX Engine")

# Mount frontend static files
frontend_path = Path(__file__).parent.parent / "frontend" / "dist"
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=str(frontend_path), html=True), name="frontend")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TFRequest(BaseModel):
    num: List[float]
    den: List[float]

class MechRequest(BaseModel):
    M: float
    k: float
    b: float

class ElecRequest(BaseModel):
    R: float
    L: float
    C: float

@app.get("/")
async def health_check():
    return {"status": "online", "engine": "ControlEngine v1.0"}

@app.post("/api/analyze/tf")
async def analyze_tf(req: TFRequest):
    try:
        return ControlEngine.analyze_tf(req.num, req.den)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/analyze/mechanical")
async def analyze_mechanical(req: MechRequest):
    try:
        return ControlEngine.analyze_mechanical(req.M, req.k, req.b)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/analyze/electrical")
async def analyze_electrical(req: ElecRequest):
    try:
        return ControlEngine.analyze_electrical(req.R, req.L, req.C)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
