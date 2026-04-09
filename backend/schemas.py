"""Input validation — keeps invalid data out of the system."""
from dataclasses import dataclass
from typing import Tuple, Optional

VALID_PRIORITIES = {"low", "medium", "high"}


@dataclass
class CreateTaskInput:
    title: str
    priority: str = "medium"


def validate_create_task(data: dict) -> Tuple[Optional[CreateTaskInput], Optional[str]]:
    if not isinstance(data, dict):
        return None, "Request body must be JSON"

    title = data.get("title", "")
    if not isinstance(title, str) or not title.strip():
        return None, "title must be a non-empty string"
    if len(title.strip()) > 200:
        return None, "title must be 200 characters or fewer"

    priority = data.get("priority", "medium")
    if priority not in VALID_PRIORITIES:
        return None, f"priority must be one of: {', '.join(sorted(VALID_PRIORITIES))}"

    return CreateTaskInput(title=title.strip(), priority=priority), None