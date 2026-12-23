payment = 50
user_total = 0
print("Payment is 50 Gel")


while user_total < payment:
    user_money = int(input("Enter your money (5, 10 or 20 banknotes only): "))

    if user_money == 5 or user_money == 10 or user_money == 20:
        user_total += user_money
        print(f"Your total money is {user_total}")
    else:
        print("incorrect banknotes: 5, 10 or 20 only: ")

if user_total == payment:
    print("payment complete")
else:
    print(f"payment complete, your change is {user_total - payment}")
