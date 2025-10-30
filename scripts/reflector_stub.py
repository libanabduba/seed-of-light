from fastapi import FastAPI
import uvicorn
app = FastAPI()

lights = []
@app.post('/v0/lights')
def add_light(light: dict):
    lights.append(light)
    return {'status': 'accepted', 'count': len(lights)}

@app.get('/v0/constellation')
def get_lights():
    return lights

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
