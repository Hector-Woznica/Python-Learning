# we make a list
# then we will make a guesss list
# we ask user to guess word
# if character is matching with any letter of word then fill the guess
import random

words = ["banana","container","notebook","interesting","weird","fast","apple","timezone"]
choose_a_word = random.choice(words)

guess = ["_"] * len(choose_a_word)
print(guess)
for chances in range(10):
    user_guess_character = input("please enter the letter: ")
    i=0
    for c in choose_a_word:
        if c==user_guess_character:
            print(f"c is mateched with user")
            guess[i] = c
        i +=1
    print(guess)