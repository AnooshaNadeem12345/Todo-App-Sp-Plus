"""
Data models for the Todo Console Application.
"""

from dataclasses import dataclass
from typing import Optional, List


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - ID: Unique identifier (integer)
    - Title: Required text describing the task
    - Description: Optional text with additional details
    - Status: Boolean indicating whether the task is complete (true) or incomplete (false)
    - Due Date: Optional datetime in YYYY-MM-DD HH:MM format
    - Priority: Enum value (High/Medium/Low) indicating task importance
    - Tags: List of optional string tags for categorization
    - Recurrence Pattern: Optional pattern (daily/weekly/monthly) for recurring tasks
    - Last Generated: Date when the last recurring instance was generated
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    due_date: Optional[str] = None  # Format: "YYYY-MM-DD HH:MM"
    priority: str = "Medium"  # Values: "High", "Medium", "Low"
    tags: List[str] = None  # List of tags for categorization
    recurrence_pattern: Optional[str] = None  # Values: "daily", "weekly", "monthly"
    last_generated: Optional[str] = None  # Format: "YYYY-MM-DD"

    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError(f"Priority must be one of 'High', 'Medium', 'Low', got '{self.priority}'")
        if self.recurrence_pattern and self.recurrence_pattern not in ["daily", "weekly", "monthly"]:
            raise ValueError(f"Recurrence pattern must be one of 'daily', 'weekly', 'monthly', got '{self.recurrence_pattern}'")