#1

# Initial ATM balance
balance = 50000

# Ask user for withdrawal amount
withdrawal = int(input("Enter withdrawal amount: ₹"))

# Check if sufficient balance is available
if withdrawal <= balance:
    balance -= withdrawal
    print(f"Withdrawal successful! Updated balance: ₹{balance}")
else:
    print("Insufficient funds")

#2

# List of student names
students = ["Alice", "Bob", "Charlie", "David", "Eva"]
present = 0
absent= 0
for student in students:
    x = input(f"A for absent P for present : {student}: ")
    if x =="P":
        present = present + 1
    if x=="A":
        absent += 1
print(f"A = {absent},P = {present}")

#3

Items = ["Chips", "Soda", "Juice", "Chocolate", "Water"]
for i in range(10):
    choice = input("please choose item: ")
    if choice in Items:
        print(f"{choice} is purchased")
        Items.remove(choice)
    else:
        print("item is not more there")