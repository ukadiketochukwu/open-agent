class Browser:

    def __init__(self, workspace):
        self.workspace = workspace

    def instructions(self):
        return {
            "status": "not_configured",
            "message": (
                "Browser automation will be configured "
                "with Playwright."
            )
        }