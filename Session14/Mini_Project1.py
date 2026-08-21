print("===== SIMPLE BANK =====")

# initially
balance = 1000


choice = int(input(
    "Enter 1 for Check Balance\nEnter 2 for  deposit amount\nEnter 3 for withdrawal amount\nEnter: "
))


if choice == 1:
    print(f"The current balance is {balance}Rs")
elif choice==2:
    deposit_amount=int(input("What is the amount you want to deposit "))

    balance =balance+deposit_amount
    print(f"The current balance after depoisiting {deposit_amount} is {balance}Rs")
else:
    withdraw_amount=int(input("What is the amount you want to withdraw "))
    cd 
    if withdraw_amount>balance:
        print("Insufficient balance")
    else:
        balance =balance-withdraw_amount
        print(f"Amount after withdrawal is {balance}")
