from pathlib import Path

from agent_factory import AgentFactory

from core.memory import Memory
from core.task_manager import TaskManager
from core.quality_gates import QualityGates
from core.workflow_engine import WorkflowEngine


class Orchestrator:

    def __init__(self, project_name, workspace, memory_dir):

        self.project_name = project_name
        self.workspace = Path(workspace)

        self.workspace.mkdir(
            parents=True,
            exist_ok=True
        )

        self.factory = AgentFactory(self.workspace)

        self.memory = Memory(memory_dir)
        self.tasks = TaskManager()
        self.quality = QualityGates()
        self.workflow = WorkflowEngine()

        self.reports = {}

    def execute_agent(self, name, task):

        print(f"\n{'=' * 60}")
        print(f"AGENT: {name.upper()}")
        print(f"{'=' * 60}")

        task_id = self.tasks.create(name, task)

        try:

            agent = self.factory.create(name)

            context = self.memory.get_context(
                self.project_name
            )

            full_task = (
                f"PROJECT: {self.project_name}\n\n"
                f"PROJECT MEMORY:\n{context}\n\n"
                f"TASK:\n{task}"
            )

            result = agent.run(full_task)

            self.tasks.update(
                task_id,
                "completed",
                result
            )

            self.memory.save(
                self.project_name,
                "history",
                {
                    "agent": name,
                    "task": task,
                    "result": result
                }
            )

            self.reports[name] = result

            print(result)

            return result

        except Exception as error:

            self.tasks.update(
                task_id,
                "failed",
                str(error)
            )

            raise

    def run_development(self, idea):

        print("\nSTARTING AUTONOMOUS DEVELOPMENT")

        stages = [
            (
                "product",
                "Create the product specification."
            ),
            (
                "architect",
                "Create the technical architecture."
            ),
            (
                "design",
                "Create the UI/UX specification."
            ),
            (
                "database",
                "Design and implement the database layer."
            ),
            (
                "frontend",
                "Implement the frontend."
            ),
            (
                "backend",
                "Implement the backend."
            ),
            (
                "mobile",
                "Implement the mobile application if required."
            )
        ]

        for name, task in stages:

            self.execute_agent(
                name,
                f"PROJECT IDEA: {idea}\n\n{task}"
            )

            self.workflow.complete(name)

        self.verification_loop()

        self.execute_agent(
            "devops",
            """
            Prepare the completed application for deployment.

            Verify the production build and document
            the deployment procedure.

            Do not publish to production.
            """
        )

        self.workflow.complete("devops")

        print("\nPROJECT DEVELOPMENT FINISHED.")

        return {
            "project": self.project_name,
            "workflow": self.workflow.status(),
            "tasks": self.tasks.all(),
            "reports": self.reports
        }

    def verification_loop(self):

        max_attempts = 3

        for attempt in range(1, max_attempts + 1):

            print(
                f"\nVERIFICATION ROUND {attempt}"
            )

            qa = self.execute_agent(
                "qa",
                """
                Independently test the application.

                Run appropriate checks.

                Report all failures with evidence.

                End with exactly one line:
                VERDICT: PASS
                or
                VERDICT: FAIL
                """
            )

            security = self.execute_agent(
                "security",
                """
                Perform an independent defensive security review.

                Report confirmed problems.

                End with exactly one line:
                VERDICT: PASS
                or
                VERDICT: FAIL
                """
            )

            review = self.execute_agent(
                "reviewer",
                """
                Independently review the application.

                Identify important code quality and
                architectural problems.

                End with exactly one line:
                VERDICT: PASS
                or
                VERDICT: FAIL
                """
            )

            results = {
                "tests": self.verdict(qa),
                "security": self.verdict(security),
                "review": self.verdict(review)
            }

            # Build is checked independently.
            # The actual build result is obtained from the
            # development commands, not from an agent claim.
            build_result = self.run_build_check()

            results["build"] = build_result

            # All four gates must pass.
            required = {
                "build",
                "tests",
                "security",
                "review"
            }

            missing = required - set(results)

            failed = [
                name
                for name, status in results.items()
                if status != "passed"
            ]

            if not missing and not failed:

                print("\nALL QUALITY GATES PASSED.")
                return True

            findings = (
                f"Verification attempt {attempt}\n\n"
                f"QA:\n{qa}\n\n"
                f"SECURITY:\n{security}\n\n"
                f"CODE REVIEW:\n{review}\n\n"
                f"FAILED CHECKS: {failed}\n\n"
                f"BUILD: {build_result}"
            )

            if attempt == max_attempts:
                raise RuntimeError(
                    "Verification failed after maximum retries. "
                    "See the agent reports for details."
                )

            print("\nCORRECTIONS REQUIRED.")

            for name in ("frontend", "backend", "database", "mobile"):

                self.execute_agent(
                    name,
                    f"""
                    Correct the problems relevant to your
                    area of responsibility.

                    Do not blindly rewrite working code.

                    Review the findings:

                    {findings}

                    Run relevant checks after your changes.
                    """
                )

        return False

    @staticmethod
    def verdict(report):

        lines = report.strip().splitlines()

        if not lines:
            return "failed"

        final_line = lines[-1].strip().upper()

        if final_line == "VERDICT: PASS":
            return "passed"

        return "failed"

    def run_build_check(self):

        package = self.workspace / "package.json"

        if not package.exists():
            # For a non-Node project, build verification
            # must be performed by its own project-specific
            # build configuration.
            return "failed"

        from tools.powershell import PowerShell

        terminal = PowerShell(self.workspace)

        output = terminal.run("npm run build")

        if "Exit code: 0" in output:
            return "passed"

        return "failed"