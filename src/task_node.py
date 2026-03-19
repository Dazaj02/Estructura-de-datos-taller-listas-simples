"""
Module: task_node.py
Description: Defines the TaskNode class that represents each node in the singly linked list.
Each node contains:
  - id: Unique task identifier
  - title: Task name/title
  - description: Task description
  - completed: Completion status
  - next: Reference to the next node (pointer)

Author: David
Date: March 19, 2026
"""


class TaskNode:
    """
    Class representing a node in the singly linked list.
    Each node stores task data and a pointer to the next node.
    
    Attributes:
        task_id (int): Unique identifier for the task
        title (str): Task title
        description (str): Detailed task description
        completed (bool): Completion status (False by default)
        next (TaskNode): Reference to the next node (None upon creation)
    """
    
    def __init__(self, task_id, title, description=""):
        """
        Initializes a new task node.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title or name of the task
            description (str, optional): Additional task description
        """
        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = False
        self.next = None  # Initially points to no node
    
    def __str__(self):
        """
        String representation of the node for visualization.
        
        Returns:
            str: Formatted node information
        """
        status = "[✓]" if self.completed else "[ ]"
        return f"{status} ID:{self.task_id} | {self.title} | {self.description}"
    
    def get_info(self):
        """
        Gets complete node information.
        
        Returns:
            dict: Dictionary with all node attributes
        """
        return {
            'task_id': self.task_id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }
