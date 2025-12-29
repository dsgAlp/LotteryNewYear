import random

# Collecting numbers from the user
user_selection = []
print("Please enter 10 lottery numbers between 1 and 100:")

for i in range(1, 11):
    while True: # Input validation (Ensures it's a feasible approach)
        try:
            number = int(input(f"Number {i}: "))
            if 1 <= number <= 100:
                user_selection.append(number)
                break
            else:
                print("Error: Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input: Please enter numbers only.")

print(f"\nYour selected numbers: {user_selection}")
print("-" * 30)
print("Welcome to the Digital Lottery...")
print("Press ENTER to draw, or type 'q' to quit.")

while True:
    user_input = input("\nWould you like to draw? (ENTER/q): ")
    
    if user_input.lower() == "q":
        break
        
    lucky_numbers = []
    # Generating 10 random lucky numbers
    for _ in range(10):
        lucky_numbers.append(random.randint(1, 100))
    
    print(f"Lucky Numbers: {lucky_numbers}")
    
    # Finding matching numbers (Intersection)
    matching_numbers = []
    for num in user_selection:
        if num in lucky_numbers:
            matching_numbers.append(num)
            
    # Displaying results
    if len(matching_numbers) > 0:
        print(f"CONGRATULATIONS! You matched {len(matching_numbers)} number(s).")
        print(f"Matching numbers: {matching_numbers}")
    else:
        print("Unfortunately, no matches this time. Try again!")

print("Game over. Have a great day!")