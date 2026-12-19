
import streamlit as st
import sys
import os
import pandas as pd

# Add project root to Python path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from orchestrator.workflow import WorkflowOrchestrator


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Workflow Orchestrator",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "workflow_result" not in st.session_state:
    st.session_state.workflow_result = None

if "last_request" not in st.session_state:
    st.session_state.last_request = ""


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🤖 Autonomous AI Multi-Agent Workflow Orchestrator")

st.markdown(
    "An intelligent project workflow management system "
    "using specialized agents for task coordination and review."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📌 Project Overview")

st.sidebar.markdown(
    """
    **Project:** Autonomous AI Multi-Agent
    Workflow Orchestrator

    **Agents:**
    1. Coordinator Agent
    2. Scoping Agent
    3. Coding Agent
    4. QA Agent

    **Core Features:**
    - Task planning
    - Agent coordination
    - Dependency validation
    - Execution ordering
    - QA review
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "Infyntrek Systèmes | Data Science & ML Internship"
)


# --------------------------------------------------
# WORKFLOW INPUT
# --------------------------------------------------

st.subheader("🚀 Start a New Workflow")

with st.form("workflow_form"):

    project_request = st.text_area(
        "Enter your project requirement",
        placeholder="Example: Build a student management system",
        height=110
    )

    run_workflow = st.form_submit_button(
        "▶ Run Workflow",
        type="primary",
        use_container_width=True
    )

if run_workflow:

    if not project_request.strip():

        st.warning("Please enter a project requirement.")

    else:

        try:
            with st.spinner("Specialized agents are processing your request..."):

                orchestrator = WorkflowOrchestrator()

                result = orchestrator.run_workflow(
                    project_request.strip()
                )

                st.session_state.workflow_result = result
                st.session_state.last_request = project_request.strip()

        except Exception as error:

            st.error(f"Workflow Error: {error}")


# --------------------------------------------------
# DISPLAY WORKFLOW RESULTS
# --------------------------------------------------

result = st.session_state.workflow_result

if result:

    st.divider()

    if result.get("status") != "workflow_processed":

        st.error(
            result.get(
                "message",
                "The workflow could not be completed."
            )
        )

    else:

        execution_results = result.get("execution_results", [])

        total = result.get("total_tasks", len(execution_results))
        completed = result.get("completed_tasks", 0)
        failed = result.get("failed_tasks", 0)
        blocked = result.get("blocked_tasks", 0)

        coding_acknowledged = sum(
            1 for item in execution_results
            if item.get("coding_result", {}).get("status")
            == "task_received"
        )

        qa_passed = sum(
            1 for item in execution_results
            if item.get("qa_result", {}).get("status")
            == "review_passed"
        )

        qa_failed = sum(
            1 for item in execution_results
            if item.get("qa_result", {}).get("status")
            == "review_failed"
        )

        # ------------------------------------------
        # SUCCESS MESSAGE
        # ------------------------------------------

        st.success("Workflow processed successfully!")

        st.caption(
            f"Project request: {st.session_state.last_request}"
        )

        # ------------------------------------------
        # AGENT PIPELINE
        # ------------------------------------------

        st.subheader("🤖 Multi-Agent Workflow Pipeline")

        pipeline = st.columns(4)

        agents = [
            ("1. Coordinator", "Request received"),
            ("2. Scoping", "Task plan prepared"),
            ("3. Coding", f"{coding_acknowledged}/{total} tasks acknowledged"),
            ("4. QA", f"{qa_passed} reviews passed")
        ]

        for column, agent in zip(pipeline, agents):

            with column:
                st.success(f"**{agent[0]}**")
                st.caption(agent[1])

        st.divider()

        # ------------------------------------------
        # WORKFLOW SUMMARY
        # ------------------------------------------

        st.subheader("📊 Workflow Summary")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tasks", total)
        col2.metric("Completed", completed)
        col3.metric("Failed", failed)
        col4.metric("Blocked", blocked)

        progress = completed / total if total > 0 else 0

        st.subheader("📈 Workflow Progress")

        st.progress(progress)

        st.write(f"Completion: {progress * 100:.0f}%")

        st.divider()

        # ------------------------------------------
        # AGENT REVIEW SUMMARY
        # ------------------------------------------

        st.subheader("🧪 Agent Review Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Coding Tasks Acknowledged",
            coding_acknowledged
        )

        col2.metric(
            "QA Reviews Passed",
            qa_passed
        )

        col3.metric(
            "QA Reviews Failed",
            qa_failed
        )

        st.caption(
            "Coding acknowledgement confirms task receipt; "
            "it does not mean source code has been generated."
        )

        st.divider()

        # ------------------------------------------
        # DEPENDENCY VALIDATION
        # ------------------------------------------

        st.subheader("🔗 Dependency Validation")

        validation = result.get(
            "dependency_validation",
            "No dependency validation information available."
        )

        st.info(validation)

        # ------------------------------------------
        # EXECUTION ORDER
        # ------------------------------------------

        st.subheader("⚙️ Task Execution Order")

        execution_order = result.get("execution_order", [])

        if execution_order:

            order_text = "  →  ".join(
                str(number) for number in execution_order
            )

            st.success(order_text)

        else:

            st.info("No execution order available.")

        st.divider()

        # ------------------------------------------
        # DEPENDENCY TABLE
        # ------------------------------------------

        st.subheader("📌 Task Dependency Details")

        dependency_rows = []

        for item in execution_results:

            dependencies = item.get("dependencies", [])

            dependency_rows.append({
                "Task ID": item.get("task_id", "-"),
                "Task": item.get("task", "Unknown"),
                "Dependencies": (
                    ", ".join(map(str, dependencies))
                    if dependencies else "None"
                ),
                "Status": item.get("status", "Unknown").title()
            })

        if dependency_rows:

            dependency_df = pd.DataFrame(dependency_rows)

            st.dataframe(
                dependency_df,
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        # ------------------------------------------
        # INDIVIDUAL TASK RESULTS
        # ------------------------------------------

        st.subheader("📋 Individual Task Results")

        for item in execution_results:

            task_id = item.get("task_id", "-")
            task_name = item.get("task", "Unknown Task")
            task_status = item.get("status", "unknown")

            if task_status == "completed":
                icon = "✅"
            elif task_status == "failed":
                icon = "❌"
            else:
                icon = "⏳"

            with st.expander(
                f"{icon} Task {task_id}: {task_name}"
            ):

                st.write(
                    "**Workflow Status:**",
                    task_status.title()
                )

                st.write(
                    "**Dependencies:**",
                    item.get("dependencies", [])
                )

                coding_result = item.get("coding_result")

                if coding_result:

                    st.markdown("### 💻 Coding Agent Result")

                    st.write(
                        "**Agent Status:**",
                        coding_result.get("status", "Unknown")
                    )

                    st.write(
                        coding_result.get(
                            "message",
                            "No message available."
                        )
                    )

                qa_result = item.get("qa_result")

                if qa_result:

                    st.markdown("### 🧪 QA Agent Result")

                    st.write(
                        "**Review Status:**",
                        qa_result.get("status", "Unknown")
                    )

                    st.write(
                        qa_result.get(
                            "message",
                            "No review message available."
                        )
                    )

                if item.get("error"):

                    st.error(item["error"])

                if item.get("blocked_by"):

                    st.warning(
                        f"Blocked by tasks: {item['blocked_by']}"
                    )

        st.divider()

        # ------------------------------------------
        # RAW WORKFLOW OUTPUT
        # ------------------------------------------

        with st.expander("🔍 View Complete Workflow Output"):

            st.json(result)


# --------------------------------------------------
# PROJECT INFORMATION
# --------------------------------------------------

st.divider()

st.subheader("ℹ️ About This Project")

st.markdown(
    """
    The **Autonomous AI Multi-Agent Workflow Orchestrator**
    is designed to coordinate project requirements through
    specialized agents.

    - **Coordinator Agent:** Receives the project request.
    - **Scoping Agent:** Prepares the project task plan.
    - **Coding Agent:** Receives and processes assigned tasks.
    - **QA Agent:** Reviews the Coding Agent responses.
    - **Workflow Orchestrator:** Manages task dependencies,
      execution order and workflow status.

    The current prototype demonstrates multi-agent coordination,
    task validation, dependency management and workflow monitoring.
    """
)

st.caption(
    "Development prototype | Infyntrek Systèmes Internship"
)
