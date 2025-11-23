#Write a program to create patterns with stars using loops in Python.
rows=int(input("How many rows of pattern do you want"))

for i in range(1,rows+1):
    print()
    for j in range(i):
        print("*",end=" ") 

#creating a inverted pattern
rows_1=int(input("How many rows do you want"))

for i in range(rows_1,0,-1):
    print()
    for j in range(i):
        print("*",end=" ")
