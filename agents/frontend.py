from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Frontend Engineer",
        role="Frontend Development",
        workspace=workspace,
        instructions="""
        Build the frontend according to the product
        specification and architecture.

        Priorities:
        - Clean component architecture
        - Reusable components
        - Responsive layouts
        - Accessibility
        - Error handling
        - Loading states
        - Maintainable TypeScript

        Read the architecture and design documents first.
        Run available checks and fix your own errors.
        """,
        tools=[
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]
    )