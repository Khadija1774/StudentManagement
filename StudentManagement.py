import json
import os

FILE_NAME = "students.json"


# ---------------- Student class ----------------
class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "grade": self.grade
        }


# ---------------- Manager class ----------------
class StudentManager:

    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r") as f:
                    data = json.load(f)
                # ensure we have a list of student dicts
                if isinstance(data, list):
                    self.students = data
                else:
                    print(f"Warning: {FILE_NAME} does not contain a list. Resetting students list.")
                    self.students = []
            except Exception as e:
                print(f"Error loading {FILE_NAME}:", e)
                self.students = []

    def save_data(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.students, f, indent=4)

    # ---- add student ----
    def add_student(self, student):
        for s in self.students:
            if s["id"] == student.id:
                print("Student ID already exists!")
                return

        self.students.append(student.to_dict())
        self.save_data()
        print("Student added successfully.")

    # ---- list students ----
    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\nID\tName\tGrade")
        print("---------------------")
        for s in self.students:
            # defensive access in case stored items are malformed
            sid = s.get('id', '<no id>') if isinstance(s, dict) else '<invalid>'
            name = s.get('name', '<no name>') if isinstance(s, dict) else '<invalid>'
            grade = s.get('grade', '<no grade>') if isinstance(s, dict) else '<invalid>'
            print(f"{sid}\t{name}\t{grade}")

    # ---- update student ----
    def update_student(self, student_id, new_name, new_grade):
        for s in self.students:
            if s["id"] == student_id:
                s["name"] = new_name
                s["grade"] = new_grade
                self.save_data()
                print("Student updated.")
                return

        print("Student not found.")

    # ---- delete student ----
    def delete_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_data()
                print("Student deleted.")
                return

        print("Student not found.")


# ---------------- Main program ----------------
def main():

    manager = StudentManager()

    while True:
        print("\n---- Student Management System ----")
        print("1. Add student")
        print("2. Update student")
        print("3. Delete student")
        print("4. List students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter name: ")
            grade = input("Enter grade: ")

            student = Student(sid, name, grade)
            manager.add_student(student)

        elif choice == "2":
            sid = input("Enter ID to update: ")
            name = input("Enter new name: ")
            grade = input("Enter new grade: ")

            manager.update_student(sid, name, grade)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()