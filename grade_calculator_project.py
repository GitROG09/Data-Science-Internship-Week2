# grade_calculator_project.py

def grade_calculator(marks):
    if marks >= 90:
        return "Grade: A 🎉 Excellent work!"
    elif marks >= 75:
        return "Grade: B 👍 Good job!"
    elif marks >= 60:
        return "Grade: C 🙂 Keep improving!"
    elif marks >= 40:
        return "Grade: D 😐 Need more effort!"
    else:
        return "Grade: F 😔 Don't give up! Try again!"

print("🎓 Student Grade Calculator 🎓")
marks = int(input("Enter your marks (0–100): "))
print(grade_calculator(marks))
