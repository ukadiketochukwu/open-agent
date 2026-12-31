import json

from openai import OpenAI

from config import API_KEY, BASE_URL, MODEL, MAX_AGENT_STEPS

from tools.filesystem import FileSystem
from tools.powershell import PowerShell


class BaseAgent:

    def __init__(
        self,
        name,
        role,
        instructions,
        workspace,
        tools=None
    ):

        self.name = name
        self.role = role
        self.instructions = instructions
        self.workspace = workspace

        self.client = OpenAI(
            base_url=BASE_URL,
            api_key=API_KEY,
            max_retries=3,
            timeout=300
        )

        self.fs = FileSystem(workspace)
        self.terminal = PowerShell(workspace)

        self.allowed_tools = tools or [
            "list_files",
            "read_file",
            "write_file",
            "run_command"
        ]

        self.functions = {
            "list_files": self.fs.list_files,
            "read_file": self.fs.read_file,
            "write_file": self.fs.write_file,
            "run_command": self.terminal.run
        }

        self.schemas = [
            {
                "type": "function",
                "function": {
                    "name": "list_files",
                    "description": "List project files.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {"type": "string"}
                        }
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "read_file",
                    "description": "Read a project file.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {"type": "string"}
                        },
                        "required": ["path"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "write_file",
                    "description": "Write a project file.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "path": {"type": "string"},
                            "content": {"type": "string"}
                        },
                        "required": ["path", "content"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "run_command",
                    "description": "Run an approved development command.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "command": {"type": "string"}
                        },
                        "required": ["command"]
                    }
                }
            }
        ]

    def run(self, task):

        messages = [
            {
                "role": "system",
                "content": (
                    f"You are {self.name}, acting as {self.role}.\n\n"
                    f"{self.instructions}\n\n"
                    f"Workspace: {self.workspace}\n\n"
                    "Read existing files before changing them. "
                    "Do not overwrite unrelated work. "
                    "Use your tools to perform the task. "
                    "Verify your work before reporting completion. "
                    "Never claim a test passed unless you actually ran it "
                    "and received a successful result. "
                    "Do not access files outside your workspace. "
                    "Finish with a concise handoff report."
                )
            },
            {
                "role": "user",
                "content": task
            }
        ]

        schemas = [
            schema
            for schema in self.schemas
            if schema["function"]["name"] in self.allowed_tools
        ]

        for step in range(MAX_AGENT_STEPS):

            response = self.client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=schemas if schemas else None,
                max_tokens=8192
            )

            message = response.choices[0].message

            reply = {
                "role": "assistant",
                "content": message.content or ""
            }

            calls = message.tool_calls or []

            if calls:
                reply["tool_calls"] = [
                    call.model_dump()
                    for call in calls
                ]

            messages.append(reply)

            if not calls:
                return message.content or "Agent returned no report."

            for call in calls:

                name = call.function.name

                try:
                    if name not in self.allowed_tools:
                        raise PermissionError(
                            f"Tool not allowed: {name}"
                        )

                    arguments = json.loads(
                        call.function.arguments
                    )

                    result = self.functions[name](
                        **arguments
                    )

                except Exception as error:
                    result = f"Tool error: {error}"

                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(result)
                })

        return "Agent stopped: maximum steps reached."