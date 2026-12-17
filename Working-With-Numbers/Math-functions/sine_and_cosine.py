# Write a program that reads a value representing an angle (in radians), and prints the difference 
# between its sine and cosine.

import math

angle = float(input())
difference = math.sin(angle) - math.cos(angle) 
print(difference)