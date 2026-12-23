from datetime import datetime, timezone 

from fastapi import FastAPI, HTTPException, Query  
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import database



app= FastAPI(title="Air Monitor")
database.create_table()


class ReadingIn(BaseModel):                    
    co2_ppm: int = Field(ge=0, le=40000)
    temperature_c: float = Field(ge=-40, le=85)
    humidity_pct: float = Field(ge=0, le=100)

@app.get("/readings")
def list_readings(limit: int = Query(default=60, ge=1, le=1000)):
    return database.get_recent_readings(limit)

@app.post("/readings", status_code=201)        
def create_reading(reading: ReadingIn):
    saved = reading.model_dump()
    saved["recorded_at"]=datetime.now(timezone.utc).isoformat() 
    database.save_reading(saved)
    return saved

@app.get("/readings/latest")
def latest_reading():
    reading = database.get_latest_reading()
    if reading is None:
        raise HTTPException(status_code=404, detail="No readings yet")
    return reading

@app.get("/")
def dashboard():
    return FileResponse("index.html")