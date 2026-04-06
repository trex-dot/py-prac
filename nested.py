def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            klist=flatten(item)
            result.extend(klist)

            
        else:
            result.append(item)
    return result



print(flatten([1, [2, 3], [4, [5, 6]], 7]))    