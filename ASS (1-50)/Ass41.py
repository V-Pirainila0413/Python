#Dictionary Iteration
scores = {'Math': 85, 'Science': 90, 'English': 78, 'History': 88}
for score in scores:
    print(f"Keys:{score}")
    
for value in scores.values():
    print(f"Values:{value}")
    
for score,value in scores.items():
    print(f"Keys:Values = {score} : {value}")
