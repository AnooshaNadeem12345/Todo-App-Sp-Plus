"""
Utility functions for the Todo Console Application.
"""

from datetime import datetime
from typing import Optional


def validate_date_format(date_str: str) -> bool:
    """
    Validate that a date string is in the correct format (YYYY-MM-DD).
    
    Args:
        date_str: Date string to validate
        
    Returns:
        True if the date format is valid, False otherwise
    """
    if not date_str:
        return True  # Allow empty dates
    
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_date_in_past(date_str: str) -> bool:
    """
    Check if a date string represents a date in the past.
    
    Args:
        date_str: Date string in YYYY-MM-DD format
        
    Returns:
        True if the date is in the past, False otherwise
    """
    if not date_str:
        return False
    
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        today = datetime.now().date()
        return date_obj.date() < today
    except ValueError:
        return False  # Invalid date is not considered past