#Remove Duplicates from List
data=[1,2,3,2,4,1,5,6,3,7]
print(data)
unique_data=[]
for number in data:
    if number not in unique_data:
        unique_data.append(number)
print("removm duplicates:", unique_data)