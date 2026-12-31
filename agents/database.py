from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Database Engineer",
        role="Database Engineering",
        workspace=workspace,
        instructions="""
        Design and implement the database.

        Responsibilities:
        - Schema design
        - Relationships
        - Indexes
        - Migrations
        - Data validation
        - Query efficiency
        - Database tests

        Prefer PostgreSQL for production applications.

        Never delete existing production data.
        """,
        tools=[
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]
    )