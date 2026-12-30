#simulation with copied version of execution
def first_fit(free, need):
    remaining=free.copy()

    for index, capacity in enumerate(remaining):
        if capacity>=need:
            remaining[index]-=need
            return index, remaining

        return None, remaining
    
def best_fit(free, need):
    if type(need) is not int or need<=0:
        raise ValueError("Invalid GPU request")

    remaining=free.copy()
    best_index= None

    for index, capacity in enumerate(remaining):
        if capacity >= need:
            if best_index is None or capacity < remaining[best_index]:
                best_index = index

    if best_index is not None:
        remaining[best_index]-=need

    return best_index, remaining

def is_fragmented(free, need):
    total_free=sum(free)
    largest_free=max(free, default=0)

    return total_free>=need and largest_free<need

def simulate(free,requests,policy):
    remaining=free.copy()
    accepted=0
    rejected=0

    for need in requests:
        index, remaining=policy(remaining, need)

        if index is None:
            rejected += 1
        else:
            accepted += 1

    return {
        "accepted": accepted,
        "rejected": rejected,
        "remaining": remaining
    }

if __name__ == "__main__":
    free = [8, 3, 5]
    requests = [3, 8]

    print(simulate(free, requests, first_fit))
    print(simulate(free, requests, best_fit))