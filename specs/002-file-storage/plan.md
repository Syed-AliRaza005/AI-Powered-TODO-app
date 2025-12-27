# Implementation Plan: File-Based Persistent Storage

**Branch**: `002-file-storage` | **Date**: 2025-12-24 | **Spec**: [spec.md](spec.md)

## Summary

Add JSON file persistence to existing Todo CLI. Auto-save to ~/.todo-cli/tasks.json after each operation. Auto-load on startup. Standard library only.

## Technical Context

**Storage Format**: JSON
**Storage Path**: ~/.todo-cli/tasks.json
**Save Trigger**: After add/update/delete/toggle
**Load Trigger**: On __init__
**Error Handling**: Fallback to memory-only
**Dependencies**: json, pathlib (standard library)

## Implementation Changes

**src/repository.py** - Add 4 new methods:
1. `_get_storage_path()` - Return ~/.todo-cli/tasks.json
2. `_load_from_file()` - Load JSON on init
3. `_save_to_file()` - Save JSON after operations
4. Call `_save_to_file()` in add/update/delete/toggle

**src/main.py** - Minor update:
- Show storage path in help command

## Key Decisions

1. **Format**: JSON (human-readable, standard library)
2. **Location**: ~/.todo-cli/tasks.json
3. **Save**: Immediate after each operation
4. **Load**: On __init__
5. **Errors**: Try/except with warning, continue in memory

**Ready for**: `/sp.tasks`
