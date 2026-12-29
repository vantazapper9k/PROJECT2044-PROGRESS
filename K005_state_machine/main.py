import json
TRANSITIONS={
    "pending":{"running"},
    "running":{"completed", "failed"},
    "completed": set(),
    "failed": set()
}

def can_transition(current,target):
    if current not in TRANSITIONS:
        return False
    return target in TRANSITIONS[current]
#Validate before mutate — 상태를 변경하기 전에 검증하라.
def transition(job, target):
    current=job["status"]
    if not can_transition(current, target):
        raise ValueError("Invalid state transition")
    job["status"] =target
    event={
        "job_id":job["id"],
        "from":current,
        "to":target
    }
    events.append(event)

    return job

def save_events(events, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

def load_events(path):
    try:
        with open(path, "r", encoding="utf-8")as file:
            events=json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError("Corrupted event file") from error

    if not isinstance(events, list):
        raise ValueError("Invalid event data")
    return events
    


if __name__ == "__main__":
    events = []

    job = {
        "id": "job-001",
        "status": "pending"
    }

    transition(job, "running")
    transition(job, "completed")

    save_events(events, "events.json")

    events.clear()

    print("Memory:", events)

    restored = load_events("events.json")

    print("Restored:", restored)
