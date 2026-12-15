# Write a Python program that calculates the area of a rectangle. Your program 
# should define a function called `calculate_area` that accepts the length and
# width of the rectangle as parameters. The function should return the calculated
# area. In the main program, prompt the user to enter the length and width of the 
# rectangle, call the `calculate_area` function, and print the result.

# Import necessary libraries

# Function to calculate the area of a rectangle
def calculate_area(length, width):
    return length * width


# Main program
def main():
    length = float(input())
    width = float(input())

    area = calculate_area(length, width)
    print(area)

if __name__ == "__main__":
    main()