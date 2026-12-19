
from agents.scoping import ScopingAgent

scoping = ScopingAgent()

# Test 1: Valid project request
result = scoping.create_plan("Build a student management system")

print("Test 1: Valid Request")
print(result)
assert result["status"] == "plan_created"
assert len(result["tasks"]) == 5

# Test 2: Empty request
empty_result = scoping.create_plan("")

print("\nTest 2: Empty Request")
print(empty_result)
assert empty_result["status"] == "error"

# Test 3: Whitespace request
space_result = scoping.create_plan("   ")

print("\nTest 3: Whitespace Request")
print(space_result)
assert space_result["status"] == "error"

# Test 4: Invalid input
invalid_result = scoping.create_plan(None)

print("\nTest 4: Invalid Input")
print(invalid_result)
assert invalid_result["status"] == "error"

print("\nAll Scoping Agent tests passed successfully!")
