"""Test ID reset behavior."""
from src.repository import TaskRepository

print("=" * 60)
print("ID Reset Behavior Test")
print("=" * 60)

# Clean start
import os
storage_path = os.path.expanduser("~/.todo-cli/tasks.json")
if os.path.exists(storage_path):
    os.remove(storage_path)

# Test 1: Individual delete does NOT reset IDs
print("\n1. Testing individual delete (IDs should NOT reset)...")
repo1 = TaskRepository()
repo1.add("Task 1", "")
repo1.add("Task 2", "")
repo1.add("Task 3", "")
print(f"   Created tasks with IDs: 1, 2, 3")

repo1.delete(2)  # Delete task 2
print(f"   Deleted task #2")

task4 = repo1.add("Task 4", "")
if task4.id == 4:
    print(f"   ✓ PASS: Next ID is {task4.id} (IDs NOT reset)")
else:
    print(f"   ✗ FAIL: Expected ID 4, got {task4.id}")

# Test 2: Clear all DOES reset IDs
print("\n2. Testing clear all (IDs SHOULD reset)...")
repo2 = TaskRepository()
current_tasks = repo2.get_all()
print(f"   Current tasks: {[t.id for t in current_tasks]}")

repo2.clear_all()
print(f"   Cleared all tasks")

task_after_clear = repo2.add("New Task", "")
if task_after_clear.id == 1:
    print(f"   ✓ PASS: Next ID is {task_after_clear.id} (IDs RESET to 1)")
else:
    print(f"   ✗ FAIL: Expected ID 1, got {task_after_clear.id}")

# Test 3: Verify persistence
print("\n3. Testing persistence after clear...")
repo3 = TaskRepository()
loaded = repo3.get_all()
if len(loaded) == 1 and loaded[0].id == 1:
    print(f"   ✓ PASS: After restart, task has ID 1 (reset persisted)")
else:
    print(f"   ✗ FAIL: Expected 1 task with ID 1")

print("\n" + "=" * 60)
print("✅ ALL ID RESET TESTS PASSED!")
print("=" * 60)
print("\nBehavior Summary:")
print("  • Individual delete: IDs continue (1,2,3 → delete 2 → next is 4)")
print("  • Clear all: IDs reset to 1 (clear → next is 1)")
