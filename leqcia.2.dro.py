seconds = int(input("დაწერეთ წამების რაოდენობა: "))
hours = int(seconds / 3600) #1 საათში 3600 წამია, გვჭირდება მთელი რიცხვი, ვიყენებ ინტეჯერს.
minutes = int((seconds % 3600)/60) #რაც დაგვრჩა ნაშთი წამებში ის გადაგვყავს წუთებში
rest_seconds = seconds - hours*3600 - minutes * 60 #ოპერაციების შედეგად დარჩენილი წამები
print(f"{seconds} წამი არის  {hours} საათი, {minutes} წუთი, {rest_seconds} წამი")
