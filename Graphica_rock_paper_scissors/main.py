import functions 

opt = ["stone","paper","knife"]

cmp = functions.tell_computer_choice(opt)
usr = functions.ask_user(opt)

result = functions.tell_winner(cmp, usr,opt)
print(f"{result} wins")