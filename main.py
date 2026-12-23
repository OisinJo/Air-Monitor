from datetime import datetime, timezone 

from fastapi import FastAPI, HTTPException  
from pydantic import BaseModel, Field



app= FastAPI(title="Air Monitor")

readings=[]

class ReadingIn(BaseModel):                    
    co2_ppm: int = Field(ge=0, le=40000)
    temperature_c: float = Field(ge=-40, le=85)
    humidity_pct: float = Field(ge=0, le=100)

@app.get("/readings")
def list_readings():
    return readings

@app.post("/readings", status_code=201)        
def create_reading(reading: ReadingIn):
    saved = reading.model_dump()
    saved["recorded_at"]=datetime.now(timezone.utc)
    readings.append(saved)
    return saved

@app.get("/readings/latest")
def latest_reading():
    if len(readings)==0:
        raise HTTPException(status_code=404, detail="No readings yet")
    return readings[-1]