# Input 10 numbers into a list
numbers = []
print("Enter 10 numbers:")
for i in range(10):
    n = float(input(f"Enter number {i + 1}: "))
    numbers.append(n)

# Find largest and smallest numbers
largest = max(numbers)
smallest = min(numbers)

# Display the results
print("\nList of numbers:", numbers)
print("Largest number:", largest)
print("Smallest number:", smallest)