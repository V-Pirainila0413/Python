colors=['red','blue','green','yello','blue','purple']
color=input("Enter a colour name:")

if color in colors:
    print("Color found at index:", colors.index(color))
else:
    print("Color not found")