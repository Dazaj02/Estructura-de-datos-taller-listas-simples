"""
Module: run.py
Description: Main unified entry point - Launches the GUI directly
Combines main and launcher functionality for a simplified, direct GUI experience

Features:
  - Launches GRAPHICAL INTERFACE (GUI) immediately
  - Modern, visual interface with buttons and pop-ups
  - Complete task management system
  - Professional styling and UX

Author: David
Date: March 19, 2026
"""

import tkinter as tk
from src.gui_interface import TodoGUI


def main():
    """
    Main entry point - Initializes and launches the GUI application.
    No menu selection, goes directly to the graphical interface.
    """
    root = tk.Tk()
    app = TodoGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
