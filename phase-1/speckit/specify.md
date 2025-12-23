# Phase 1 Specification: Todo In-Memory Python Console App

## Overview
This specification defines the behavior, features, and requirements of the Phase 1 CLI Todo application. The goal is to implement a fully functional command-line application with in-memory task storage, following a spec-driven workflow with Claude Code and Spec-Kit Plus.

## Functional Requirements

### 1. Task Management

#### Add Task
- Users can add a new task with:
  - Title (string, required)
  - Description (string, optional)
- The task is stored in memory with a unique ID.
- Newly added tasks default to "incomplete" status.

#### View Tasks
- Users can list all tasks.
- Each task displays:
  - ID
  - Title
  - Description
  - Status (Complete/Incomplete)

#### Update Task
- Users can update an existing task’s:
  - Title
  - Description
- Update is performed by task ID.

#### Delete Task
- Users can delete a task by its unique ID.
- Deleted tasks are removed from memory immediately.

#### Mark Complete/Incomplete
- Users can toggle a task’s status between complete and incomplete using task ID.

### 2. CLI User Interaction
- Use a simple menu-driven interface:
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Complete/Incomplete
  6. Exit
- After each operation, the menu is displayed again.
- Input validation:
  - Task IDs must exist in memory.
  - Titles cannot be empty.

## Non-Functional Requirements
- Must be implemented in Python 3.13+.
- Follow clean code principles:
  - Modular functions
  - Clear naming conventions
  - Comments where necessary
- No external database; tasks are only stored in memory.
- No manual boilerplate code; all code generated via Claude Code.
- Should be compatible with WSL2 for Windows users.

## Project Structure
phase-1/
├─ speckit/
│ ├─ constitution.md
│ ├─ specify.md
│ ├─ plan.md
│ └─ tasks.md
├─ src/
│ └─ main.py
│ └─ task.py
│ └─ todo_manager.py
└─ CLAUDE.md

## Acceptance Criteria
- All five core features are implemented and tested.
- Task addition, updating, deletion, and status toggling work as expected.
- CLI interface is intuitive and user-friendly.
- Code is clean, modular, and properly structured.
- Spec files in `speckit/` accurately reflect project decisions.
