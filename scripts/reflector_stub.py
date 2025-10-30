from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn
import os
import json
from typing import List, Optional

app = FastAPI()

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
LIGHT_FILE = os.path.join(DATA_DIR, 'lights.json')
os.makedirs(DATA_DIR, exist_ok=True)

class LightEvent(BaseModel):
    act: str = Field(..., title="The act of kindness or light", max_length=2048)
    tags: Optional[List[str]] = Field(default_factory=list, title="Tags relating to the act")
    ts: Optional[str] = Field(None, title="Timestamp (ISO format, optional)")


def load_lights():
    if not os.path.exists(LIGHT_FILE):
        return []
    with open(LIGHT_FILE) as f:
        return json.load(f)

def save_lights(data):
    with open(LIGHT_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.get("/")
def root():
    """Health endpoint showing available endpoints."""
    return {
        "status": "ok",
        "project": "Reflector Stub",
        "message": "Acts of kindness API running.",
        "endpoints": [
            "/v0/lights (POST)",
            "/v0/constellation (GET)"
        ]
    }

@app.post('/v0/lights')
def add_light(light: LightEvent):
    """Log a new act of Light (kindness) event."""
    from datetime import datetime
    entry = light.dict()
    if not entry.get('ts'):
        entry['ts'] = datetime.now().isoformat()
    entry['id'] = entry['ts']
    data = load_lights()
    data.append(entry)
    save_lights(data)
    return {'status': 'accepted', 'count': len(data), 'light': entry}

@app.get('/v0/constellation')
def get_lights():
    """Get all logged Light events."""
    return load_lights()

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
