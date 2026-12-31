import subprocess
import shlex
import re


ALLOWED_COMMANDS = {
    "python",
    "pip",
    "pytest",
    "node",
    "npm",
    "npx",
    "git",
    "tsc",
    "ruff",
}


class PowerShell:

    def __init__(self, workspace):
        self.workspace = workspace

    def run(self, command):

        parts = shlex.split(command, posix=False)

        if not parts:
            return "Empty command."

        executable = parts[0].strip('"').lower()

        if executable not in ALLOWED_COMMANDS:
            return f"Command not permitted: {executable}"

        if re.search(
            r"(\||&&|;|>|<|\$\(|`)",
            command
        ):
            return "Command chaining and shell operators are disabled."

        result = subprocess.run(
            parts,
            cwd=self.workspace,
            capture_output=True,
            text=True,
            timeout=300,
            shell=False
        )

        return (
            f"Exit code: {result.returncode}\n"
            f"STDOUT:\n{result.stdout[-10000:]}\n"
            f"STDERR:\n{result.stderr[-10000:]}"
        )