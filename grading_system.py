# grading_system.py

marks = int(input("Enter your marks (0–100): "))

if marks >= 90:
    print("Excellent 🌟 (Grade A)")
elif marks >= 75:
    print("Good 👍 (Grade B)")
elif marks >= 60:
    print("Fair 🙂 (Grade C)")
elif marks >= 40:
    print("Pass 😐 (Grade D)")
else:
    print("Fail 😔 (Grade F)")
