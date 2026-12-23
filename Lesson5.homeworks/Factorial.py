
num = int(input("Please enter positive number: "))
factorial = 1 #ნულის ფაქტორიალი 1-ია ამიტომ დავიწყოთ 1-ით

for i in range(num, 0, -1):
  factorial *= i

print(f"Factorial of {num} is {factorial}")