has_job = True
credit_score = 720
minimum_score = 650
age = 25

eligible = has_job and (credit_score >= minimum_score) and (age >= 21)
print(f"Loan eligible: {eligible}")