class WorkflowEngine:

    STAGES = [
        "product",
        "architect",
        "design",
        "database",
        "frontend",
        "backend",
        "mobile",
        "integration",
        "qa",
        "security",
        "reviewer",
        "devops"
    ]

    def __init__(self):
        self.completed = []

    def next_stage(self):

        for stage in self.STAGES:
            if stage not in self.completed:
                return stage

        return None

    def complete(self, stage):

        if stage not in self.STAGES:
            raise ValueError(f"Unknown stage: {stage}")

        if stage not in self.completed:
            self.completed.append(stage)

    def status(self):

        return {
            "completed": self.completed,
            "remaining": [
                stage
                for stage in self.STAGES
                if stage not in self.completed
            ]
        }