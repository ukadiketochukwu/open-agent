import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent

API_KEY = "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"

BASE_URL = "https://integrate.api.nvidia.com/v1"

MODEL = os.getenv(
    "NVIDIA_MODEL",
    "nvidia/nemotron-3.5-super-vl-120b-a12b"
)

MAX_AGENT_STEPS = 30
MAX_RETRIES = 3

PROJECTS_DIR = ROOT / "projects"
MEMORY_DIR = ROOT / "memory"
LOGS_DIR = ROOT / "logs"

for directory in (
    PROJECTS_DIR,
    MEMORY_DIR,
    LOGS_DIR
):
    directory.mkdir(parents=True, exist_ok=True)