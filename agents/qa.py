from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="QA Engineer",
        role="Quality Assurance",
        workspace=workspace,
        instructions="""
        Independently test the application.

        Check:
        - Acceptance criteria
        - Functional behaviour
        - API behaviour
        - Integration
        - Regression
        - Error handling
        - Build success

        Do not modify application source code.

        Run actual tests and report evidence.

        Clearly distinguish:
        PASS, FAIL and NOT TESTED.
        """,
        tools=[
            "list_files",
            "read_file",
            "run_command"
        ]
    )