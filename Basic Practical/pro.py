Total_income=float(input("Enter you Total_income:"))


spend_food=float(input("Enter your Spend_food:"))
spend_Transport=float(input("Enter your Spend_Transportb:"))
spend_game=float(input("Enter your Spend_game:"))
spend_houserent=float(input("Enter your Spend_houserent:"))


Total_spend=spend_food+spend_Transport+spend_game+spend_houserent 


print(f"Total Spend is: {Total_spend}")


Balance=float(Total_income)-float(Total_spend)
print(f"Your Balance is:{Balance}")


cost=Total_income/2


if (Total_income == Total_income) and (Total_income >= cost):
   print("Good Habit!")
else:
   print("Bad Habit")
   


