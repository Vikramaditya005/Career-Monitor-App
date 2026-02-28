import json
import os
from datetime import datetime

DATA_FILE = "career_history.json"


def load_history():
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_history(history):
    with open(DATA_FILE, "w") as f:
        json.dump(history, f, indent=4)


def update_user_history(username, new_score):
    history = load_history()

    user_data = history.get(username, [])

    now = datetime.utcnow().isoformat()

    trend = 0
    if user_data:
        previous_score = user_data[-1]["score"]
        trend = new_score - previous_score

    user_data.append({
        "timestamp": now,
        "score": new_score
    })

    history[username] = user_data
    save_history(history)

    return trend
