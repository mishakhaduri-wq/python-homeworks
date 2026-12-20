try: #ვიზღვევთ თავს ნულზე გაყოფის ან სხვა სიმბოლოს შეყვანის ერორისგან

  x = float(input("Enter first number: "))
  y = float(input("Enter second number: "))
  operation = input("Enter operation: ( +, -, *, / ): ")
  
  if operation == "+":
    print(f"Result is {x + y}")
  elif operation == "-":
    print(f"Result is {x - y}")
  elif operation == "*":
    print(f"Result is {x * y}")
  elif operation == "/":
    print(f"Result is {x / y}")
  else:
    print("incorrect operation!")

except ZeroDivisionError:
  print("Can't divide by zero")

except ValueError:
  print("invalid value")
