attempts = 0
max_attempts = 5

while True:  # Infinite loop
    attempts += 1
    print(f"Attempt {attempts}")
    
    if attempts >= max_attempts:
        print("Maximum attempts reached!")
        break  # Exit the infinite loop