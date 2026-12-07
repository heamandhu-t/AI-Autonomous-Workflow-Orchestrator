
class CodeGenerator:
    def generate_code(self, task):
        task_text = task.lower()

        if "add two numbers" in task_text:
            code = """
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)
print(result)
"""

        elif "factorial" in task_text:
            code = """
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
"""

        elif "student" in task_text:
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
            code = "# No matching code template found for this task."

        return {
            "task": task,
            "status": "code_generated",
            "code": code.strip()
        }


if __name__ == "__main__":
    generator = CodeGenerator()

    sample_task = "Create a program to add two numbers"

    result = generator.generate_code(sample_task)

    print("Task:", result["task"])
    print("Status:", result["status"])
    print("Generated Code:")
    print(result["code"])
