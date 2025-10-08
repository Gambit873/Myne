#!/usr/bin/env python3
"""
Myne - A Simple Task Manager App

This is an easy-to-use command-line task manager.
"""

class TaskManager:
    """Simple task manager to add, view, and complete tasks."""
    
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        """Add a new task to the list."""
        self.tasks.append({"task": task, "completed": False})
        print(f"✓ Task added: {task}")
    
    def view_tasks(self):
        """Display all tasks."""
        if not self.tasks:
            print("No tasks yet! Add one to get started.")
            return
        
        print("\n📋 Your Tasks:")
        print("-" * 50)
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task["completed"] else "○"
            print(f"{i}. [{status}] {task['task']}")
        print("-" * 50)
    
    def complete_task(self, task_number):
        """Mark a task as completed."""
        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1]["completed"] = True
            print(f"✓ Task {task_number} completed!")
        else:
            print("Invalid task number.")


def main():
    """Main function to run the task manager."""
    manager = TaskManager()
    
    print("Welcome to Myne - Your Easy Task Manager! 🎯")
    print("=" * 50)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Complete a task")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            task = input("Enter task description: ").strip()
            if task:
                manager.add_task(task)
            else:
                print("Task cannot be empty!")
        
        elif choice == "2":
            manager.view_tasks()
        
        elif choice == "3":
            manager.view_tasks()
            try:
                task_num = int(input("Enter task number to complete: "))
                manager.complete_task(task_num)
            except ValueError:
                print("Please enter a valid number.")
        
        elif choice == "4":
            print("Thanks for using Myne! Goodbye! 👋")
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
