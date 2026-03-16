original = [1, 2, 3, 4, 5]
copy1= original
print("Original List:", copy1)
copy2= original.copy()
print("Shallow Copy:", copy2)
copy3= original[:]
print("Slice Copy:", copy3)
original[0]=100
print("Modified Original List:", original)
