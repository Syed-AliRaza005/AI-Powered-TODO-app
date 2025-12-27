"""Test file persistence functionality."""
import sys
from pathlib import Path

from src.models import Task
from src.repository import TaskRepository

print("=" * 60)
print("File Persistence Test")
print("=" * 60)

# Test 1: Create tasks and check file is created
print("\n1. Creating tasks...")
repo1 = TaskRepository()
print(f"   Storage path: {repo1._storage_path}")

task1 = repo1.add("Task 1", "Description 1")
task2 = repo1.add("Task 2", "Description 2")
task3 = repo1.add("Task 3", "Description 3")
print(f"   ✓ Created 3 tasks")

# Check file exists
if repo1._storage_path.exists():
    print(f"   ✓ Storage file created: {repo1._storage_path}")
else:
    print(f"   ✗ ERROR: Storage file not created!")
    sys.exit(1)

# Test 2: Create new repository instance (simulates restart)
print("\n2. Simulating app restart (creating new repository)...")
repo2 = TaskRepository()
loaded_tasks = repo2.get_all()

if len(loaded_tasks) == 3:
    print(f"   ✓ Loaded {len(loaded_tasks)} tasks from file")
else:
    print(f"   ✗ ERROR: Expected 3 tasks, got {len(loaded_tasks)}")
    sys.exit(1)

# Verify task details
if loaded_tasks[0].title == "Task 1" and loaded_tasks[0].description == "Description 1":
    print(f"   ✓ Task details preserved correctly")
else:
    print(f"   ✗ ERROR: Task details not preserved")
    sys.exit(1)

# Test 3: Verify ID counter continues
print("\n3. Testing ID continuation...")
task4 = repo2.add("Task 4", "Description 4")
if task4.id == 4:
    print(f"   ✓ Next ID is {task4.id} (continued from 3)")
else:
    print(f"   ✗ ERROR: Expected ID 4, got {task4.id}")
    sys.exit(1)

# Test 4: Test persistence after modifications
print("\n4. Testing persistence of modifications...")
repo2.toggle_completion(1)
repo2.update(2, title="Updated Task 2")
repo2.delete(3)

# Reload
repo3 = TaskRepository()
tasks_after_mod = repo3.get_all()

# Should have tasks 1, 2, 4 (3 was deleted)
task_ids = [t.id for t in tasks_after_mod]
if task_ids == [1, 2, 4]:
    print(f"   ✓ Modifications persisted correctly")
else:
    print(f"   ✗ ERROR: Expected IDs [1, 2, 4], got {task_ids}")
    sys.exit(1)

# Check task 1 is completed
if tasks_after_mod[0].is_completed:
    print(f"   ✓ Toggle persisted (task 1 is completed)")
else:
    print(f"   ✗ ERROR: Toggle not persisted")
    sys.exit(1)

# Check task 2 is updated
if tasks_after_mod[1].title == "Updated Task 2":
    print(f"   ✓ Update persisted (task 2 title updated)")
else:
    print(f"   ✗ ERROR: Update not persisted")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ ALL PERSISTENCE TESTS PASSED!")
print("=" * 60)
print(f"\n💾 Storage location: {repo1._storage_path}")
print("\nFile persistence is working perfectly!")
print("Tasks are saved automatically and persist across restarts.")
