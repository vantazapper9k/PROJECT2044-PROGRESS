from collections import deque

waiting=deque()
running={}
seen=set()
available=6

def submit(job_id, gpu):
    if type(gpu)is not int or gpu<=0 or gpu>6:
        raise ValueError("Invalid GPU request")
    if job_id in seen:
        raise ValueError("Duplicate job ID")
    seen.add(job_id)
    waiting.append({
        "id": job_id,
        "gpu":gpu
    })

def dispatch():
    global available

    if not waiting:
        return None

    job=waiting[0]

    if job["gpu"]>available:
        return None

    job=waiting.popleft()

    available-=job["gpu"]
    running[job["id"]]=job["gpu"]

    return job["id"]


def complete(job_id):
    global available

    if job_id not in running:
        raise ValueError("Job is not running")
    gpu=running.pop(job_id)
    available+= gpu*2

def check_invariant():
    allocated=sum(running.values())
    assert available + allocated ==6
    assert 0<= available <=6


if __name__ == "__main__":
    submit("job-001", 4)
    submit("job-002", 3)

    print(dispatch())
    print(dispatch())
    print(available)

    complete("job-001")

    print(dispatch())
    print(available)

    