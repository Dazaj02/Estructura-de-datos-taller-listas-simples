"""
Module: todo_list.py
Description: Defines the TodoList class that manages the singly linked list of tasks.
Implements all operations: insertion, traversal, deletion, update, and reorganization.

Author: David
Date: March 19, 2026
"""

from .task_node import TaskNode


class TodoList:
    """
    Singly linked list manager for tasks.
    Maintains a reference to the first node (head) and provides methods
    to manipulate the list through manual pointer management.
    
    Attributes:
        head (TaskNode): Reference to the first node in the list
        next_task_id (int): Counter for generating unique IDs
    """
    
    def __init__(self):
        """Initializes an empty list without tasks."""
        self.head = None
        self.next_task_id = 1
    
    # ========================
    # SPEC-002: INSERTION (ADD)
    # ========================
    
    def add_task(self, title, description=""):
        """
        Adds a new task to the end of the list (SPEC-002).
        If list is empty, the new node becomes head.
        If not empty, it traverses to the tail and links it.
        
        Args:
            title (str): Task title
            description (str, optional): Task description
        
        Returns:
            TaskNode: The created node
        """
        # Create new node
        new_node = TaskNode(self.next_task_id, title, description)
        self.next_task_id += 1
        
        # If list is empty, new node becomes head
        if self.head is None:
            self.head = new_node
            return new_node
        
        # If not empty, traverse to the end and link
        current = self.head
        while current.next is not None:  # Find last node
            current = current.next
        
        # Reassign the last node's pointer to the new node
        current.next = new_node
        
        return new_node
    
    # ============================
    # SPEC-003: TRAVERSAL Y DISPLAY
    # ============================
    
    def display_all_tasks(self):
        """
        Displays all tasks by traversing from head to None (SPEC-003).
        Uses a while loop until pointer is None.
        
        Returns:
            list: List of strings with formatted task information
        """
        tasks_display = []
        current = self.head
        
        if current is None:
            return ["The list is empty. No tasks."]
        
        while current is not None:
            tasks_display.append(str(current))
            current = current.next  # Move to next node
        
        return tasks_display
    
    def get_all_tasks_data(self):
        """
        Gets all task data as dictionaries.
        
        Returns:
            list: List of dictionaries with information for each task
        """
        tasks_data = []
        current = self.head
        
        while current is not None:
            tasks_data.append(current.get_info())
            current = current.next
        
        return tasks_data
    
    def find_task_by_id(self, task_id):
        """
        Searches for a specific node by its ID.
        
        Args:
            task_id (int): ID of the task to search for
        
        Returns:
            TaskNode: The found node or None if it doesn't exist
        """
        current = self.head
        
        while current is not None:
            if current.task_id == task_id:
                return current
            current = current.next
        
        return None
    
    # =============================
    # SPEC-004: DELETION (DELETE)
    # =============================
    
    def delete_task(self, task_id):
        """
        Deletes a task by its ID using temporary variables to avoid orphaned nodes (SPEC-004).
        
        Cases:
        - If it's head: head.next becomes new head
        - If it's middle node: previous.next skips to target.next
        
        Args:
            task_id (int): ID of the task to delete
        
        Returns:
            bool: True if deleted, False if not found
        """
        # Case 1: Delete head
        if self.head is not None and self.head.task_id == task_id:
            # Use temporary variable to store reference
            temp = self.head
            self.head = self.head.next  # Head now points to next
            del temp  # Free memory
            return True
        
        # Case 2: Delete node in middle or end
        current = self.head
        previous = None
        
        while current is not None:
            if current.task_id == task_id:
                # Found node to delete
                if previous is not None:
                    # Use temporary variables for transition
                    temp = current
                    previous.next = current.next  # Skip deleted node
                    del temp  # Free memory
                return True
            
            # Move to next node
            previous = current
            current = current.next
        
        return False  # Node not found
    
    # ==============================
    # SPEC-005: UPDATE (MODIFY)
    # ==============================
    
    def update_task(self, task_id, new_title=None, new_description=None, completed=None):
        """
        Updates task data without changing its position in the list (SPEC-005).
        Only modifies payload; pointers remain intact.
        
        Args:
            task_id (int): ID of the task to update
            new_title (str, optional): New title
            new_description (str, optional): New description
            completed (bool, optional): New completion status
        
        Returns:
            bool: True if updated, False if not found
        """
        node = self.find_task_by_id(task_id)
        
        if node is None:
            return False
        
        # Update only provided fields
        if new_title is not None:
            node.title = new_title
        
        if new_description is not None:
            node.description = new_description
        
        if completed is not None:
            node.completed = completed
        
        return True
    
    def mark_task_completed(self, task_id):
        """
        Marks a task as completed.
        
        Args:
            task_id (int): Task ID
        
        Returns:
            bool: True if marked, False if doesn't exist
        """
        return self.update_task(task_id, completed=True)
    
    def mark_task_incomplete(self, task_id):
        """
        Marks a task as incomplete.
        
        Args:
            task_id (int): Task ID
        
        Returns:
            bool: True if marked, False if doesn't exist
        """
        return self.update_task(task_id, completed=False)
    
    # ==================================
    # SPEC-006: REORGANIZATION (REORDER)
    # ==================================
    
    def move_task_to_position(self, task_id, new_position):
        """
        Reorganizes a task through pointer reassignment (SPEC-006).
        Moves the node to a new position (1-indexed).
        
        Process:
        1. Find node to move
        2. Previous node bypasses target node
        3. Insert node at new position
        
        Args:
            task_id (int): ID of task to move
            new_position (int): New position (1 is start)
        
        Returns:
            bool: True if moved, False if failed
        """
        # Validate task exists
        if self.find_task_by_id(task_id) is None:
            return False
        
        # Count total nodes
        total_nodes = self._count_nodes()
        
        # Validate position
        if new_position < 1 or new_position > total_nodes:
            return False
        
        # Step 1: Find and remove node without deleting
        node_to_move = self._remove_node_reference(task_id)
        
        if node_to_move is None:
            return False
        
        # Step 2: Insert at new position
        self._insert_node_at_position(node_to_move, new_position)
        
        return True
    
    def move_task_to_front(self, task_id):
        """
        Moves a task to the beginning of the list.
        
        Args:
            task_id (int): Task ID
        
        Returns:
            bool: True if moved
        """
        return self.move_task_to_position(task_id, 1)
    
    def move_task_to_end(self, task_id):
        """
        Moves a task to the end of the list.
        
        Args:
            task_id (int): Task ID
        
        Returns:
            bool: True if moved
        """
        total_nodes = self._count_nodes()
        return self.move_task_to_position(task_id, total_nodes)
    
    # =====================
    # AUXILIARY METHODS
    # =====================
    
    def _count_nodes(self):
        """Counts the total number of nodes in the list."""
        count = 0
        current = self.head
        
        while current is not None:
            count += 1
            current = current.next
        
        return count
    
    def _remove_node_reference(self, task_id):
        """
        Removes a node from the list without deleting it, returning the reference.
        Uses temporary variables to avoid orphaned nodes.
        """
        if self.head is None:
            return None
        
        # If it's head
        if self.head.task_id == task_id:
            temp = self.head
            self.head = self.head.next
            temp.next = None  # Clean pointer
            return temp
        
        # If in middle or end
        current = self.head
        previous = None
        
        while current is not None:
            if current.task_id == task_id:
                # Use temporary variable to unlink
                temp = current
                previous.next = current.next
                temp.next = None  # Clean pointer
                return temp
            
            previous = current
            current = current.next
        
        return None
    
    def _insert_node_at_position(self, node, position):
        """
        Inserts a node at a specific position (1-indexed).
        """
        if position == 1:
            # Insert at beginning
            node.next = self.head
            self.head = node
            return
        
        # Find previous position
        current = self.head
        for _ in range(position - 2):
            current = current.next
        
        # Insert between current and current.next
        node.next = current.next
        current.next = node
    
    def is_empty(self):
        """
        Verifies if the list is empty.
        
        Returns:
            bool: True if the list has no tasks
        """
        return self.head is None
    
    def get_task_count(self):
        """
        Gets the total number of tasks.
        
        Returns:
            int: Quantity of nodes in the list
        """
        return self._count_nodes()
