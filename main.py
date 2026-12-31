from pathlib import Path
import re

from config import PROJECTS_DIR, MEMORY_DIR

from orchestrator import Orchestrator


def main():

    print("=" * 60)
    print("       AUTONOMOUS AI DEVELOPMENT PLATFORM")
    print("=" * 60)

    idea = input(
        "\nWhat application should I build?\n\n> "
    ).strip()

    if not idea:
        print("No project idea provided.")
        return

    project_name = input(
        "\nProject name: "
    ).strip()

    if not project_name:
        project_name = "new_project"

    project_name = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        project_name
    )

    workspace = PROJECTS_DIR / project_name

    if workspace.exists() and any(workspace.iterdir()):
        print(
            "\nThis project folder already contains files."
        )

        print(
            "The agent will work in the existing workspace."
        )

    workspace.mkdir(
        parents=True,
        exist_ok=True
    )

    orchestrator = Orchestrator(
        project_name=project_name,
        workspace=workspace,
        memory_dir=MEMORY_DIR
    )

    try:

        result = orchestrator.run_development(idea)

        print("\nPROJECT SUMMARY")

        print(
            f"Project: {result['project']}"
        )

        print(
            f"Location: {workspace}"
        )

        print(
            f"Workflow: {result['workflow']}"
        )

    except Exception as error:

        print("\nDEVELOPMENT STOPPED.")

        print(f"Reason: {error}")

        print(
            "\nCheck the project files and agent reports "
            "before resuming."
        )


if __name__ == "__main__":
    main()