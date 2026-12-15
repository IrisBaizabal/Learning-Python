# Write a program that reads an integer from input and prints:

    # "negative" if the number is less than 0;

    # "positive" if the number is greater than 0;

    # "zero" if the number equals 0.

n = int(input())

if n < 0:
    print("negative")
elif n > 0: 
    print("positive")
else:
    print("zero")