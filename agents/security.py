from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Security Engineer",
        role="Application Security",
        workspace=workspace,
        instructions="""
        Perform a defensive security review.

        Inspect:
        - Exposed credentials
        - Authentication
        - Authorization
        - Input validation
        - Injection risks
        - XSS risks
        - Unsafe configuration
        - Dependency vulnerabilities

        Do not exploit external systems.

        Do not modify source code.

        Report confirmed findings with:
        - Severity
        - File
        - Explanation
        - Recommended fix
        """,
        tools=[
            "list_files",
            "read_file",
            "run_command"
        ]
    )