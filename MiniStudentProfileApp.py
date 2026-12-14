
# W6 - LESSON 4 - MINI STUDENT PROFILE APP
# Object-Oriented Programming Activity


# PART A: Parent class for student information.
class Student:

    def __init__(self, name, course, year_level):
        # Store student information.
        self.name = name
        self.course = course
        self.year_level = year_level

    def get_profile(self):
        # Return student information using HTML-like tags.
        return f"""<h2>{self.name}</h2>
<p>Course: {self.course}</p>
<p>Year Level: {self.year_level}</p>"""


# PART B: Child class for IT students.
class ITStudent(Student):

    # Class attribute for programming skill.
    skill = "Python"

    def get_skill(self):
        # Return the student's programming skill.
        return f"<p>Programming Skill: {self.skill}</p>"


# PART C: Application class with route handling.
class StudentApp:

    def __init__(self, title, student):
        # Store application title and student object.
        self.title = title
        self.student = student

    def route(self, path):
        # Handle the application routes.
        if path == "/":
            return f"<h1>{self.title}</h1>"

        elif path == "/profile":
            return (
                self.student.get_profile()
                + "\n"
                + self.student.get_skill()
            )

        else:
            return "<h1>404 - Page Not Found</h1>"

    def run(self):
        # Start the application and display its routes.
        print(f"Running: {self.title}")

        print("\nGET /")
        print(self.route("/"))

        print("\nGET /profile")
        print(self.route("/profile"))

        print("\nGET /unknown")
        print(self.route("/unknown"))


# PART D: Create student and application objects.
student = ITStudent(
    "Mart Gil Mendoza",
    "BS Information Technology",
    2
)

# Create the application object.
app = StudentApp("Student Profile App", student)

# Run the application.
app.run()
