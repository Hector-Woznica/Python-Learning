name=input ("Please enter your name: ")

user=input(f"{name}! Please enter rock paper or scissors: ")
import random # do nto worry about it 
computer = random.choice(['rock','paper','scissors'])

print(f"{name} chose {user} and computer chose {computer}")
if user==computer: print("DRAW")