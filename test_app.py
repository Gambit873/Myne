#!/usr/bin/env python3
"""
Tests for Myne Task Manager App
"""

import sys
sys.path.insert(0, '.')
from app import TaskManager


def test_add_task():
    """Test adding tasks."""
    manager = TaskManager()
    manager.add_task("Test task 1")
    assert len(manager.tasks) == 1
    assert manager.tasks[0]["task"] == "Test task 1"
    assert manager.tasks[0]["completed"] == False
    print("✓ test_add_task passed")


def test_complete_task():
    """Test completing tasks."""
    manager = TaskManager()
    manager.add_task("Test task 1")
    manager.complete_task(1)
    assert manager.tasks[0]["completed"] == True
    print("✓ test_complete_task passed")


def test_invalid_task_number():
    """Test invalid task number."""
    manager = TaskManager()
    manager.add_task("Test task 1")
    # This should handle gracefully without crashing
    manager.complete_task(5)
    assert manager.tasks[0]["completed"] == False
    print("✓ test_invalid_task_number passed")


def test_multiple_tasks():
    """Test adding multiple tasks."""
    manager = TaskManager()
    manager.add_task("Task 1")
    manager.add_task("Task 2")
    manager.add_task("Task 3")
    assert len(manager.tasks) == 3
    
    manager.complete_task(2)
    assert manager.tasks[1]["completed"] == True
    assert manager.tasks[0]["completed"] == False
    assert manager.tasks[2]["completed"] == False
    print("✓ test_multiple_tasks passed")


if __name__ == "__main__":
    print("Running Myne tests...\n")
    test_add_task()
    test_complete_task()
    test_invalid_task_number()
    test_multiple_tasks()
    print("\n✓ All tests passed!")
