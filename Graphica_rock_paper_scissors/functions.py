# 
import random


# make a function
def tell_computer_choice(options):
    # thi sfunction will randomly choose one thing from items
    computer = random.choice(options)
    return computer.strip().lower()


# make a function when you call it
# it will ask you to choos from option 
# when you will enter option it will return you that option

def ask_user(option):
    user = input(f"Who do you want to call from {option}:")
    return user.strip().lower()



def tell_winner(computer,user,options):
    if user==computer: 
        return "Nobody"
    elif (user==options[1] and computer==options[0] ) or (user==options[0] and computer==options[2] ) or (user==options[2] and computer==options[1] ): 
        return "user"
    elif (computer==options[1] and user==options[0] ) or (computer==options[0] and user==options[2] ) or (computer==options[2] and user==options[1] ): 
        return  "computer"
    else:
        print("invalid choice")
