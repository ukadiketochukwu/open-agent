from agents import (
    product,
    architect,
    design,
    frontend,
    backend,
    mobile,
    database,
    qa,
    security,
    reviewer,
    devops
)


AGENTS = {
    "product": product,
    "architect": architect,
    "design": design,
    "frontend": frontend,
    "backend": backend,
    "mobile": mobile,
    "database": database,
    "qa": qa,
    "security": security,
    "reviewer": reviewer,
    "devops": devops
}


class AgentFactory:

    def __init__(self, workspace):
        self.workspace = workspace

    def create(self, name):

        if name not in AGENTS:
            raise ValueError(
                f"Unknown agent: {name}"
            )

        return AGENTS[name].create(self.workspace)

    def available_agents(self):
        return list(AGENTS.keys())