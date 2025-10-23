# time_message.py

time = int(input("Enter time in 24-hour format (0–23): "))

if time < 12:
    print("Good Morning! 🌅")
elif time < 18:
    print("Good Afternoon! ☀️")
else:
    print("Good Evening! 🌙")
