#Dictionary Membership Test
menu = {'Pizza': 200, 'Burger': 150, 'Pasta': 180}
item=input("Enter Your Food:  ")
if item in menu:
    print(f"Price:{menu[item]}")
else:
    print("Not available")