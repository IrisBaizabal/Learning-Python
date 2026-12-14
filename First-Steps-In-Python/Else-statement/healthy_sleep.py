# Ann learned from a health TV program that it's ideal to sleep a minimum of A hours daily but 
# not to exceed B hours. Ann currently sleeps for H hours each day and wants to know, whether her 
# sleep schedule is healthy. Your program should receive 3 numbers in the following order: 
# A, B, H, where A is always less than or equal to B. If Ann follows the program's recommendations, 
# print "Normal". If she sleeps less than A hours, output "Deficiency", and if she sleeps more than B hours, output "Excess".
# Ensure the output exactly matches the specified cases ("Deficiency," "Excess," "Normal"). 
# Pay attention to strict conditional operators: << and ≤≤, >> and ≥≥. Think carefully about all the conditions which you need to use.

A = int(input()) #ideal
B = int(input()) #not to exceed
H = int(input()) #what she sleeps

if H >= A and H<=B:
    print("Normal")
elif H < A:
    print("Deficiency")
elif H > B:
    print("Excess")
    