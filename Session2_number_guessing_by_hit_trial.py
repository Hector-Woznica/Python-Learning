# in this game get a number from user
# make a number for computer randomly  random.choice(number)
# if number matches print your number matched
# else print could not match
import random
numbers = [1,2,3,4,5,6]
computer = random.choice(numbers)
user = input(f"Please choose a number from {numbers}: ")
user = int(user) # when you get a number via input then it will be a string not integer
if user==computer:
    print("You have mached with the computer!")
else:
    print("not matched")
print(computer,user)