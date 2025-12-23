"""
This module defines the Task class.
"""

class Task:
    """
    Represents a single task in the to-do list.

    Attributes:
        id (int): A unique identifier for the task.
        title (str): The title of the task.
        description (str): A detailed description of the task.
        completed (bool): The completion status of the task.
    """
    def __init__(self, id: int, title: str, description: str, completed: bool = False):
        """
        Initializes a new Task object.

        Args:
            id (int): The unique ID for the task.
            title (str): The title of the task.
            description (str): The description of the task.
            completed (bool, optional): The status of the task. Defaults to False.
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        """
        Returns a string representation of the task.
        """
        status = "[x]" if self.completed else "[ ]"
        return f"{status} ID: {self.id}\n    Title: {self.title}\n    Description: {self.description}"
