list1 = [1, 2, 3]
list2 = [4, 5, 6]
extend_list = list1.copy()
extend_list.append(list2)
print("Extended List:", extend_list)
list1.extend(list2)
print("extend:", list1)


