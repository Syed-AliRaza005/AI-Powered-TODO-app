# Research & Technical Decisions: In-Memory Todo CLI Application

**Feature**: 001-todo-cli-app
**Date**: 2025-12-24
**Phase**: 0 - Research and Technical Context Resolution

## Overview

This document consolidates all technical decisions and research findings for the In-Memory Todo CLI Application. All technical context items from the specification and constitution have been evaluated and resolved.

## Technical Stack Decisions

### 1. Language & Runtime

**Decision**: Python 3.13+

**Rationale**:
- Python 3.13 provides latest type hinting improvements for better static analysis
- Native support for modern typing constructs (generics, type unions, etc.)
- Excellent CLI library ecosystem (Rich, Click, Typer)
- Simple deployment model for local CLI tools
- Strong standard library reduces external dependencies

**Alternatives Considered**:
- Python 3.11/3.12: Rejected because 3.13 has improved performance and type checking
- Go: Rejected due to more complex deployment and less readable for simple CRUD
- Node.js: Rejected due to less robust type system and unnecessary runtime overhead

### 2. Package Manager & Execution

**Decision**: UV (Universal Virtualenv)

**Rationale**:
- Constitution requirement (Section VI: UV Package Manager Standard)
- 10-100x faster than pip for dependency resolution
- Native Python 3.13 support
- Simplified project initialization with `uv init`
- Single command execution: `uv run python main.py`
- Built-in virtual environment management

**Alternatives Considered**:
- pip + venv: Rejected due to slower dependency resolution
- Poetry: Rejected due to UV being faster and simpler for this use case
- Pipenv: Rejected due to maintenance concerns and slower performance

### 3. CLI Framework & Display

**Decision**: Rich library for terminal output

**Rationale**:
- Constitution requirement (Section V: CLI Excellence with Rich Library)
- Beautiful table formatting for task listings
- Built-in color support for status indicators
- Progress bars and spinners if needed for future enhancements
- Better user experience than plain print statements
- Syntax highlighting and markup support

**CLI Interaction Model**: Interactive menu-driven interface with command prompts

**Command Set**:
- `add`: Create new task (prompts for title and description)
- `list`: Display all tasks in formatted table
- `update`: Modify task by ID (prompts for new values)
- `delete`: Remove task by ID
- `done`: Toggle completion status by ID
- `help`: Show available commands with examples
- `exit`: Close application

**Alternatives Considered**:
- Click: Good library but less visual appeal than Rich
- Typer: Excellent but adds complexity for simple menu interface
- Argparse: Too basic, no formatting capabilities
- Plain print: Poor user experience, no color/formatting

### 4. Data Storage Strategy

**Decision**: In-memory storage using Python dict + list

**Rationale**:
- Specification requirement (FR-003, FR-015)
- O(1) lookups by ID using dictionary: `tasks: Dict[int, Task]`
- Simple List[Task] for ordered iteration when displaying
- No persistence complexity for Phase I
- Instant operations with no I/O overhead
- Sufficient for personal task management (<1000 tasks)

**Data Structure**:
```python
tasks: Dict[int, Task] = {}  # For O(1) ID lookups
next_id: int = 1             # Auto-increment counter
```

**Alternatives Considered**:
- List only: O(n) lookups for updates/deletes
- SQLite: Out of scope for Phase I (persistence not required)
- JSON file: Out of scope for Phase I
- Dataclasses with slots: Considered but standard dataclass sufficient

### 5. Testing Framework

**Decision**: pytest

**Rationale**:
- Constitution requirement (Section III: Test-First Development)
- De facto standard for Python testing
- Simple, readable test syntax
- Excellent fixture system for test data
- Rich plugin ecosystem (pytest-cov for coverage)
- Better assertions and error messages than unittest

**Test Structure**:
- Unit tests: Test individual repository operations in isolation
- Integration tests: Test CLI commands end-to-end
- Edge case tests: Validate error handling and input validation

**Alternatives Considered**:
- unittest: More verbose, less Pythonic syntax
- nose2: Less actively maintained than pytest
- doctest: Too limited for comprehensive testing

### 6. Type Checking

**Decision**: Built-in type hints with mypy for static analysis

**Rationale**:
- Constitution requirement (Section II: Type Safety First)
- Native Python 3.13 type hints (no runtime overhead)
- mypy provides compile-time type checking
- IDE support for auto-completion and error detection
- No additional runtime dependencies
- Catches errors before execution

