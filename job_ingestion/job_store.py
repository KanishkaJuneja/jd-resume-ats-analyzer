import json
import os
from datetime import datetime

STORE_PATH = "data/job_store.json"

def load_jobs():
    if not os.path.exists(STORE_PATH):
        return []
    with open(STORE_PATH, 'r') as file:
        return json.load(file)
    
def save_jobs(new_jobs):
    os.makedirs(os.path.dirname(STORE_PATH), exist_ok=True)
    existing_jobs = load_jobs()
    existing_keys = {
        f"{j['title']}|{j['company']}" for j in existing_jobs
    }

    for job in new_jobs:
        key = f"{job['title']}|{job['company']}"
        if key not in existing_keys:
            job['fetched_at'] = datetime.utcnow().isoformat()
            existing_jobs.append(job)

    with open(STORE_PATH, 'w') as file:
        json.dump(existing_jobs, file, indent=2)