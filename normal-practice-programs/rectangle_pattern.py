rows = int(input("Enter the no. of rows:"))
cols = int(input("Enter the no. of columns"))
pattern = input("Enter a symbol to use")

for i in range(rows):
    for j in range(cols):
        print(pattern, end="")
    print(end="\n")
