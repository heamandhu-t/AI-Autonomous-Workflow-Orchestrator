
from agents.coordinator import CoordinatorAgent
from agents.coding import CodingAgent
from agents.qa import QAAgent


class WorkflowOrchestrator:

    def __init__(self):
        self.coordinator = CoordinatorAgent()
        self.coding_agent = CodingAgent()
        self.qa_agent = QAAgent()

    # 1. Validate task dependencies
    def validate_dependencies(self, tasks, dependencies):

        task_ids = {task["id"] for task in tasks}

        for task_id, dependency_list in dependencies.items():

            if task_id not in task_ids:
                return False, f"Invalid task ID: {task_id}"

            for dependency in dependency_list:

                if dependency not in task_ids:
                    return False, (
                        f"Task {task_id} depends on "
                        f"non-existent task {dependency}"
                    )

                if dependency == task_id:
                    return False, (
                        f"Task {task_id} cannot depend on itself"
                    )

        visited = set()
        recursion_stack = set()

        def detect_cycle(task_id):

            visited.add(task_id)
            recursion_stack.add(task_id)

            for dependency in dependencies.get(task_id, []):

                if dependency not in visited:

                    if detect_cycle(dependency):
                        return True

                elif dependency in recursion_stack:
                    return True

            recursion_stack.remove(task_id)
            return False

        for task_id in task_ids:

            if task_id not in visited:

                if detect_cycle(task_id):
                    return False, "Circular dependency detected"

        return True, "All dependencies are valid"

    # 2. Calculate task execution order
    def get_execution_order(self, tasks, dependencies):

        task_ids = [task["id"] for task in tasks]

        in_degree = {
            task_id: len(dependencies.get(task_id, []))
            for task_id in task_ids
        }

        execution_order = []

        ready_tasks = [
            task_id for task_id in task_ids
            if in_degree[task_id] == 0
        ]

        while ready_tasks:

            current_task = ready_tasks.pop(0)
            execution_order.append(current_task)

            for task_id in task_ids:

                if current_task in dependencies.get(task_id, []):

                    in_degree[task_id] -= 1

                    if in_degree[task_id] == 0:
                        ready_tasks.append(task_id)

        if len(execution_order) != len(task_ids):
            raise ValueError("Circular dependency detected")

        return execution_order

    # 3. Run complete workflow
    def run_workflow(self, user_request):

        if not user_request or not user_request.strip():

            return {
                "status": "failed",
                "message": "Project request cannot be empty."
            }

        # Coordinator receives the request
        coordinator_result = self.coordinator.receive_request(
            user_request
        )

        if coordinator_result.get("status") != "workflow_started":

            return {
                "status": "failed",
                "message": coordinator_result.get(
                    "message",
                    "Coordinator could not process the request."
                )
            }

        # Get Scoping Agent plan
        plan = coordinator_result.get("plan", {})
        raw_tasks = plan.get("tasks", [])

        if not raw_tasks:

            return {
                "status": "failed",
                "message": "No tasks were generated."
            }

        # Convert string tasks into dictionaries
        tasks = []

        for index, task in enumerate(raw_tasks, start=1):

            if isinstance(task, str):

                tasks.append({
                    "id": index,
                    "task": task
                })

            elif isinstance(task, dict):

                task_copy = task.copy()
                task_copy["id"] = task_copy.get("id", index)

                tasks.append(task_copy)

            else:

                return {
                    "status": "failed",
                    "message": f"Unsupported task format at position {index}."
                }

        # Prototype dependency mapping
        dependency_template = {
            1: [],
            2: [1],
            3: [1, 2],
            4: [3],
            5: [1, 2, 3, 4]
        }

        dependencies = {}

        for index, task in enumerate(tasks, start=1):

            task_id = task["id"]

            if len(tasks) == 5:
                dependencies[task_id] = dependency_template[index]
            else:
                dependencies[task_id] = []

        # Validate dependencies
        is_valid, validation_message = self.validate_dependencies(
            tasks,
            dependencies
        )

        if not is_valid:

            return {
                "status": "failed",
                "message": validation_message,
                "dependency_validation": validation_message
            }

        # Calculate execution order
        execution_order = self.get_execution_order(
            tasks,
            dependencies
        )

        task_lookup = {
            task["id"]: task for task in tasks
        }

        execution_results = []
        task_status = {}

        completed_tasks = 0
        failed_tasks = 0
        blocked_tasks = 0

        # Execute tasks
        for task_id in execution_order:

            task = task_lookup[task_id]
            task_dependencies = dependencies.get(task_id, [])

            result = {
                "task_id": task_id,
                "task": task["task"],
                "dependencies": task_dependencies
            }

            blocked_by = [
                dependency
                for dependency in task_dependencies
                if task_status.get(dependency) != "completed"
            ]

            if blocked_by:

                result["status"] = "blocked"
                result["blocked_by"] = blocked_by

                task_status[task_id] = "blocked"
                blocked_tasks += 1

                execution_results.append(result)
                continue

            try:

                # Coding Agent
                coding_result = self.coding_agent.execute_task(task["task"])

                result["coding_result"] = coding_result

                if (
                    not isinstance(coding_result, dict)
                    or coding_result.get("status") != "task_received"
                ):

                    result["status"] = "failed"
                    result["error"] = "Coding Agent failed."

                    task_status[task_id] = "failed"
                    failed_tasks += 1

                    execution_results.append(result)
                    continue

                # QA Agent
                qa_result = self.qa_agent.review_task(
                    task["task"],
                    coding_result
                )
                result["qa_result"] = qa_result

                if (
                    not isinstance(qa_result, dict)
                    or qa_result.get("status") != "review_passed"
                ):

                    result["status"] = "failed"
                    result["error"] = "QA Agent review failed."

                    task_status[task_id] = "failed"
                    failed_tasks += 1

                else:

                    result["status"] = "completed"

                    task_status[task_id] = "completed"
                    completed_tasks += 1

            except Exception as error:

                result["status"] = "failed"
                result["error"] = str(error)

                task_status[task_id] = "failed"
                failed_tasks += 1

            execution_results.append(result)

        # Final result
        return {
            "project": user_request,
            "status": "workflow_processed",
            "total_tasks": len(tasks),
            "completed_tasks": completed_tasks,
            "failed_tasks": failed_tasks,
            "blocked_tasks": blocked_tasks,
            "dependency_validation": validation_message,
            "execution_order": execution_order,
            "execution_results": execution_results
        }
