#!/usr/bin/env python3
"""
Test script to verify all imports work correctly
"""

import sys
import os

print("=" * 70)
print("IMPORT VALIDATION TEST")
print("=" * 70)
print()

# Add current directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
print(f"Current directory: {current_dir}")
print(f"Python path: {sys.path[0]}")
print()

# Test 1: Import TaskNode
print("Test 1: Importing TaskNode...")
try:
    from src.task_node import TaskNode
    print("✓ TaskNode imported successfully")
except Exception as e:
    print(f"✗ TaskNode import failed: {e}")
    sys.exit(1)

print()

# Test 2: Import TodoList
print("Test 2: Importing TodoList...")
try:
    from src.todo_list import TodoList
    print("✓ TodoList imported successfully")
except Exception as e:
    print(f"✗ TodoList import failed: {e}")
    sys.exit(1)

print()

# Test 3: Create instances
print("Test 3: Creating instances...")
try:
    node = TaskNode(1, "Test Task")
    print(f"✓ TaskNode instance created: {node}")
    
    todo_list = TodoList()
    print(f"✓ TodoList instance created")
except Exception as e:
    print(f"✗ Instance creation failed: {e}")
    sys.exit(1)

print()

# Test 4: Import GUI
print("Test 4: Importing TodoGUI...")
try:
    from src.gui_interface import TodoGUI
    print("✓ TodoGUI imported successfully")
except Exception as e:
    print(f"✗ TodoGUI import failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print()
print("=" * 70)
print("✓ ALL TESTS PASSED - Application is ready to run!")
print("=" * 70)
print()
print("To start the application, run: python run.py")
