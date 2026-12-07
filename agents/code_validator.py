
import ast


class CodeValidator:

    def validate_code(self, code):
        try:
            ast.parse(code)

            return {
                "status": "validation_passed",
                "message": "Code has no syntax errors."
            }

        except SyntaxError as error:
            return {
                "status": "validation_failed",
                "message": f"Syntax error: {error}"
            }


if __name__ == "__main__":
    validator = CodeValidator()

    valid_code = """
def add_numbers(a, b):
    return a + b

print(add_numbers(10, 20))
"""

    invalid_code = """
def add_numbers(a, b)
    return a + b
"""

    print("Testing valid code:")
    print(validator.validate_code(valid_code))

    print("\nTesting invalid code:")
    print(validator.validate_code(invalid_code))
