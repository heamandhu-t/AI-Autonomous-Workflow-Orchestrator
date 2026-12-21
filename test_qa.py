from agents.qa import QAAgent
from agents.coding import CodingAgent

coding = CodingAgent()
qa = QAAgent()

task = "Create a student registration module"

# Test 1: Successful coding result
coding_result = coding.execute_task(task)
qa_result = qa.review_task(task, coding_result)

print("Test 1: Successful Result")
print(qa_result)

assert qa_result["status"] == "review_passed"

# Test 2: Empty task
empty_result = qa.review_task("", coding_result)

print("\nTest 2: Empty Task")
print(empty_result)

assert empty_result["status"] == "error"

# Test 3: Invalid coding result
invalid_result = qa.review_task(task, None)

print("\nTest 3: Invalid Result")
print(invalid_result)

assert invalid_result["status"] == "review_failed"

# Test 4: Missing coding status
missing_status = qa.review_task(task, {})

print("\nTest 4: Missing Status")
print(missing_status)

assert missing_status["status"] == "review_failed"

print("\nAll QA tests passed successfully!")