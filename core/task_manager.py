from uuid import uuid4
from datetime import datetime, timezone


class TaskManager:

    def __init__(self):
        self.tasks = {}

    def create(self, agent, description):

        task_id = str(uuid4())

        self.tasks[task_id] = {
            "id": task_id,
            "agent": agent,
            "description": description,
            "status": "pending",
            "created": datetime.now(
                timezone.utc
            ).isoformat(),
            "result": None
        }

        return task_id

    def update(self, task_id, status, result=None):

        if task_id not in self.tasks:
            raise KeyError(task_id)

        self.tasks[task_id]["status"] = status
        self.tasks[task_id]["result"] = result

    def get(self, task_id):
        return self.tasks.get(task_id)

    def all(self):
        return list(self.tasks.values())