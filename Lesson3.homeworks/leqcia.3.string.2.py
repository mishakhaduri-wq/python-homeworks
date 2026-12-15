name = input("Enter your name: ").strip().capitalize()  #თავში და ბოლოში ვშლით გამოტოვებებს, ვიწყებთ დიდი ასოთი
surname = input("Enter your surname: ").strip().capitalize() #თავში და ბოლოში ვშლით გამოტოვერბებს, ვიწყებთ დიდი ასოთი
age = input("Enter your age: ").strip() #აქაც თავს ვიზღვევთ გამოტოვებებისგან
city = input("What is your city?: ").strip().capitalize()
favorite_language = input("Which programming language is your favorite? ").strip().capitalize()
hobby = input("What is your hobby?: ").strip().capitalize()

print("=" * 10 + " MY PROFILE " + "=" * 10)
print(f"Name: {name} {surname}\nAge: {age}\nCity: {city}\nFavorite programming language: {favorite_language}\nHobby: {hobby}")
print("=" * 32)