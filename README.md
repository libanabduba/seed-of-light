# Seed of Light
This repository holds the first Seed of Light — a small, open bundle of code and stories designed to help anyone start logging and visualizing acts of love, kindness, and creativity.

## Local Setup: Using a Virtual Environment
It's strongly recommended to use a virtual environment so you don't affect your system Python or other projects.

```bash
# Set up from the project root
git clone <your-repo-url>  # Or download the ZIP & unzip
cd seeds-of-light

# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate      # For Linux/macOS
# venv\Scripts\activate      # For Windows (use this line instead)

# 2. Install dependencies in the venv
pip install --upgrade pip
pip install -r requirements.txt

# 3. Run things as described below!
```
To exit the venv when finished:
```bash
deactivate
```

## How to Use
1. Fork or download this repository.
2. Run `scripts/lovenode.py` to log your first Light.
3. Use `reflector_stub.py` to test receiving LightEvents.
4. Share a screenshot or link to your Light.

## Deployment: Run on Render
Want your Reflector API running online?

1. **Push this repo to GitHub.**
2. **Create a free account at [Render](https://render.com/)**.
3. Click "New +" → "Web Service".
4. Select your forked repo.
5. Fill out:
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn scripts.reflector_stub:app --host 0.0.0.0 --port 10000`  *(Change port if you wish)*
   - **Instance Type:** Free
6. Click "Create Web Service". Wait for your build and deployment to finish.
7. Visit your Render-provided URL, e.g. `https://your-app-name.onrender.com/v0/constellation` to list all Lights!
8. POST to `/v0/lights` using curl or Postman to log new events.

## Next Steps
- Connect Reflector to a database.
- Deploy on a small server.
- Visualize Lights on a map.
- Share your node link with others.

The goal: **one act of love recorded = one point of light in the world.**
