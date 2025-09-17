# How to read multiple values from the keyboard in a single line?

#Read multiple numbers in one line separated by space
numbers = input("Enter numbers separated by space: ").split()

# Convert each number from string to integer
numbers = [int(num) for num in numbers]

print("You entered:", numbers)
print("Sum:", sum(numbers))
