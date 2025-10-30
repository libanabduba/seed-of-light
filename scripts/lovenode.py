import json, datetime, os
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SCRIPT_DIR, '..', 'data')
LIGHT_FILE = os.path.join(DATA_DIR, 'lights.json')
os.makedirs(DATA_DIR, exist_ok=True)

def log_light(act, tags=None):
    now = datetime.datetime.now(datetime.timezone.utc)
    entry = {
        'id': now.isoformat(),
        'act': act,
        'tags': tags or [],
        'ts': now.isoformat()
    }
    if not os.path.exists(LIGHT_FILE):
        with open(LIGHT_FILE, 'w') as f: json.dump([entry], f, indent=2)
    else:
        data = json.load(open(LIGHT_FILE))
        data.append(entry)
        json.dump(data, open(LIGHT_FILE, 'w'), indent=2)
    print(f"🌞 Logged light: {act}")

if __name__ == '__main__':
    act = input('Describe your act of light: ')
    log_light(act)
