from tools.powershell import PowerShell


class Testing:

    def __init__(self, workspace):
        self.terminal = PowerShell(workspace)

    def run_pytest(self):
        return self.terminal.run("pytest -q")

    def run_python_check(self, file):
        return self.terminal.run(f"python -m py_compile {file}")

    def run_npm_tests(self):
        return self.terminal.run("npm test")

    def run_build(self):
        return self.terminal.run("npm run build")