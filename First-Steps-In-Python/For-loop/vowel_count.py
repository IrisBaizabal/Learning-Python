# You have a predefined string vowels that contains all letters designating vowel sounds.
# Write a program that counts the number of vowels in the variable string and prints this number.

string = "red yellow fox bite orange goose beeeeeeeeeeep"
vowels = 'aeiou'
contador = 0

for i in vowels:
    for j in string:
        if i == j:
            contador += 1

print(contador)