**Type Strategy**:
- All functions have type annotations for parameters and return values
- All class attributes are type-annotated
- Use `typing` module for complex types (List, Dict, Optional)
- Avoid `Any` unless absolutely necessary

**Alternatives Considered**:
- Pydantic: Too heavy for simple data structures
- TypedDict: Considered but dataclass more appropriate
- No type checking: Violates constitution

### 7. Code Quality Tools

**Decision**: Ruff for linting and formatting

**Rationale**:
- 10-100x faster than flake8/black
- Replaces multiple tools (flake8, black, isort, pydocstyle)
- PEP 8 compliant by default
- Auto-fixes many issues
- Native Python 3.13 support

**Quality Standards** (from Constitution Section VIII):
- PEP 8 style guide compliance
- 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters
- Snake_case for functions/variables
- PascalCase for classes

**Alternatives Considered**:
- flake8 + black + isort: Slower, multiple tools
- pylint: Too opinionated and slow
- autopep8: Less comprehensive than ruff

## Architecture Decisions

### 8. Modular Structure (Three-Layer Architecture)

**Decision**: Models → Repository → CLI separation

**Rationale**:
- Constitution requirement (Section I: Modular Architecture - NON-NEGOTIABLE)
- Clear separation of concerns
- Each layer independently testable
- Changes in one layer don't affect others
- Follows Single Responsibility Principle

**Layer Responsibilities**:

1. **Models Layer** (`models.py`):
   - Task dataclass with type annotations
   - No business logic
   - Pure data structures
   - Validation at field level (if using dataclass validators)

2. **Repository Layer** (`repository.py`):
   - TaskRepository class
   - CRUD operations: add, get_all, get_by_id, update, delete, toggle_completion
   - ID auto-increment logic
   - In-memory storage management
   - Business rules (e.g., title validation)

3. **CLI Layer** (`main.py`):
   - User interaction loop
   - Command parsing
   - Rich formatting and display
   - Input/output handling
   - Error message display

**Alternatives Considered**:
- Single-file monolith: Violates constitution, hard to test
- Four+ layers: Over-engineering for this scope
- MVC pattern: Unnecessary complexity for CLI app

### 9. Error Handling Strategy

**Decision**: Exception-based error handling with custom exceptions

**Rationale**:
- Constitution requirement (Section IV: Input Validation & Error Handling)
- Python's exception model is natural and readable
- Custom exceptions provide specific error types
- User-friendly error messages at CLI layer
- No application crashes (all exceptions caught at CLI boundary)

**Error Categories**:
1. **ValidationError**: Empty titles, whitespace-only input
2. **TaskNotFoundError**: Invalid or non-existent ID
3. **InvalidInputError**: Non-numeric ID formats

**Error Handling Flow**:
```python
try:
    # Repository operation
except ValidationError as e:
    console.print(f"[red]Validation Error:[/red] {e}")
except TaskNotFoundError as e:
    console.print(f"[yellow]Not Found:[/yellow] {e}")
```

**Alternatives Considered**:
- Return codes (None, -1, etc.): Less Pythonic, easy to ignore
- Result type (Ok/Err): Over-engineering for Python
- Silent failures: Violates constitution

### 10. ID Management Strategy

**Decision**: Auto-increment integer IDs starting from 1

**Rationale**:
- Specification requirement (FR-002)
- Simple, predictable, user-friendly
- O(1) increment operation
- No collision concerns (single-user, in-memory)
- Easy to type in CLI

**Implementation**:
```python
class TaskRepository:
    def __init__(self):
        self._next_id: int = 1
        self._tasks: Dict[int, Task] = {}

    def add(self, title: str, description: str) -> Task:
        task_id = self._next_id
        self._next_id += 1
        # ...
```

**Alternatives Considered**:
- UUID: Overkill for single-user, harder to type
- Hash-based: Unnecessary complexity
- Zero-indexed: User-unfriendly (most users expect 1-based)

## Performance Targets

### 11. Performance Requirements

**Goals** (from Success Criteria):
- Task creation: < 1 second confirmation
- Task listing: < 1 second display
- All operations: < 1 second completion
- System startup: < 2 seconds
- Capacity: ≥ 1000 tasks without degradation

**Implementation Strategy**:
- Dict lookups: O(1) for get/update/delete by ID
- List iteration: O(n) for display (acceptable for 1000 tasks)
- No network I/O: All operations in-memory
- Minimal dependencies: Fast startup

