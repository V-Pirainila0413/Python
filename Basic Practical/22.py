age = 12
ticket_price = 0

if age < 5:
    ticket_price = 0
    print("Free entry for children under 5")
elif age < 18:
    ticket_price = 10
    print("Child ticket")
elif age < 65:
    ticket_price = 20
    print("Adult ticket")
else:
    ticket_price = 15
    print("Senior discount")

print(f"Ticket price: £{ticket_price}")