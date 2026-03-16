# Class ElectricityAccount
class ElectricityAccount:
    def __init__(self, account_no, units_consumed):
        self.account_no = account_no
        self.units_consumed = units_consumed
        self.total_bill = 0

   # calculate_slab_charges
    def calculate_slab_charges(self):
        slabs = [
            (0, 30, 3), #Rs.3 per unit
            (31, 60, 5), #Rs.5 per unit
            (61, 90, 8),  #Rs.8 per unit
            (91, 120, 10), #Rs.10 per unit
            (121, 180, 30),  #Rs.30 per unit
            (181, float('inf'), 35)  # Rs.35 per unit(180>=unit_use)
        ]

        remaining_units = self.units_consumed
        slab_units = 0
        total = 0

        for lower, upper, rate in slabs:
            if remaining_units > 0:
                if self.units_consumed > lower:
                    slab_range = min(remaining_units, upper - lower)
                    slab_units = slab_range
                    total += slab_units * rate
                    remaining_units -= slab_units
                else:
                    break

        self.total_bill += total

    # fixed charge
    def add_fixed_charge(self):
        if self.units_consumed <= 60:
            fixed_charge = 400
        elif self.units_consumed <= 120:
            fixed_charge = 1000
        else:
            fixed_charge = 1500

        self.total_bill += fixed_charge

    

    #display
    def display_bill(self):
        print("Account Number:", self.account_no)
        print("Units Consumed:", self.units_consumed)
        print("Total Bill Amount: Rs.",(self.total_bill),".00")


#Main Program
account_no = input("Enter Account Number(8): ")
units = int(input("Enter Units Use:"))

customer = ElectricityAccount(account_no, units)

customer.calculate_slab_charges()
customer.add_fixed_charge()
customer.display_bill()