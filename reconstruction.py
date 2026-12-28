def allocate(free, need):
    if type(need) is not int or need<=0:
        raise ValueError("only positive can type")

    remaining=free.copy()
    for index, value in enumerate(remaining):
        if value>=need:
            value-=need
            remaining[index]-=need
            return index, remaining
    return None, remaining

print(allocate([3, 7, 9], 5))
print(allocate([2, 3, 4], 6))
print(allocate([5, 8, 2], 5))