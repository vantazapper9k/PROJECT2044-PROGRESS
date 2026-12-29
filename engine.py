
from scheduler import allocate
from jobs import register_job


def submit_job(jobs, free, job):
    updated_jobs = register_job(jobs, job)

    index, remaining = allocate(free, job["gpu"])

    job_id = job["id"]

    if index is not None:
        updated_jobs[job_id]["status"] = "running"
        updated_jobs[job_id]["server"] = index

    return updated_jobs, remaining


if __name__ == "__main__":
    jobs = {}
    free = [4, 2]

    job = {"id": "job-001", "gpu": 2}

    jobs, free = submit_job(jobs, free, job)

    print(jobs)
    print(free)

    job={"id": "job-002", "gpu":3}

    jobs, free=submit_job(jobs, free, job)

    print(jobs)
    print(free)
