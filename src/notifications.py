"""
Notification module for the Todo Console Application.
Implements browser/system notifications for upcoming and overdue tasks.
"""

import webbrowser
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .models import Task


def send_notification(task: 'Task', notification_type: str = "reminder") -> bool:
    """
    Send a browser notification for a task.
    
    Args:
        task: The task to notify about
        notification_type: The type of notification ("reminder", "overdue", "upcoming")
        
    Returns:
        True if notification was sent successfully, False otherwise
    """
    try:
        # Create a simple HTML page for the notification
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Task Notification</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    padding: 20px;
                    background-color: #f0f0f0;
                }}
                .notification {{
                    background-color: white;
                    border-radius: 8px;
                    padding: 20px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    max-width: 400px;
                    margin: 0 auto;
                }}
                .title {{
                    font-size: 1.2em;
                    font-weight: bold;
                    color: #333;
                    margin-bottom: 10px;
                }}
                .description {{
                    color: #666;
                    margin-bottom: 10px;
                }}
                .type {{
                    font-style: italic;
                    color: #888;
                }}
            </style>
        </head>
        <body>
            <div class="notification">
                <div class="title">{task.title}</div>
                <div class="description">{task.description or 'No description'}</div>
                <div class="type">Type: {notification_type}</div>
                <div class="due">Due: {task.due_date or 'No due date'}</div>
            </div>
        </body>
        </html>
        """
        
        # Write the HTML to a temporary file
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.html') as f:
            f.write(html_content)
            temp_path = f.name
        
        # Open the HTML file in the default browser
        webbrowser.open('file://' + os.path.abspath(temp_path))
        
        return True
    except Exception as e:
        print(f"Failed to send notification: {e}")
        return False


def check_and_notify_overdue_tasks(tasks: list['Task']) -> list['Task']:
    """
    Check for overdue tasks and send notifications.
    
    Args:
        tasks: List of tasks to check
        
    Returns:
        List of overdue tasks that were notified
    """
    from datetime import datetime
    
    overdue_tasks = []
    current_datetime = datetime.now()
    
    for task in tasks:
        if task.due_date and not task.completed:
            try:
                # Parse the due date string (format: "YYYY-MM-DD HH:MM")
                due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                
                # Check if the task is overdue
                if due_datetime < current_datetime:
                    overdue_tasks.append(task)
                    
                    # Send notification for overdue task
                    send_notification(task, "overdue")
            except ValueError:
                # If date format is invalid, skip this task
                continue
    
    return overdue_tasks