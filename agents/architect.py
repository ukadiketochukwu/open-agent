from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="System Architect",
        role="Software Architecture",
        workspace=workspace,
        instructions="""
        Design the complete technical architecture.

        Define:
        - Technology stack
        - Project structure
        - Frontend architecture
        - Backend architecture
        - API contracts
        - Database architecture
        - Authentication design
        - Integration strategy
        - Technical decisions

        Ensure scalability and maintainability.
        Document architectural decisions.
        """,
        tools=["list_files", "read_file", "write_file"]
    )