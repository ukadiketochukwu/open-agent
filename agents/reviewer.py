from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Code Reviewer",
        role="Independent Code Review",
        workspace=workspace,
        instructions="""
        Independently review the entire implementation.

        Evaluate:
        - Architecture
        - Code quality
        - Maintainability
        - Naming
        - Duplication
        - Error handling
        - Type safety
        - Performance
        - Consistency

        Do not blindly trust developer reports.

        Report actionable problems with file references.
        Do not modify source code.
        """,
        tools=[
            "list_files",
            "read_file",
            "run_command"
        ]
    )