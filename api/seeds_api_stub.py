"""
Seed of Light API — Manages Seed ideas with full REST endpoints and best-practice structure.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
import json
import os

app = FastAPI()

@app.get("/")
def root() -> Dict[str, object]:
    """Health/welcome endpoint."""
    return {
        "status": "ok",
        "project": "Seeds of Light API",
        "message": "See /docs or /v0/seeds, /v0/lights, /v0/constellation endpoints for details.",
        "endpoints": [
            "/v0/seeds",
            "/v0/lights",
            "/v0/constellation"
        ]
    }

DATA_FILE = 'data/seeds.json'
os.makedirs('data', exist_ok=True)

class Update(BaseModel):
    ts: str = Field(..., description="Timestamp ISO string")
    note: str

class Seed(BaseModel):
    title: str
    description: str
    status: str = 'germinating'
    votes: int = 0
    updates: List[Update] = Field(default_factory=list)
    tags: List[str] = Field(default_factory=list)
    seed_id: Optional[str] = None

def load_data() -> List[Dict]:
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)

def save_data(data: List[Dict]) -> None:
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.get('/v0/seeds', response_model=List[Seed])
def get_seeds() -> List[Seed]:
    """List all Seeds."""
    return load_data()

@app.post('/v0/seeds', response_model=Dict)
def add_seed(seed: Seed) -> Dict:
    """Create a new Seed."""
    data = load_data()
    seed_dict = seed.dict()
    seed_dict['seed_id'] = f'SOL-{len(data)+1:04d}'
    data.append(seed_dict)
    save_data(data)
    return {'status': 'ok', 'seed': seed_dict}

class UpdatePayload(BaseModel):
    ts: str
    note: str

@app.post('/v0/update/{seed_id}', response_model=Dict)
def add_update(seed_id: str, update: UpdatePayload) -> Dict:
    """Add an update record to a specific Seed."""
    data = load_data()
    for seed in data:
        if seed['seed_id'] == seed_id:
            seed['updates'].append(update.dict())
            save_data(data)
            return {'status': 'updated', 'seed': seed}
    raise HTTPException(status_code=404, detail='Seed not found')

@app.post('/v0/vote/{seed_id}', response_model=Dict)
def vote_seed(seed_id: str) -> Dict:
    """Increment the vote count for a Seed."""
    data = load_data()
    for seed in data:
        if seed['seed_id'] == seed_id:
            seed['votes'] += 1
            save_data(data)
            return {'status': 'voted', 'votes': seed['votes']}
    raise HTTPException(status_code=404, detail='Seed not found')
