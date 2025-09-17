# Write a program to take a single digit number from the keyboard and print in english
num = int(input("Enter a single digit number (0-9): "))

# Dictionary mapping digits to words
digits_in_words = {
    0: "Zero",
    1: "One",
    2: "Two",
    3: "Three",
    4: "Four",
    5: "Five",
    6: "Six",
    7: "Seven",
    8: "Eight",
    9: "Nine"
}
# Check if input is valid
if 0 <= num <= 9:
    print("In English:", digits_in_words[num])
else:
    print("Invalid input! Please enter a single digit (0-9).")
