#Grocery Store Check (SyntaxError)

#List of available grocery items
grocery = ["milk", "bread", "eggs", "butter"]

#Ask user to enter an item
item = input("Enter item: ").lower()

#Check if item is in stock
if item in grocery:
    print("Item available")
else:
    print("Item not available")

#Movie Ticket Booking 

#List of available movies to watch
movies = ["avatar", "inception", "titanic", "jocker"]

#Ask user to choose a movie
movie = input("Enter movie name : ").lower()

#Check if movie is available
if movie in movies:
    print("Booking Confirmed")
else:
    print("Sorry, Movie not available")