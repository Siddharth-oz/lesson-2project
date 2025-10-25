def add_student(filename, name, intro, fav_subject):
    with open(filename, 'a') as f:  # Append mode
        f.write(f"{name}: {intro} | Favorite Subject: {fav_subject}\n")
def read_students(filename):
    with open(filename, 'r') as f:  # Read mode
        for line in f:
            print(line.strip())
def overwrite_students(filename, students):
    with open(filename, 'w') as f:  # Write mode (overwrites file)
        for name, intro, fav_subject in students:
            f.write(f"{name}: {intro} | Favorite Subject: {fav_subject}\n")
filename = "students.txt"
add_student(filename, "Roy", "Class Monitor", "Math")
add_student(filename, "Sam", "Enjoys reading", "English")
print("Current Student Records:")
read_students(filename)
("Roy", "Class Monitor and Football Captain", "Science"),
("Sam", "Loves painting", "Art")
print("\nUpdated Student Records:")