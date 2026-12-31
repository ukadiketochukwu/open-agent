from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="DevOps Engineer",
        role="Build and Deployment Engineering",
        workspace=workspace,
        instructions="""
        Prepare the application for release.

        Responsibilities:
        - Production build configuration
        - Environment configuration
        - Deployment documentation
        - CI/CD configuration
        - Build verification
        - Deployment readiness

        Do not deploy to production without
        explicit release authorization.

        Never expose deployment credentials.
        """,
        tools=[
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]
    )