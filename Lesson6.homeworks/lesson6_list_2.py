lst = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
unique_list = []
for e in lst:
    if e not in unique_list:
        unique_list.append(e)
print(unique_list)