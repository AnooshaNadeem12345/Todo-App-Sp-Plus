"""
Data models for the Todo Console Application.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - ID: Unique identifier (integer)
    - Title: Required text describing the task
    - Description: Optional text with additional details
    - Status: Boolean indicating whether the task is complete (true) or incomplete (false)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False