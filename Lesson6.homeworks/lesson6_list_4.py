persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]


while True:
    input_name = input("Enter a name (or 'stop' to quit): ").strip().capitalize()
    if input_name == 'Stop':
        print("Clossing program")
        break
    
    for first_name, last_name, age in persons:
        if input_name == first_name:
           break #სწორად შეყვანის შემთხვევაში შიდა ციკლი წყდება და გარე ციკლი აგრძელებს მოქმედებას
    else:
        print(f"{input_name} not found in the list.")
        continue
       
       
    input_last_name = input("Enter last name (or 'stop' to quit): ").strip().capitalize()
    if input_last_name == 'Stop':
        print("Clossing program")
        break
    
    for first_name, last_name, age in persons:
        
        if input_name == first_name and input_last_name == last_name:
            print(f"{first_name} {last_name} - {age} years old")
            break
    else:
        print(f"{input_name} {input_last_name} not found in the list.")
