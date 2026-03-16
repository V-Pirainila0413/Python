coordinates = (10, 20, 30)
print(coordinates)
try:
  coordinates[0]=100
  
except TypeError as e :
     print(f"error occured) -{e}")
     print ("Element in Tuple cont be changed")
    