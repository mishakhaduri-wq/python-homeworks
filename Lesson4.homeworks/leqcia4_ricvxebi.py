try: #რიცხვის გარდა სხვა სიმბოლო რომ არ ჩაიწეროს(ValueError)
  number1 = float(input("Enter number 1: "))
  number2 = float(input("Enter number 2: "))
  number3 = float(input("Enter number 3: "))
    
  if number1 == number2 or number1 == number3 or number2 == number3:
    print("Enter different numbers")
  elif number1 > number2 and number1 > number3:
    print(f"Highest number is {number1}")
  elif number2 > number1 and number2 > number3:
    print(f"Highest number is {number2}")
  else:
    print(f"Highest number is {number3}")

except ValueError:
  print("invalid value")
