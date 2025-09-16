number = int(input("Enter a number: "))
sum = 0
for i in range(1, number + 1):
     square = i * i
     sum += square
     print("Square of", i, "is", square)
print("The sum of squares from 1 to", number, "is:", sum)