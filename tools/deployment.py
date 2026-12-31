class Deployment:

    def __init__(self, workspace):
        self.workspace = workspace

    def check_configuration(self):

        import shutil

        return {
            "git": shutil.which("git") is not None,
            "node": shutil.which("node") is not None,
            "npm": shutil.which("npm") is not None,
            "python": shutil.which("python") is not None,
            "deployment": "Awaiting provider configuration"
        }