def find_common_elements(list1, list2):
    common = []

    for i in list1:
        for j in list2:
            if i == j:
                common.append(i)

    return common

print(find_common_elements(
    [10, 20, 30, 40],
    [20, 30, 50, 60]
))
