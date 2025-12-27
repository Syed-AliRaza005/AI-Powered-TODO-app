# Quickstart Guide: In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Target Audience**: Developers implementing the feature
**Estimated Setup Time**: 5 minutes

## Prerequisites

- Python 3.13+ installed
- UV package manager installed
- Git (for cloning repository)
- Terminal with color support (recommended)

## Installation & Setup

### 1. Install UV (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Initialize Project

```bash
# Create project directory
mkdir todo-cli-app
cd todo-cli-app

# Initialize UV project
uv init

# Add dependencies
uv add rich
uv add --dev pytest pytest-cov mypy ruff
```

### 3. Create Project Structure

```bash
# Create source files
touch src/models.py
touch src/repository.py
touch src/main.py

# Create test directories
mkdir -p tests/unit
mkdir -p tests/integration
touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py
```

## Project Structure

```
todo-cli-app/
├── src/
│   ├── models.py           # Task dataclass
│   ├── repository.py       # TaskRepository with CRUD operations
│   └── main.py             # CLI interface and main loop
├── tests/
│   ├── unit/
│   │   ├── test_models.py
│   │   └── test_repository.py
│   └── integration/
│       └── test_cli.py
├── pyproject.toml          # UV project configuration
├── README.md               # User documentation
└── .python-version         # Python version pinning
```

## Running the Application

### Development Mode

```bash
# Run the CLI application
uv run python src/main.py

# Or using UV's shorthand
uv run main.py
```

### Expected Output

```
╔═══════════════════════════════════════╗
║     📝 Todo CLI Application v1.0      ║
║   Manage your tasks with ease!        ║
╚═══════════════════════════════════════╝

Available commands: add, list, update, delete, done, help, exit

Enter command: _
```

## Running Tests

### All Tests

```bash
# Run full test suite with coverage
uv run pytest tests/ --cov=src --cov-report=term-missing
```

### Specific Test Categories

```bash
# Unit tests only
uv run pytest tests/unit/

# Integration tests only
uv run pytest tests/integration/

# Specific test file
uv run pytest tests/unit/test_repository.py

# Specific test function
uv run pytest tests/unit/test_repository.py::test_add_task
```

## Code Quality Checks

### Type Checking

```bash
# Run mypy for static type checking
uv run mypy src/
```

### Linting & Formatting

```bash
# Check code quality with ruff
uv run ruff check src/

# Auto-fix issues
uv run ruff check src/ --fix

# Format code
uv run ruff format src/
```

## Development Workflow (TDD)

### Step 1: Write Failing Test (RED)

```python
# tests/unit/test_repository.py
def test_add_task():
    repo = TaskRepository()
    task = repo.add("Buy groceries", "Milk, eggs")
    assert task.id == 1
    assert task.title == "Buy groceries"
```

Run test (should fail):
```bash
uv run pytest tests/unit/test_repository.py::test_add_task
```

### Step 2: Implement Minimal Code (GREEN)

```python
# src/repository.py
class TaskRepository:
    def add(self, title: str, description: str = "") -> Task:
        # Minimal implementation to pass test
        ...
```

Run test (should pass):
```bash
uv run pytest tests/unit/test_repository.py::test_add_task
```

### Step 3: Refactor (REFACTOR)

Improve code while keeping tests green:
```bash
uv run pytest tests/  # Should still pass
```

## Quick Command Reference

| Task | Command |
|------|---------|
| Install dependencies | `uv add <package>` |
| Install dev dependencies | `uv add --dev <package>` |
| Run application | `uv run python src/main.py` |
| Run tests | `uv run pytest` |
| Run tests with coverage | `uv run pytest --cov=src` |
| Type check | `uv run mypy src/` |
| Lint code | `uv run ruff check src/` |
| Format code | `uv run ruff format src/` |
| Update dependencies | `uv lock --upgrade` |

## Configuration Files

### pyproject.toml (minimal)

```toml
[project]
name = "todo-cli-app"
version = "1.0.0"
description = "In-memory Todo CLI application"
requires-python = ">=3.13"
dependencies = [
    "rich>=13.7.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-cov>=4.1.0",
    "mypy>=1.8.0",
    "ruff>=0.1.9",
]

[tool.ruff]
line-length = 100
target-version = "py313"

[tool.mypy]
python_version = "3.13"
strict = true
warn_return_any = true
warn_unused_configs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

## Troubleshooting

### UV Not Found

```bash
# Add UV to PATH (after installation)
export PATH="$HOME/.cargo/bin:$PATH"  # macOS/Linux
# Or restart terminal
```

### Python Version Mismatch

```bash
# Check Python version
python --version  # Should be 3.13+

# Pin Python version
echo "3.13" > .python-version
```

### Import Errors

```bash
# Ensure you're in project root
cd /path/to/todo-cli-app

# Reinstall dependencies
uv sync
```

### Tests Not Found

```bash
# Ensure test files start with test_
# Ensure __init__.py exists in test directories
# Run from project root
```

## Next Steps

1. ✅ Setup complete - You're ready to start development!
2. 📖 Read `specs/001-todo-cli-app/plan.md` for implementation details
3. 📋 Follow `specs/001-todo-cli-app/tasks.md` for step-by-step tasks (after running `/sp.tasks`)
4. 🧪 Start with TDD: Write tests first, then implement
5. 📝 Reference contracts in `specs/001-todo-cli-app/contracts/` for API specifications

## Useful Resources

- **UV Documentation**: https://docs.astral.sh/uv/
- **Rich Documentation**: https://rich.readthedocs.io/
- **pytest Documentation**: https://docs.pytest.org/
- **Python Type Hints**: https://docs.python.org/3/library/typing.html
- **PEP 8 Style Guide**: https://peps.python.org/pep-0008/

## Support

For issues or questions:
1. Check `specs/001-todo-cli-app/plan.md` for architecture details
2. Review `specs/001-todo-cli-app/data-model.md` for data structures
3. Consult `.specify/memory/constitution.md` for project principles

Happy coding! 🚀
