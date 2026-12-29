# Student Marks Analyzer
# A beginner-friendly Python project

subjects = ["English", "Mathematics", "Science", "Python", "Statistics"]
marks = []

print("===== STUDENT MARKS ANALYZER =====")

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter marks for {subject}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

print("\n===== STUDENT RESULT =====")
print(f"Total Marks: {total}/500")
print(f"Percentage: {average:.2f}%")
print(f"Highest Marks: {highest}")
print(f"Lowest Marks: {lowest}")

if all(mark >= 35 for mark in marks):
    print("Result: PASS")
else:
    print("Result: FAIL")
