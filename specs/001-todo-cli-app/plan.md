# Implementation Plan: In-Memory Todo CLI Application

**Branch**: `001-todo-cli-app` | **Date**: 2025-12-24 | **Spec**: [spec.md](spec.md)

## Summary

Build an in-memory Todo CLI application with Python 3.13+ using a three-layer architecture (Models → Repository → CLI). Features full CRUD operations, Rich terminal formatting, auto-incremented task IDs, and comprehensive input validation following test-first development.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Rich ^13.7.0
**Storage**: In-memory Dict[int, Task]
**Testing**: pytest + pytest-cov + mypy
**Target Platform**: Cross-platform CLI
**Project Type**: Single-project
**Performance Goals**: <1s operations, <2s startup
**Constraints**: In-memory only, single-user
**Scale/Scope**: Personal use (<1000 tasks)

## Constitution Check ✅ ALL GATES PASSED

All 8 constitution gates verified:
1. ✅ Modular Architecture (3-layer: models/repository/cli)
2. ✅ Type Safety (full type hints, mypy)
3. ✅ Test-First Development (TDD workflow)
4. ✅ Input Validation (custom exceptions, no crashes)
5. ✅ CLI Excellence (Rich library, tables, colors)
6. ✅ UV Package Manager (uv init/run)
7. ✅ Performance (O(1) lookups, in-memory)
8. ✅ Code Quality (PEP 8, ruff, docstrings)

## Project Structure

### Documentation
```
specs/001-todo-cli-app/
├── spec.md                      # Requirements ✅
├── plan.md                      # This file ✅
├── research.md                  # Technical decisions ✅
├── data-model.md                # Data structures ✅
├── quickstart.md                # Developer guide ✅
├── contracts/
│   ├── cli-interface.md         # CLI commands ✅
│   └── repository-api.md        # Repository methods ✅
└── tasks.md                     # Run /sp.tasks
```

### Source Code
```
todo-cli-app/
├── src/
│   ├── models.py           # Task dataclass
│   ├── repository.py       # CRUD operations
│   └── main.py             # CLI interface
├── tests/
│   ├── unit/
│   │   ├── test_models.py
│   │   └── test_repository.py
│   └── integration/
│       └── test_cli.py
├── pyproject.toml
└── README.md
```

**Structure Decision**: Single-project structure—standalone CLI with clear module boundaries.

## Complexity Tracking

No violations. All gates passed without exceptions.

## Architecture Summary

### Layer 1: Models (src/models.py)
- Task dataclass: id, title, description, is_completed, created_at
- Derived properties: status_indicator, status_color
- No business logic

### Layer 2: Repository (src/repository.py)
- TaskRepository: CRUD + validation
- Methods: add, get_all, get_by_id, update, delete, toggle_completion
- Storage: Dict[int, Task] for O(1) lookups
- Auto-increment IDs starting from 1
- Custom exceptions: ValidationError, TaskNotFoundError

### Layer 3: CLI (src/main.py)
- TodoCLI: Interactive command loop
- Commands: add, list, update, delete, done, help, exit
- Rich formatting: tables, colors, status indicators
- Error handling: catch all exceptions, user-friendly messages
- Input validation before repository calls

## Testing Strategy

**Unit Tests** (tests/unit/):
- test_models.py: Task dataclass, properties
- test_repository.py: All CRUD methods, validation, errors

**Integration Tests** (tests/integration/):
- test_cli.py: End-to-end command workflows

**Edge Cases**:
- Empty/whitespace titles
- Non-numeric/invalid IDs
- Non-existent tasks
- Unicode characters
- 1000+ tasks performance

**Target Coverage**: 90%+

## Development Phases

### Phase 0: Setup (10 min)
1. `uv init` + create directories
2. `uv add rich` + dev dependencies
3. Configure pyproject.toml

### Phase 1: Models (15 min)
- Write tests for Task dataclass
- Implement Task with properties
- Verify all tests pass

### Phase 2: Repository (45 min)
- TDD each method: add → get_all → get_by_id → update → delete → toggle
- Implement validation and error handling
- All unit tests green

### Phase 3: CLI (60 min)
- Implement interactive loop
- Add command handlers with Rich formatting
- Integration tests for all commands

### Phase 4: Polish (30 min)
- Full test suite + coverage
- Type checking + linting
- README.md
- Manual testing

## Performance Validation

| Test | Target | Method |
|------|--------|--------|
| Startup | <2s | `time uv run main.py <<< exit` |
| Operations | <1s | pytest performance tests |
| 1000 tasks | <1s | Load test |

## Success Criteria Mapping

- SC-001-003: Performance tests
- SC-004: Edge case tests (100% errors handled)
- SC-005-006: Timing + load tests
- SC-007: Manual UX testing

## Deployment Checklist

- [ ] All tests pass (unit + integration + edge)
- [ ] Coverage >90%
- [ ] mypy passes
- [ ] ruff passes
- [ ] Performance tests pass
- [ ] Manual testing complete
- [ ] README.md written
- [ ] Docstrings added

## Next Steps

1. ✅ Planning complete
2. 📋 Run `/sp.tasks` for detailed task breakdown
3. 🔴 Begin TDD: RED → GREEN → REFACTOR
4. 🎉 Deploy when checklist complete

## References

- [spec.md](spec.md) - Requirements
- [research.md](research.md) - Technical decisions
- [data-model.md](data-model.md) - Data structures
- [contracts/](contracts/) - API specifications
- [quickstart.md](quickstart.md) - Developer guide
- [Constitution](../../.specify/memory/constitution.md) - Project principles

---

**Status**: Complete | **Ready for**: `/sp.tasks`
