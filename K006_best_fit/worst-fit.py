def worst_fit(free, need):
    candidates=[]
    remaining=free.copy()
    if type(need) is not int or need<=0:
        raise ValueError("change amount of need to correct typing")
    for index, capacity in enumerate(remaining):
        if capacity>=need:
            candidates.append({
                "index_number": index,
                "capacity_amount": capacity
            })
    best_candidate=None
    for candidate in candidates:
        if best_candidate is None or candidate["capacity_amount"]>best_candidate["capacity_amount"]:
            best_candidate=candidate

    if best_candidate is None:
        return None, remaining

    index=best_candidate["index_number"]
    remaining[index]-=need

    return index, remaining



worst_fit([8, 3, 5], 3)
# (0, [5, 3, 5])

worst_fit([2, 4, 9], 3)
# (2, [2, 4, 6])

worst_fit([1, 2], 5)
# (None, [1, 2])