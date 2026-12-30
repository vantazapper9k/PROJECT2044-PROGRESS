def classify_request(free, need):
    if type(need) is not int or need<=0:
        raise ValueError("change your need amount with correct type or positive number")
    if free==[]:
        return f"insufficient"
    total_capacity=sum(free)
    for index, capacity in enumerate(free):
        if capacity>=need:
            return f"available"
    
    if total_capacity>=need:
        return "fragmented"

    return "insufficient"

assert classify_request([8, 3, 5], 8) == "available"
assert classify_request([5, 3, 5], 8) == "fragmented"
assert classify_request([1, 2, 3], 8) == "insufficient"
assert classify_request([], 2) == "insufficient"
assert classify_request([2, 8, 5], 8) == "available"
assert classify_request([3, 3], 6) == "fragmented"

print("All checks passed")        