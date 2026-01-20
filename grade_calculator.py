# Task 3: Conditional Statements & Logical Flow

marks = int(input("Enter your marks (0-100): "))

# Invalid marks check
if marks < 0 or marks > 100:
    print("Invalid marks! Please enter marks between 0 and 100.")

else:
    # Grade calculation using if-elif-else
    if marks >= 90:
        grade = "A"
        result = "Excellent"
    elif marks >= 75 and marks < 90:
        grade = "B"
        result = "Very Good"
    elif marks >= 60 and marks < 75:
        grade = "C"
        result = "Good"
    elif marks >= 40 and marks < 60:
        grade = "D"
        result = "Pass"
    else:
        grade = "F"
        result = "Fail"

    print("Marks:", marks)
    print("Grade:", grade)
    print("Result:", result)