**Measurement Approach**:
- Manual testing with timer for user-facing operations
- pytest with time assertions for operation performance
- Load testing with 1000+ tasks

## Development Workflow

### 12. Test-First Development (TDD)

**Decision**: Red-Green-Refactor cycle with pytest

**Rationale**:
- Constitution requirement (Section III: Test-First Development - NON-NEGOTIABLE)
- Ensures comprehensive test coverage
- Validates requirements before implementation
- Prevents regressions
- Documentation through test cases

**TDD Process**:
1. **RED**: Write failing test for a requirement
2. **Approval**: Get user sign-off on test coverage
3. **GREEN**: Write minimal code to pass test
4. **REFACTOR**: Improve code while keeping tests green
5. **Repeat**: Next requirement

**Test Coverage Requirements**:
- Unit tests for all repository methods
- Integration tests for CLI commands
- Edge case tests for error scenarios
- Target: 100% code coverage (aspirational)

## Dependencies Summary

### Required Dependencies

1. **rich**: ^13.7.0 (CLI formatting and tables)
2. **pytest**: ^8.0.0 (testing framework)
3. **pytest-cov**: ^4.1.0 (coverage reporting)
4. **mypy**: ^1.8.0 (static type checking)
5. **ruff**: ^0.1.9 (linting and formatting)

### Standard Library Usage

- `dataclasses`: Task model definition
- `typing`: Type annotations (List, Dict, Optional)
- `sys`: stdin/stdout/stderr handling
- `re`: Input validation (if needed for whitespace checking)

### Justification for External Dependencies

**Rich**: Required by constitution, essential for good UX
**pytest**: Required by constitution, industry standard
**mypy/ruff**: Development dependencies, no runtime cost

## Risk Analysis & Mitigations

### Technical Risks

**Risk 1: Data loss on crash**
- **Impact**: Medium (expected behavior per spec)
- **Mitigation**: Clear user communication in README and help text
- **Status**: Accepted (Phase I limitation)

**Risk 2: Performance with 1000+ tasks**
- **Impact**: Low (target use case is < 1000 tasks)
- **Mitigation**: Use dict for O(1) lookups, test with 1000 tasks
- **Status**: Mitigated

**Risk 3: User confusion with CLI**
- **Impact**: Medium (affects usability)
- **Mitigation**: Clear help command, examples in README, friendly error messages
- **Status**: Mitigated

**Risk 4: Type errors in production**
- **Impact**: Low (mypy catches most issues)
- **Mitigation**: Run mypy in CI, comprehensive tests
- **Status**: Mitigated

## Platform & Compatibility

### Target Platforms

- **Linux**: Primary development target
- **macOS**: Full support expected (Python standard)
- **Windows**: Full support expected (WSL2 confirmed working)

### Requirements

- Python 3.13+
- UV package manager
- Terminal with color support (most modern terminals)
- UTF-8 encoding support

### Known Limitations

- Windows Command Prompt: Limited color support (use Windows Terminal instead)
- SSH sessions: Color may not work without proper TERM setting
- Screen/tmux: Rich formatting should work with 256 color support

## Future Considerations

### Phase II Enhancements (Out of Scope for Phase I)

1. **Persistent Storage**:
   - SQLite for local database
   - JSON file for simple persistence
   - Cloud sync for multi-device

2. **Advanced Features**:
   - Task search and filtering
   - Due dates and reminders
   - Task categories/tags
   - Priority levels

3. **Export/Import**:
   - CSV export
   - JSON export/import
   - Markdown export

## Research Completion Checklist

- [x] Language and version confirmed (Python 3.13+)
- [x] Package manager selected (UV)
- [x] CLI framework chosen (Rich)
- [x] Storage strategy defined (in-memory dict)
- [x] Testing framework selected (pytest)
- [x] Type checking approach determined (mypy)
- [x] Code quality tools chosen (ruff)
- [x] Architecture pattern confirmed (three-layer)
- [x] Error handling strategy defined (exceptions)
- [x] ID management approach documented (auto-increment)
- [x] Performance targets established (< 1 sec operations)
- [x] TDD workflow confirmed (Red-Green-Refactor)
- [x] Dependencies identified and justified
- [x] Risks analyzed with mitigations
- [x] Platform compatibility verified

## Summary

All technical decisions have been documented and justified. No NEEDS CLARIFICATION items remain. The architecture follows the constitution requirements strictly, and all decisions are grounded in the specification requirements. The team can proceed to Phase 1 (Design & Contracts) with confidence.
