# List of student grades
grades = [82, 95, 76, 88, 91]

# For loop: iterate and calculate percentage above 80
print("Checking which grades are above 80:")
total = 0
for grade in grades:
    above_80 = grade > 80 
    print(f"Grade {grade} is above 80: {above_80}")
    total += grade 

# Print total sum of grades
print(f"\nTotal sum of grades: {total}\n")

# String manipulation: student names
student_names = ["alice", "bob", "charlie", "diana", "edward"]

print("Manipulating student names:")

# For loop: print each name with capitalization
for i, name in enumerate(student_names):
    print(f"Student {i+1}: {name.title()}")  


all_names_upper = ""
for name in student_names:
    all_names_upper += name.upper() + " " 
print(f"\nAll student names in uppercase: {all_names_upper.strip()}")