import random
option = ["rock","paper","scissors"]
computer = random.choice(option)

name=input("please enter your name: ")
user = input(f"please choose {option}: ")

print(f"{name} chose {user} and computer chose {computer}")
if user==computer: print("DRAW")
if (user=="paper" and computer=="rock" ) or (user=="rock" and computer=="scissors" ) or (user=="scissors" and computer=="paper" ): print(f"{name} won")
if (computer=="paper" and user=="rock" ) or (computer=="rock" and user=="scissors" ) or (computer=="scissors" and user=="paper" ): print(f"{computer} won")