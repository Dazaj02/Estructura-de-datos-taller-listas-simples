"""
Module: gui_interface.py
Description: Graphical User Interface (GUI) for the To-Do List application
Uses tkinter - Python standard library, NO external dependencies

Features:
  - Modern visual interface
  - Complete task management
  - Pop-up windows for input
  - Visual list with scrollbar
  - Intuitive buttons

Author: David
Date: March 19, 2026
"""

import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext
from .todo_list import TodoList


class TodoGUI:
    """
    Graphical interface for To-Do List application using tkinter.
    Provides a complete visual interface without external libraries.
    """
    
    def __init__(self, root):
        """Initializes the graphical interface."""
        self.root = root
        self.root.title("TO-DO LIST - Singly Linked List")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f0f0")
        
        # Create TodoList instance
        self.todo_list = TodoList()
        
        # Configure styles
        self.bg_color = "#f0f0f0"
        self.header_color = "#2c3e50"
        self.button_color = "#3498db"
        self.button_hover = "#2980b9"
        self.text_color = "#ffffff"
        
        # Create interface
        self.create_widgets()
    
    def create_widgets(self):
        """Creates all interface widgets."""
        
        # ===== HEADER =====
        header_frame = tk.Frame(self.root, bg=self.header_color, height=80)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="TO-DO LIST",
            font=("Arial", 24, "bold"),
            bg=self.header_color,
            fg=self.text_color
        )
        title_label.pack(pady=10)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Task Manager - Singly Linked List",
            font=("Arial", 10),
            bg=self.header_color,
            fg="#ecf0f1"
        )
        subtitle_label.pack()
        
        # ===== STATISTICS =====
        stats_frame = tk.Frame(self.root, bg="#ecf0f1")
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Total: 0 | Completed: 0 | Pending: 0",
            font=("Arial", 10),
            bg="#ecf0f1"
        )
        self.stats_label.pack()
        
        # ===== LIST AREA =====
        list_frame = tk.Frame(self.root, bg="white")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        list_label = tk.Label(
            list_frame,
            text="📋 Tasks:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg=self.header_color
        )
        list_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Listbox with scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Arial", 10),
            bg="white",
            fg="#2c3e50",
            highlightthickness=0,
            height=15
        )
        self.task_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.config(command=self.task_listbox.yview)
        
        self.task_listbox.bind("<Double-Button-1>", self.on_task_double_click)
        
        # ===== ACTION BUTTONS =====
        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.add_button = self.create_button(button_frame, "➕ Add", self.add_task, 0)
        self.view_button = self.create_button(button_frame, "👁️ View", self.refresh_tasks, 1)
        self.complete_button = self.create_button(button_frame, "✓ Complete", self.mark_task, 2)
        self.update_button = self.create_button(button_frame, "✏️ Update", self.update_task, 3)
        self.delete_button = self.create_button(button_frame, "🗑️ Delete", self.delete_task, 4)
        self.move_button = self.create_button(button_frame, "↕️ Move", self.move_task, 5)
        
        # ===== EXIT BUTTON =====
        exit_button = tk.Button(
            button_frame,
            text="❌ Exit",
            font=("Arial", 10, "bold"),
            bg="#e74c3c",
            fg=self.text_color,
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.exit_application,
            relief=tk.FLAT
        )
        exit_button.grid(row=0, column=6, padx=5)
        
        # Load initial tasks
        self.refresh_tasks()
    
    def create_button(self, parent, text, command, column):
        """Creates a styled button."""
        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            bg=self.button_color,
            fg=self.text_color,
            padx=12,
            pady=8,
            cursor="hand2",
            command=command,
            relief=tk.FLAT
        )
        button.grid(row=0, column=column, padx=5)
        return button
    
    def refresh_tasks(self):
        """Updates the visual list of tasks."""
        self.task_listbox.delete(0, tk.END)
        
        tasks = self.todo_list.display_all_tasks()
        
        if self.todo_list.is_empty():
            self.task_listbox.insert(tk.END, "📭 No tasks. Add one!")
        else:
            for idx, task in enumerate(tasks, 1):
                self.task_listbox.insert(tk.END, f"{idx}. {task}")
        
        self.update_statistics()
    
    def update_statistics(self):
        """Updates the displayed statistics."""
        total = self.todo_list.get_task_count()
        completed = sum(
            1 for task in self.todo_list.get_all_tasks_data()
            if task['completed']
        )
        pending = total - completed
        
        self.stats_label.config(
            text=f"Total: {total} | ✓ Completed: {completed} | ⏳ Pending: {pending}"
        )
    
    def add_task(self):
        """Option: Add a new task."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Task")
        dialog.geometry("400x200")
        dialog.configure(bg="#f0f0f0")
        
        # Title
        tk.Label(
            dialog,
            text="Task title:",
            font=("Arial", 10, "bold"),
            bg="#f0f0f0"
        ).pack(anchor="w", padx=20, pady=(20, 5))
        
        title_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        title_entry.pack(padx=20, pady=5)
        title_entry.focus()
        
        # Description
        tk.Label(
            dialog,
            text="Description (optional):",
            font=("Arial", 10, "bold"),
            bg="#f0f0f0"
        ).pack(anchor="w", padx=20, pady=(10, 5))
        
        desc_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        desc_entry.pack(padx=20, pady=5)
        
        # Buttons
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        def save():
            title = title_entry.get().strip()
            desc = desc_entry.get().strip()
            
            if not title:
                messagebox.showerror("Error", "Title cannot be empty")
                return
            
            self.todo_list.add_task(title, desc)
            messagebox.showinfo("Success", "✓ Task added successfully")
            self.refresh_tasks()
            dialog.destroy()
        
        tk.Button(
            button_frame,
            text="Save",
            font=("Arial", 10, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=8,
            command=save,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 10, "bold"),
            bg="#95a5a6",
            fg="white",
            padx=20,
            pady=8,
            command=dialog.destroy,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
    
    def mark_task(self):
        """Marks a task as completed."""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("Warning", "Select a task first")
            return
        
        tasks_data = self.todo_list.get_all_tasks_data()
        if not tasks_data:
            return
        
        selected_task = tasks_data[selection[0]]
        task_id = selected_task['task_id']
        
        if selected_task['completed']:
            self.todo_list.mark_task_incomplete(task_id)
            messagebox.showinfo("Success", "✓ Task marked as NOT completed")
        else:
            self.todo_list.mark_task_completed(task_id)
            messagebox.showinfo("Success", "✓ Task marked as completed")
        
        self.refresh_tasks()
    
    def update_task(self):
        """Updates a task."""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("Warning", "Select a task first")
            return
        
        tasks_data = self.todo_list.get_all_tasks_data()
        if not tasks_data:
            return
        
        selected_task = tasks_data[selection[0]]
        task_id = selected_task['task_id']
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Update Task")
        dialog.geometry("400x250")
        dialog.configure(bg="#f0f0f0")
        
        # Show current data
        info_text = f"ID: {selected_task['task_id']}\nTitle: {selected_task['title']}\nDescription: {selected_task['description']}"
        tk.Label(
            dialog,
            text=info_text,
            font=("Arial", 9),
            bg="#ecf0f1",
            justify=tk.LEFT
        ).pack(padx=20, pady=(15, 10), fill=tk.X)
        
        # New title
        tk.Label(
            dialog,
            text="New title:",
            font=("Arial", 10, "bold"),
            bg="#f0f0f0"
        ).pack(anchor="w", padx=20, pady=(10, 5))
        
        title_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        title_entry.pack(padx=20, pady=5)
        title_entry.insert(0, selected_task['title'])
        
        # New description
        tk.Label(
            dialog,
            text="New description:",
            font=("Arial", 10, "bold"),
            bg="#f0f0f0"
        ).pack(anchor="w", padx=20, pady=(10, 5))
        
        desc_entry = tk.Entry(dialog, font=("Arial", 10), width=40)
        desc_entry.pack(padx=20, pady=5)
        desc_entry.insert(0, selected_task['description'])
        
        # Buttons
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=15)
        
        def save():
            new_title = title_entry.get().strip()
            new_desc = desc_entry.get().strip()
            
            if not new_title:
                messagebox.showerror("Error", "Title cannot be empty")
                return
            
            self.todo_list.update_task(
                task_id,
                new_title=new_title,
                new_description=new_desc
            )
            messagebox.showinfo("Success", "✓ Task updated successfully")
            self.refresh_tasks()
            dialog.destroy()
        
        tk.Button(
            button_frame,
            text="Save",
            font=("Arial", 10, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=8,
            command=save,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 10, "bold"),
            bg="#95a5a6",
            fg="white",
            padx=20,
            pady=8,
            command=dialog.destroy,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
    
    def delete_task(self):
        """Deletes a task."""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("Warning", "Select a task first")
            return
        
        tasks_data = self.todo_list.get_all_tasks_data()
        if not tasks_data:
            return
        
        selected_task = tasks_data[selection[0]]
        
        response = messagebox.askyesno(
            "Confirm deletion",
            f"Are you sure you want to delete:\n\n'{selected_task['title']}'?"
        )
        
        if response:
            self.todo_list.delete_task(selected_task['task_id'])
            messagebox.showinfo("Success", "✓ Task deleted successfully")
            self.refresh_tasks()
    
    def move_task(self):
        """Moves a task to another position."""
        selection = self.task_listbox.curselection()
        
        if not selection:
            messagebox.showwarning("Warning", "Select a task first")
            return
        
        tasks_data = self.todo_list.get_all_tasks_data()
        if not tasks_data:
            return
        
        total = len(tasks_data)
        selected_task = tasks_data[selection[0]]
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Move Task")
        dialog.geometry("350x200")
        dialog.configure(bg="#f0f0f0")
        
        tk.Label(
            dialog,
            text=f"Task: {selected_task['title']}",
            font=("Arial", 10, "bold"),
            bg="#f0f0f0"
        ).pack(pady=(20, 10))
        
        tk.Label(
            dialog,
            text=f"New position (1-{total}):",
            font=("Arial", 10),
            bg="#f0f0f0"
        ).pack(pady=5)
        
        var = tk.StringVar()
        spinbox = tk.Spinbox(
            dialog,
            from_=1,
            to=total,
            textvariable=var,
            font=("Arial", 10),
            width=10
        )
        spinbox.pack(pady=10)
        spinbox.delete(0, tk.END)
        spinbox.insert(0, selection[0] + 1)
        
        button_frame = tk.Frame(dialog, bg="#f0f0f0")
        button_frame.pack(pady=20)
        
        def move():
            try:
                new_pos = int(var.get())
                if not (1 <= new_pos <= total):
                    messagebox.showerror("Error", f"Enter a number between 1 and {total}")
                    return
                
                self.todo_list.move_task_to_position(selected_task['task_id'], new_pos)
                messagebox.showinfo("Success", "✓ Task moved successfully")
                self.refresh_tasks()
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Enter a valid number")
        
        tk.Button(
            button_frame,
            text="Move",
            font=("Arial", 10, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=8,
            command=move,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Cancel",
            font=("Arial", 10, "bold"),
            bg="#95a5a6",
            fg="white",
            padx=20,
            pady=8,
            command=dialog.destroy,
            relief=tk.FLAT
        ).pack(side=tk.LEFT, padx=5)
    
    def on_task_double_click(self, event):
        """When double-clicking a task."""
        selection = self.task_listbox.curselection()
        if selection:
            self.mark_task()
    
    def exit_application(self):
        """Exits the application safely."""
        response = messagebox.askyesno(
            "Exit Application",
            "Are you sure you want to exit?"
        )
        if response:
            self.root.quit()


def main():
    """GUI entry point."""
    root = tk.Tk()
    app = TodoGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
