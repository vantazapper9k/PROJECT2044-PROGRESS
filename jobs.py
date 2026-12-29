def validate_job(job):
    if not isinstance(job, dict):
        raise ValueError("Job must be a dictionary")

    job_id=job.get("id")
    gpu=job.get("gpu")

    if not isinstance(job_id, str) or not job_id.strip():
        raise ValueError("Invalid job ID")

    if type(gpu) is not int or gpu<=0:
        raise ValueError("Invalid GPU request")

    return True

def register_job(jobs, job):
    validate_job(job)

    job_id=job["id"]

    if job_id in jobs:
        raise ValueError("Duplicate job ID")

    updated=jobs.copy()

    updated[job_id]={
        "gpu":job["gpu"],
        "status": "pending"
    }
    return updated   

jobs = {}

job = {
    "id": "job-001",
    "gpu": 4
}

updated = register_job(jobs, job)

print(jobs)
print(updated)