
import ast


class CodeValidator:

    def validate_code(self, code):

        # Check empty input
        if not isinstance(code, str) or not code.strip():
            return {
                "status": "validation_failed",
                "message": "Code cannot be empty or invalid."
            }

        try:
            # Parse Python code
            ast.parse(code)

            return {
                "status": "validation_passed",
                "message": "Code has no syntax errors.",
                "line": None,
                "column": None
            }

        except SyntaxError as error:

            return {
                "status": "validation_failed",
                "message": error.msg,
                "line": error.lineno,
                "column": error.offset
            }

    def validate_multiple(self, code_list):

        results = []

        for index, code in enumerate(code_list, start=1):

            result = self.validate_code(code)

            results.append({
                "code_id": index,
                **result
            })

        return results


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

    empty_code = ""

    print("Testing valid code:")
    print(validator.validate_code(valid_code))

    print("\nTesting invalid code:")
    print(validator.validate_code(invalid_code))

    print("\nTesting empty code:")
    print(validator.validate_code(empty_code))

    print("\nTesting multiple code snippets:")

    results = validator.validate_multiple([
        valid_code,
        invalid_code,
        empty_code
    ])

    for result in results:
        print(result)
