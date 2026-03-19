"""
Module: main.py
Description: Interactive CLI frontend for the To-Do List application.
Provides a command line interface to interact with the task list.

Available operations:
  1. Add task
  2. View all tasks
  3. Complete task
  4. Update task
  5. Delete task
  6. Move task
  7. Exit

Author: David
Date: March 19, 2026
"""

from src.todo_list import TodoList


class TodoApp:
    """
    Interactive To-Do List application with CLI interface.
    Manages user interaction with the task list.
    """
    
    def __init__(self):
        """Initializes the application with an empty list."""
        self.todo_list = TodoList()
        self.running = True
    
    def clear_screen(self):
        """Clears the console screen."""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Prints the application header."""
        print("\n" + "=" * 60)
        print("          TO-DO LIST - SINGLY LINKED LIST")
        print("=" * 60)
    
    def print_main_menu(self):
        """Prints the main menu."""
        self.print_header()
        print("\n[MAIN MENU]")
        print(f"Total tasks: {self.todo_list.get_task_count()}\n")
        print("1. Add task")
        print("2. View all tasks")
        print("3. Complete task")
        print("4. Update task")
        print("5. Delete task")
        print("6. Move task to another position")
        print("7. Exit")
        print("-" * 60)
    
    def add_task(self):
        """Option: Add a new task."""
        self.clear_screen()
        self.print_header()
        print("\n[ADD TASK]")
        
        title = input("Enter task title: ").strip()
        if not title:
            print("❌ Title cannot be empty.")
            input("Press Enter to continue...")
            return
        
        description = input("Enter description (optional): ").strip()
        
        node = self.todo_list.add_task(title, description)
        print(f"\n✓ Task added successfully")
        print(f"   ID: {node.task_id}")
        print(f"   {node}")
        input("\nPress Enter to continue...")
    
    def view_all_tasks(self):
        """Option: View all tasks."""
        self.clear_screen()
        self.print_header()
        print("\n[ALL TASKS]")
        print("-" * 60)
        
        if self.todo_list.is_empty():
            print("The list is empty. No tasks to display.")
        else:
            tasks = self.todo_list.display_all_tasks()
            for idx, task in enumerate(tasks, 1):
                print(f"{idx}. {task}")
        
        print("-" * 60)
        input("Press Enter to continue...")
    
    def mark_task_completed(self):
        """Option: Mark task as completed."""
        self.clear_screen()
        self.print_header()
        print("\n[COMPLETE TASK]")
        
        if self.todo_list.is_empty():
            print("❌ The list is empty.")
            input("Press Enter to continue...")
            return
        
        self.view_all_tasks()
        
        self.clear_screen()
        self.print_header()
        print("\n[COMPLETE TASK]")
        
        try:
            task_id = int(input("Enter task ID to complete: "))
            
            if self.todo_list.mark_task_completed(task_id):
                print(f"✓ Task {task_id} marked as completed.")
            else:
                print(f"❌ Task with ID {task_id} not found.")
        except ValueError:
            print("❌ Please enter a valid number.")
        
        input("\nPress Enter to continue...")
    
    def update_task(self):
        """Option: Update task data."""
        self.clear_screen()
        self.print_header()
        print("\n[UPDATE TASK]")
        
        if self.todo_list.is_empty():
            print("❌ The list is empty.")
            input("Press Enter to continue...")
            return
        
        self.view_all_tasks()
        
        self.clear_screen()
        self.print_header()
        print("\n[UPDATE TASK]")
        
        try:
            task_id = int(input("Enter task ID to update: "))
            
            node = self.todo_list.find_task_by_id(task_id)
            if node is None:
                print(f"❌ Task with ID {task_id} not found.")
            else:
                print(f"Current task: {node}")
                
                new_title = input("New title (press Enter to skip): ").strip()
                new_description = input("New description (press Enter to skip): ").strip()
                
                self.todo_list.update_task(
                    task_id,
                    new_title if new_title else None,
                    new_description if new_description else None
                )
                print("✓ Task updated successfully.")
        except ValueError:
            print("❌ Please enter a valid number.")
        
        input("\nPress Enter to continue...")
    
    def delete_task(self):
        """Option: Delete a task."""
        self.clear_screen()
        self.print_header()
        print("\n[DELETE TASK]")
        
        if self.todo_list.is_empty():
            print("❌ The list is empty.")
            input("Press Enter to continue...")
            return
        
        self.view_all_tasks()
        
        self.clear_screen()
        self.print_header()
        print("\n[DELETE TASK]")
        
        try:
            task_id = int(input("Enter task ID to delete: "))
            
            confirmation = input(f"Are you sure you want to delete task {task_id}? (y/n): ").lower()
            
            if confirmation == 'y':
                if self.todo_list.delete_task(task_id):
                    print(f"✓ Task {task_id} deleted successfully.")
                else:
                    print(f"❌ Task with ID {task_id} not found.")
            else:
                print("Operation cancelled.")
        except ValueError:
            print("❌ Please enter a valid number.")
        
        input("\nPress Enter to continue...")
    
    def move_task(self):
        """Option: Move a task to another position."""
        self.clear_screen()
        self.print_header()
        print("\n[MOVE TASK]")
        
        if self.todo_list.is_empty():
            print("❌ The list is empty.")
            input("Press Enter to continue...")
            return
        
        self.view_all_tasks()
        
        self.clear_screen()
        self.print_header()
        print("\n[MOVE TASK]")
        
        try:
            task_id = int(input("Enter task ID to move: "))
            total_tasks = self.todo_list.get_task_count()
            new_position = int(input(f"Enter new position (1-{total_tasks}): "))
            
            if self.todo_list.move_task_to_position(task_id, new_position):
                print(f"✓ Task {task_id} moved to position {new_position}.")
            else:
                print(f"❌ Could not move task. Check ID and position.")
        except ValueError:
            print("❌ Please enter valid numbers.")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """
        Starts the main application loop.
        Keeps the CLI interface active until the user exits.
        """
        while self.running:
            self.clear_screen()
            self.print_main_menu()
            
            option = input("Select an option (1-7): ").strip()
            
            if option == '1':
                self.add_task()
            elif option == '2':
                self.view_all_tasks()
            elif option == '3':
                self.mark_task_completed()
            elif option == '4':
                self.update_task()
            elif option == '5':
                self.delete_task()
            elif option == '6':
                self.move_task()
            elif option == '7':
                self.clear_screen()
                print("\n" + "=" * 60)
                confirmation = input("Are you sure you want to exit? (y/n): ").lower()
                if confirmation == 'y':
                    print("Goodbye! Thank you for using To-Do List.")
                    print("=" * 60 + "\n")
                    self.running = False
                else:
                    print("Exit cancelled. Returning to main menu...")
                    input("Press Enter to continue...")
            else:
                print("❌ Invalid option. Press Enter to try again.")
                input()


def main():
    """Application entry point."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
