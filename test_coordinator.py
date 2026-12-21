
from agents.coordinator import CoordinatorAgent


coordinator = CoordinatorAgent()


# Test 1: Valid project request
result = coordinator.receive_request("Build a student management system")
assert result["status"] == "workflow_started"
print("Test 1 passed: Valid project request")


# Test 2: Empty request
result = coordinator.receive_request("")
assert result["status"] == "error"
print("Test 2 passed: Empty request")


# Test 3: Whitespace request
result = coordinator.receive_request("   ")
assert result["status"] == "error"
print("Test 3 passed: Whitespace request")


# Test 4: Invalid input
result = coordinator.receive_request(None)
assert result["status"] == "error"
print("Test 4 passed: Invalid input")


# Test 5: Numeric input
result = coordinator.receive_request(123)
assert result["status"] == "error"
print("Test 5 passed: Numeric input")


print("\nAll Coordinator Agent tests passed successfully!")
