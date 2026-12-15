# The first name is already stored in the variable first_name, and the second 
# is stored in the variable second_name. Your task is to call this function twice
#  in the code section. The first time it should print 
# Hello, first_name and second_name, and the second time Hello, second_name and 
# first_name.

name_1 = input()
name_2 = input()

def greeting(first_name, second_name):
    print("Hello,", first_name, "and", second_name)

greeting(name_1, name_2)
greeting(name_2, name_1)