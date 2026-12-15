def find_common_elements(list1, list2):
    set2 = set(list2)
    common = [x for x in list1 if x in set2]
    return common

print(find_common_elements(
    [10, 20, 30, 40],
    [20, 30, 50, 60]
))
