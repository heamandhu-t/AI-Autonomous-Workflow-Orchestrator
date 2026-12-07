
import streamlit as st
import sys
import os

# Add project root to Python path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from orchestrator.workflow import WorkflowOrchestrator


# Page configuration
st.set_page_config(
    page_title="AI Workflow Orchestrator",
    page_icon="🤖",
    layout="wide"
)


# Dashboard heading
st.title("🤖 Autonomous AI Multi-Agent Workflow Orchestrator")

st.markdown(
    "Manage project tasks through intelligent multi-agent coordination."
)

st.divider()


# Sidebar
st.sidebar.title("Project Overview")

st.sidebar.write(
    "Autonomous AI Multi-Agent Workflow Orchestrator"
)

st.sidebar.info(
    """
    This system coordinates multiple agents:

    1. Coordinator Agent
    2. Scoping Agent
    3. Coding Agent
    4. QA Agent
    """
)


# User input
st.subheader("🚀 Start a New Workflow")

project_request = st.text_area(
    "Enter your project requirement",
    placeholder="Example: Build a student management system",
    height=120
)


# Run workflow
if st.button("▶ Run Workflow", type="primary"):

    if not project_request.strip():

        st.warning("Please enter a project requirement.")

    else:

        try:
            with st.spinner("AI Agents are processing your workflow..."):

                orchestrator = WorkflowOrchestrator()

                result = orchestrator.run_workflow(project_request)

                st.session_state["workflow_result"] = result

        except Exception as error:

            st.error(f"Workflow Error: {error}")


# Display results
result = st.session_state.get("workflow_result")


if result:

    if result.get("status") == "workflow_processed":

        st.success("Workflow processed successfully!")

        st.divider()

        # Summary
        st.subheader("📊 Workflow Summary")

        total = result["total_tasks"]
        completed = result["completed_tasks"]
        failed = result["failed_tasks"]
        blocked = result["blocked_tasks"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tasks", total)
        col2.metric("Completed", completed)
        col3.metric("Failed", failed)
        col4.metric("Blocked", blocked)

        # Progress
        progress = completed / total if total > 0 else 0

        st.subheader("📈 Workflow Progress")

        st.progress(progress)

        st.write(f"Completion: {progress * 100:.0f}%")

        st.divider()

        # Dependency validation
        st.subheader("🔗 Dependency Validation")

        st.info(result["dependency_validation"])

        # Execution order
        st.subheader("⚙️ Task Execution Order")

        execution_order = result["execution_order"]

        st.write(
            " → ".join(str(number) for number in execution_order)
        )

        st.divider()

        # Individual task details
        st.subheader("📋 Individual Task Results")

        for task_result in result["execution_results"]:

            task_id = task_result["task_id"]
            task_name = task_result["task"]
            status = task_result["status"]

            if status == "completed":
                icon = "✅"

            elif status == "failed":
                icon = "❌"

            else:
                icon = "⏳"

            with st.expander(
                f"{icon} Task {task_id}: {task_name}"
            ):

                st.write("**Status:**", status.title())

                st.write(
                    "**Dependencies:**",
                    task_result.get("dependencies", [])
                )

                if "coding_result" in task_result:

                    st.write("**Coding Agent Result**")

                    st.json(task_result["coding_result"])

                if "qa_result" in task_result:

                    st.write("**QA Agent Result**")

                    st.json(task_result["qa_result"])

                if "error" in task_result:

                    st.error(task_result["error"])

                if "blocked_by" in task_result:

                    st.warning(
                        f"Blocked by tasks: {task_result['blocked_by']}"
                    )

    else:

        st.error(
            result.get("message", "Workflow could not be completed.")
        )


# Project information
st.divider()

st.subheader("ℹ️ About This Project")

st.write(
    """
    The Autonomous AI Multi-Agent Workflow Orchestrator
    is designed to manage project tasks using specialized agents.

    The Coordinator Agent receives the request.
    The Scoping Agent prepares tasks.
    The Coding Agent processes tasks.
    The QA Agent reviews the results.

    The Workflow Orchestrator manages dependencies,
    execution order and task status.
    """
)
