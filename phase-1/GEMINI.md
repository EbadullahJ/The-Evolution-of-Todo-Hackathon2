# Evolution of Todo - Phase 1: CLI Todo App

## Project Overview
Phase 1 of **Evolution of Todo** is a command-line todo application written in Python.
All tasks are stored **in memory**. This phase introduces the foundational CRUD functionality and prepares the project for future evolution.

**Goal:** Build a clean, spec-driven, AI-generated CLI Todo app that demonstrates:

- Task creation, updating, deletion
- Task listing with completion status
- Marking tasks as complete/incomplete
- Clean code structure and modular Python design

---

## Required Features
1. **Add Task**  
   - Capture `title` and `description` from the user  
   - Assign a unique `ID` to each task
2. **Delete Task**  
   - Delete a task by its `ID`
3. **Update Task**  
   - Update `title` and `description` by `ID`
4. **View Tasks**  
   - List all tasks  
   - Show status indicators: `[ ]` for incomplete, `[x]` for complete
5. **Mark Complete/Incomplete**  
   - Toggle a task’s `completed` status

---

## AI Development Workflow (Claude Code)

### Step 1: Specification
- Define **all features** in this file.
- Specify **input/output formats** for the CLI:
  - Example:
    ```
    > add
    Enter Title: Buy groceries
    Enter Description: Milk, eggs, bread
    Task 1 added.
    ```
- Include validation rules:
  - Task IDs must exist before updating or deleting.
  - Titles cannot be empty.

---

### Step 2: Planning
Define **classes and data structures**:

- `Task` class:
  - `id`: int
  - `title`: str
  - `description`: str
  - `completed`: bool
- `TodoManager` class:
  - `tasks`: list of Task objects
  - Methods:
    - `add_task()`
    - `delete_task()`
    - `update_task()`
    - `list_tasks()`
    - `mark_complete()`
- CLI entrypoint: `main.py`
  - Parse user commands
  - Call `TodoManager` methods
  - Display formatted output

**Error handling & messages:**
- Gracefully handle invalid IDs
- Confirm actions with messages

---

### Step 3: Task Breakdown
Break each feature into actionable tasks:

1. Implement `Task` class
2. Implement `TodoManager` class
3. Implement `add_task()` CLI interaction
4. Implement `delete_task()` CLI interaction
5. Implement `update_task()` CLI interaction
6. Implement `list_tasks()` CLI interaction
7. Implement `mark_complete()` CLI interaction
8. Write main loop to parse CLI commands
9. Validate inputs and handle errors
10. Ensure in-memory storage works correctly

---

### Step 4: AI-Assisted Implementation
- Use Claude Code to generate Python code for each task.
- Maintain the following folder structure:
/src
main.py
task.py
todo_manager.py

- Follow **clean code principles**:
  - Meaningful variable/function names
  - Modular design
  - Readable formatting
- Ensure CLI displays are clear and user-friendly

---

### Step 5: Testing & Iteration
- After generating each function:
  1. Add tasks and confirm they appear in the list
  2. Update tasks and verify changes
  3. Delete tasks and confirm removal
  4. Mark tasks complete/incomplete
- Refine AI prompts to fix any bugs or output formatting issues

---

### Step 6: Deployment Instructions
- Ensure **Python 3.13+** is installed
- Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

- Run the Application:
python src/main.py

- Note: tasks are in-memory only; no persistence after closing the app

---

### Notes

- No manual coding allowed; all implementation must be AI-generated from specifications.

- Maintain all spec, plan, and task files in speckit/ for version history and audit.

- Updates to the spec trigger new AI iterations.

