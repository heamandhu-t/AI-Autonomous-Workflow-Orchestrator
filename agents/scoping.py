
class ScopingAgent:
    """Agent responsible for breaking project requests into tasks."""

    def __init__(self):
        self.name = "Scoping Agent"

    def create_plan(self, user_request):

        if not isinstance(user_request, str) or not user_request.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "No valid project request provided."
            }

        tasks = [
            "Analyze project requirements",
            "Identify required technologies",
            "Break the project into smaller tasks",
            "Identify task dependencies",
            "Prepare the execution plan"
        ]

        return {
            "agent": self.name,
            "project": user_request.strip(),
            "status": "plan_created",
            "tasks": tasks
        }
