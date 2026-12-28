def first_repeat(ids):
    seen=set()

    for job_id in ids:
        if job_id in seen:
            return job_id
        
        seen.add(job_id)
    return None


def allocate(free, need):
    if type(need) is not int or need<=0:
        raise ValueError("need must be a positive integer")
    
    remaining=free.copy()

    for index,capacity in enumerate(remaining):
        if capacity >= need:
            remaining[index]-= need
            return index, remaining
    return None, remaining

