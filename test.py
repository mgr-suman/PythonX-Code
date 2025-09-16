def nestLoop1():
     i = 0
     while i < 6:
          j = 0
          while j < 6:
               print(i * j)
               j = j + 1
          i = i + 1
          #Outside each while, we initialize simple counter variables i and j. With each iteration of the outer while loop, we cycle through 6 iterations of the nested while loop. We're able to exit these loops by updating the counter variables i and j after each iteration.
nestLoop1()
## Output: 0 0 0 0 0 0 0 1 2 3 4 5 0 2 4 6 8 10 0 3 6 9 12 15 0 4 8 12 16 20 0 5 10 15 20 25

# Nested for Loops with random:
import random
def nestLoop2():
     lucky_number = random.randint(1, 9)
     not_found = True

     while not_found:
          for i in range(1, 10):
               if i == lucky_number:
                    not_found = False
                    break
               else:
                    print(i)
     print(f"Yay I got my lucky number {lucky_number}! 🍀")
#      The outer while loop runs as long as the not_found boolean variable is True.
# For the inner for loop, we're iterating from 1 to 9. We stop early when the i variable is equal to the lucky_number.
# To break out of the for loop, we use the break keyword. To break out of the outer while loop, we reassign False to the notFound variable.
nestLoop2()