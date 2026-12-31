import json
from pathlib import Path
from datetime import datetime, timezone


class Memory:

    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def path(self, project):
        return self.directory / f"{project}.json"

    def load(self, project):

        file = self.path(project)

        if not file.exists():
            return {"history": [], "decisions": []}

        try:
            return json.loads(file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {"history": [], "decisions": []}

    def save(self, project, category, content):

        data = self.load(project)

        data.setdefault(category, []).append({
            "content": content,
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        })

        self.path(project).write_text(
            json.dumps(data, indent=2),
            encoding="utf-8"
        )

    def get_context(self, project):

        data = self.load(project)

        return json.dumps(
            data,
            indent=2
        )[-12000:]