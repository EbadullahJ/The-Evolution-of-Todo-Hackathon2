"""
This module defines the TodoManager class for managing tasks.
"""

from task import Task

class TodoManager:
    """
    Manages a collection of tasks.
    """
    def __init__(self):
        """
        Initializes the TodoManager with an empty list of tasks
        and sets the initial task ID counter.
        """
        self.tasks = []
        self._next_id = 1

    def add_task(self, title: str, description: str):
        """
        Adds a new task to the list.

        Args:
            title (str): The title of the task.
            description (str): The description of the task.

        Returns:
            Task: The newly created task object.
        """
        if not title:
            raise ValueError("Title cannot be empty.")
        task = Task(id=self._next_id, title=title, description=description)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int):
        """
        Retrieves a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve.

        Returns:
            Task or None: The task object if found, otherwise None.
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int):
        """
        Deletes a task by its ID.

        Args:
            task_id (int): The ID of the task to delete.

        Returns:
            bool: True if the task was deleted, False otherwise.
        """
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def update_task(self, task_id: int, title: str = None, description: str = None):
        """
        Updates a task's title and/or description.

        Args:
            task_id (int): The ID of the task to update.
            title (str, optional): The new title. Defaults to None.
            description (str, optional): The new description. Defaults to None.

        Returns:
            Task or None: The updated task object if found, otherwise None.
        """
        task = self.get_task(task_id)
        if task:
            if title:
                task.title = title
            if description is not None:
                task.description = description
            return task
        return None

    def list_tasks(self):
        """
        Returns the list of all tasks.

        Returns:
            list[Task]: A list of all task objects.
        """
        return self.tasks

    def mark_complete(self, task_id: int):
        """
        Marks a task as complete.

        Args:
            task_id (int): The ID of the task.

        Returns:
            Task or None: The updated task object if found, otherwise None.
        """
        task = self.get_task(task_id)
        if task:
            task.completed = True
            return task
        return None

    def mark_incomplete(self, task_id: int):
        """
        Marks a task as incomplete.

        Args:
            task_id (int): The ID of the task.

        Returns:
            Task or None: The updated task object if found, otherwise None.
        """
        task = self.get_task(task_id)
        if task:
            task.completed = False
            return task
        return None
