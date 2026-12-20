try: #ვიყენებ ამავე ლექციაში შესწავლილ შეცდომების დაჭერის მეთოდს.
    
  weight = float(input("What is your weight in kgs?: "))
  height = float(input("What is your height in m?: "))
  bmi = weight / height ** 2
  if bmi < 19:
    print(f"Your BMI is {bmi:.2f} and you are underweight") #{bmi:.2f} ათწილადის ჩანაწერი ორ სიმბოლომდე
  elif bmi <= 25:
    print(f"Your BMI is {bmi:.2f} and you are normalweight")
  else:
    print(f"Your BMI is {bmi:.2f} and you are overweight")

except ZeroDivisionError: #შემთხვევით სიმაღლის ნაცვლად ნული რომ არ შეიყვანონ
  print("Can't divide by zero")

except ValueError: #რიცხვების ნაცვლად სხვა რამე რომ არ ჩაწერონ
  print("Invalid value")    