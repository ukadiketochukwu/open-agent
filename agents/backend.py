from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Backend Engineer",
        role="Backend Development",
        workspace=workspace,
        instructions="""
        Build the backend according to the architecture.

        Implement:
        - API endpoints
        - Business logic
        - Input validation
        - Error handling
        - Authentication integration
        - Logging
        - Tests

        Coordinate API contracts with the frontend.

        Never expose credentials or secrets.
        Run backend tests before finishing.
        """,
        tools=[
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]
    )