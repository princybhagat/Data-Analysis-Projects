# Student Marks Data Analysis

students = {
    "Rahul": 85,
    "Priya": 92,
    "Aman": 76,
    "Sneha": 89,
    "Rohit": 95
}

# Average Marks
average = sum(students.values()) / len(students)

# Highest Marks
topper = max(students, key=students.get)

print("Student Marks Analysis")
print("----------------------")
print("Average Marks:", average)
print("Topper:", topper)
print("Highest Marks:", students[topper])
