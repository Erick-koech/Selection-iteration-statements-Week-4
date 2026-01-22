# DATA STRUCTURES WITH SELECTION & ITERATION

# 1. LIST - with iteration and selection
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

# 2. DICTIONARY - with iteration and selection
student_grades = {"Alice": 85, "Bob": 92, "Charlie": 78}
for name, grade in student_grades.items():
    if grade >= 80:
        print(f"{name} passed")
    else:
        print(f"{name} failed")

# 3. TUPLE with unpacking
coordinates = [(1, 2), (3, 4), (5, 6)]
for x, y in coordinates:
    if x > 2:
        print(f"Point ({x}, {y}) is in right region")

# 4. SET - with iteration and condition
unique_colors = {"red", "blue", "green"}
for color in unique_colors:
    if len(color) > 4:
        print(f"{color} has more than 4 letters")

# 5. NESTED STRUCTURE - with nested iteration and selection
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for value in row:
        if value > 5:
            print(f"Found {value}")