def find_candidates(free, need):
    result=[]
    for index, capacity in enumerate(free):
        if capacity>=need:
            result.append(index)
    return result

def count_jobs(ids):
    counts={}
    for job_id in ids:
        if job_id in counts:
            counts["job_id"]+=1
        else job_id not in counts:
            counts["job_id"]=1
    return counts
