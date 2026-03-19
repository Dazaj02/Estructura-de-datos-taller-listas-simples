"""
Module: launcher.py
Description: Interface selector - choose between CLI or GUI
Provides an initial menu to select how to use the application

Author: David
Date: March 19, 2026
"""

import sys
import os


def clear_screen():
    """Clears the screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def show_menu():
    """Displays the interface selection menu."""
    clear_screen()
    
    print("\n" + "="*70)
    print(" " * 15 + "TO-DO LIST - INTERFACE SELECTOR")
    print("="*70)
    print("\nWhich interface would you like to use?\n")
    print("1. 🖥️  GRAPHICAL INTERFACE (GUI) - Modern and Visual")
    print("   └─ Buttons, pop-up windows, visual list")
    print("   └─ Recommended for general use")
    print()
    print("2. 💻 COMMAND LINE INTERFACE (CLI) - Classic")
    print("   └─ Text menu, interactive")
    print("   └─ Recommended for learning")
    print()
    print("3. 🧪 RUN TESTS")
    print("   └─ Validates all specifications")
    print("   └─ 25 automated tests")
    print()
    print("4. 📚 VIEW EXAMPLES")
    print("   └─ 9 practical usage examples")
    print()
    print("5. ❌ EXIT")
    print("\n" + "="*70)
    print()
    
    return input("Select an option (1-5): ").strip()


def launch_gui():
    """Starts the graphical interface."""
    try:
        from src.gui_interface import main
        main()
    except ImportError:
        print("❌ Error: Cannot import required modules")
        print("Make sure gui_interface.py and todo_list.py exist")
        input("Press Enter to continue...")
        return False
    except Exception as e:
        print(f"❌ Error starting GUI: {e}")
        input("Press Enter to continue...")
        return False
    return True


def launch_cli():
    """Starts the command line interface."""
    try:
        from src.main import TodoApp
        app = TodoApp()
        app.run()
    except ImportError:
        print("❌ Error: Cannot import required modules")
        input("Press Enter to continue...")
        return False
    except Exception as e:
        print(f"❌ Error starting CLI: {e}")
        input("Press Enter to continue...")
        return False
    return True


def run_tests():
    """Runs validation tests."""
    try:
        from tests.test_validation import TestValidator
        validator = TestValidator()
        validator.run_all_tests()
        input("\nPress Enter to return to menu...")
    except ImportError:
        print("❌ Error: Cannot import test_validation.py")
        input("Press Enter to continue...")
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        input("Press Enter to continue...")


def run_examples():
    """Runs practical examples."""
    print("Examples functionality not implemented in this version.")
    input("Press Enter to continue...")


def main():
    """Main launcher function."""
    while True:
        opcion = show_menu()
        
        if opcion == '1':
            print("\n🖥️  Starting graphical interface...")
            print("(A window will open)")
            input("Press Enter to continue...")
            clear_screen()
            launch_gui()
        
        elif opcion == '2':
            print("\n💻 Starting CLI interface...")
            input("Press Enter to continue...")
            clear_screen()
            launch_cli()
        
        elif opcion == '3':
            print("\n🧪 Running tests...")
            run_tests()
            clear_screen()
        
        elif opcion == '4':
            print("\n📚 Showing examples...")
            run_examples()
            clear_screen()
        
        elif opcion == '5':
            clear_screen()
            print("\n" + "="*70)
            print("👋 Goodbye! Thank you for using To-Do List")
            print("="*70 + "\n")
            break
        
        else:
            print("❌ Invalid option. Try again.")
            input("Press Enter to continue...")
            clear_screen()


if __name__ == "__main__":
    main()
