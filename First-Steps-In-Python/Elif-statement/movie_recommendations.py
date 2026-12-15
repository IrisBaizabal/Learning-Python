# Keanu wants to create a Python program that recommends one of his movies to the user, based on their age:

#     Age <= 14 | "Toy Story 4"

#     Age 15 - 18 | "The Matrix"

#     Age 19 - 25 | "John Wick"

#     Age 26 - 35 | "Constantine"

#     Age > 35 | "Speed"

age = int(input())

if age <= 14:
    print("Toy Story 4")
elif 15 <= age <= 18:
    print("The Matrix")
elif 19 <= age <= 25:
    print("John Wick")
elif 26 <= age <= 35:
    print("Constantine")
else:
    print("Speed")