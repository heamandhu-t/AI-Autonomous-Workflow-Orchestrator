
class TaskClassifier:

    def classify_task(self, task):

        if not isinstance(task, str) or not task.strip():
            return {"error": "Please provide a valid task description."}

        task_text = task.lower()

        if any(word in task_text for word in ["test", "testing", "bug", "error", "debug"]):
            category = "Testing"
        elif any(word in task_text for word in ["document", "documentation", "report", "readme"]):
            category = "Documentation"
        elif any(word in task_text for word in ["research", "analyze", "analysis", "study"]):
            category = "Research"
        else:
            category = "Development"
        if any(word in task_text for word in
               ["urgent", "critical", "security", "blocker",
                "failure", "error", "bug", "fix"]):
            priority = "High"

        elif any(word in task_text for word in
                 ["create", "build", "implement", "integrate", "update"]):
            priority = "Medium"

        else:
            priority = "Low"
            
        return {
            "task": task,
            "category": category,
            "priority": priority
        }


if __name__ == "__main__":

    classifier = TaskClassifier()

    sample_tasks = [
        "Fix the login page error",
        "Create a student registration module",
        "Prepare project documentation",
        "Research machine learning algorithms"
    ]

    for task in sample_tasks:
        print(classifier.classify_task(task))
