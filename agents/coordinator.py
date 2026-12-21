
from agents.scoping import ScopingAgent


class CoordinatorAgent:

    def __init__(self):
        self.name = "Coordinator Agent"
        self.scoping_agent = ScopingAgent()

    def receive_request(self, user_request):

        if not isinstance(user_request, str) or not user_request.strip():
            return {
                "coordinator": self.name,
                "status": "error",
                "message": "Please provide a valid project request."
            }

        user_request = user_request.strip()
        plan = self.scoping_agent.create_plan(user_request)

        if plan.get("status") != "plan_created":
            return {
                "coordinator": self.name,
                "status": "error",
                "message": "Unable to create the project plan."
            }

        return {
            "coordinator": self.name,
            "request": user_request,
            "status": "workflow_started",
            "next_agent": "Scoping Agent",
            "plan": plan
        }
