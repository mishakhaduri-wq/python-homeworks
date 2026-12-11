time_seconds = int(input("დაწერეთ წამების რაოდენობა: "))
time_hours = int(time_seconds / 3600) #1 საათში 3600 წამია, გვჭირდება მთელი რიცხვი, ვიყენებ ინტეჯერს.
time_minutes = int((time_seconds % 3600)/60) #რაც დაგვრჩა ნაშთი წამებში ის გადაგვყავს წუთებში
time_rest_seconds = time_seconds - time_hours*3600 - time_minutes * 60 #ოპერაციების შედეგად დარჩენილი წამები
print(f"{time_seconds} წამი არის  {time_hours} საათი, {time_minutes} წუთი, {time_rest_seconds} წამი")
