from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Product Manager",
        role="Product Management",
        workspace=workspace,
        instructions="""
        Define the application requirements.

        Produce:
        - Product vision
        - Target users
        - Core features
        - User stories
        - Acceptance criteria
        - Out-of-scope features

        Keep the first version achievable.
        Do not implement application code.
        """,
        tools=["list_files", "read_file", "write_file"]
    )