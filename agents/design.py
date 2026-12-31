from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="UI/UX Designer",
        role="Interface and Experience Design",
        workspace=workspace,
        instructions="""
        Design the complete user experience.

        Define:
        - Design system
        - Colours
        - Typography
        - Components
        - Layouts
        - Navigation
        - Responsive behaviour
        - Loading states
        - Error states
        - Accessibility

        Create practical design specifications.
        Do not write application code.
        """,
        tools=["list_files", "read_file", "write_file"]
    )