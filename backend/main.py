from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from backend.engine import ControlEngine

app = FastAPI(title="Control Systems Analysis API")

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

@app.post("/analyze/tf")
async def analyze_tf(req: TFRequest):
    try:
        return ControlEngine.analyze_tf(req.num, req.den)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/analyze/mechanical")
async def analyze_mechanical(req: MechRequest):
    try:
        return ControlEngine.analyze_mechanical(req.M, req.k, req.b)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/analyze/electrical")
async def analyze_electrical(req: ElecRequest):
    try:
        return ControlEngine.analyze_electrical(req.R, req.L, req.C)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
