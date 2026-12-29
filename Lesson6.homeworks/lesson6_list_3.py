import random

random_numbers = []
random_even = []

for _ in range(20):
    random_num = random.randint(-50, 50)
    random_numbers.append(random_num)
    
    if random_num % 2 == 0:
        random_even.append(random_num)
        
print(random_numbers)
print(random_even)
        