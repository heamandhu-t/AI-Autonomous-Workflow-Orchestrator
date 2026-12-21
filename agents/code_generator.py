
class CodeGenerator:

    def generate_code(self, task):

        # Validate input
        if not isinstance(task, str) or not task.strip():
            return {
                "task": task,
                "status": "failed",
                "message": "Invalid or empty task",
                "code": ""
            }

        task_text = task.lower().strip()

        code = ""
        template = ""

        # Template 1: Addition
        if "add two numbers" in task_text or "addition" in task_text or "sum two numbers" in task_text:

            template = "addition"

            code = """
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)
print("Sum:", result)
"""

        # Template 2: Factorial
        elif "factorial" in task_text:

            template = "factorial"

            code = """
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print("Factorial:", factorial(5))
"""

        # Template 3: Student Management
        elif "student" in task_text:

            template = "student"

            code = """
class Student:

    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)


student = Student("Rahul", 101)
student.display()
"""

        else:
            return {
                "task": task,
                "status": "unsupported",
                "message": "No matching code template found",
                "code": ""
            }

        return {
            "task": task,
            "status": "code_generated",
            "template": template,
            "message": "Code generated successfully",
            "code": code.strip()
        }


if __name__ == "__main__":

    generator = CodeGenerator()

    sample_tasks = [
        "Add two numbers",
        "Calculate factorial",
        "Create a student management system",
        "Create a weather application"
    ]

    for task in sample_tasks:

        result = generator.generate_code(task)

        print("\nTask:", result["task"])
        print("Status:", result["status"])
        print("Message:", result["message"])

        if result["code"]:
            print("Generated Code:")
            print(result["code"])
