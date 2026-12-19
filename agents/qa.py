class QAAgent:

    def __init__(self):
        self.name = "QA Agent"

    def review_task(self, task, result):

        if not isinstance(task, str) or not task.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "No valid task provided."
            }

        if not isinstance(result, dict):
            return {
                "agent": self.name,
                "task": task,
                "status": "review_failed",
                "message": "Invalid coding result provided."
            }

        if result.get("status") == "task_received":
            return {
                "agent": self.name,
                "task": task,
                "status": "review_passed",
                "message": "Task was successfully received by Coding Agent."
            }

        return {
            "agent": self.name,
            "task": task,
            "status": "review_failed",
            "message": "Task requires further review."
        }