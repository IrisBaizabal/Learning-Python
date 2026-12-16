# Read lines with floats from the input until you get a single period . that signals you to stop.

# Find the minimum of these numbers and print it out.
lista = []
while True:
    agregar = input()
    if agregar == ".":
        break
    else:
        lista.append(float(agregar))

print(min(lista))