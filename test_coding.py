
from agents.coding import CodingAgent

coding = CodingAgent()

# Test 1: Valid coding task
result = coding.execute_task("Create a student registration module")

print("Test 1: Valid Task")
print(result)
assert result["status"] == "task_received"

# Test 2: Empty task
empty_result = coding.execute_task("")

print("\nTest 2: Empty Task")
print(empty_result)
assert empty_result["status"] == "error"

# Test 3: Whitespace-only task
space_result = coding.execute_task("   ")

print("\nTest 3: Whitespace Task")
print(space_result)
assert space_result["status"] == "error"

# Test 4: Invalid input type
invalid_result = coding.execute_task(None)

print("\nTest 4: Invalid Input")
print(invalid_result)
assert invalid_result["status"] == "error"

print("\nAll Coding Agent tests passed successfully!")
