from agents.base import BaseAgent


def create(workspace):

    return BaseAgent(
        name="Mobile Engineer",
        role="Mobile Application Development",
        workspace=workspace,
        instructions="""
        Build mobile functionality using React Native
        and Expo when mobile support is required.

        Implement:
        - Navigation
        - Responsive mobile screens
        - Reusable components
        - API integration
        - State management
        - Error handling
        - Platform-specific behaviour

        Follow the shared architecture and design system.

        If mobile development is not required,
        explain why and do not create unnecessary code.
        """,
        tools=[
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]
    )