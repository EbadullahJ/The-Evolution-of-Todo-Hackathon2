# Phase 1 Plan: Todo In-Memory Python Console App

## Goal

Generate a fully functional Python CLI Todo app using Claude Code, following spec-driven development.
The app must support in-memory task management and provide a clean, user-friendly interface.

## Implementation Overview

The system will be modular, with separate components for:

1. Task data structure and storage
2. CRUD operations (Create, Read, Update, Delete)
3. Task status management
4. CLI interaction (menu-driven)
5. Input validation and error handling

---

## 1. Data Structure

* Use a Python class `Task` with:

  * `id: int` → unique identifier, auto-incremented
  * `title: str`
  * `description: str` (optional)
  * `completed: bool` (default: False)

* Store tasks in a global in-memory dictionary:

  ```python
  tasks: dict[int, Task] = {}
  ```

* Maintain a global task counter for unique IDs.

---

## 2. Core Functions

### a. Add Task

* Input: title (required), description (optional)
* Steps:

  1. Validate title is not empty
  2. Increment task ID counter
  3. Create a Task instance
  4. Store it in `tasks` dictionary
  5. Confirm success to user

### b. View Tasks

* Display all tasks in a table-like format:

  ```
  ID  | Title        | Description       | Status
  1   | Buy groceries| Milk, Eggs, Bread | Incomplete
  2   | Read book    | Python Guide      | Complete
  ```
* Highlight completed tasks (e.g., `[✔]` or `Complete`)

### c. Update Task

* Input: task ID
* Steps:

  1. Validate ID exists
  2. Prompt for new title and/or description
  3. Update task fields
  4. Confirm success

### d. Delete Task

* Input: task ID
* Steps:

  1. Validate ID exists
  2. Remove task from dictionary
  3. Confirm deletion

### e. Mark Complete/Incomplete

* Input: task ID
* Steps:

  1. Validate ID exists
  2. Toggle `completed` boolean
  3. Confirm status change

---

## 3. CLI Menu

* Main loop displays numbered options:

  ```
  1. Add Task
  2. View Tasks
  3. Update Task
  4. Delete Task
  5. Mark Complete/Incomplete
  6. Exit
  ```
* Each menu option maps to the corresponding function.
* Loop continues until user selects `Exit`.

---

## 4. Input Validation & Error Handling

* Ensure task ID exists before operations (update, delete, mark complete)
* Titles cannot be empty
* Handle invalid menu options gracefully
* Provide clear error messages

---

## 5. Modular Design

* Separate functions for:

  * `add_task()`
  * `view_tasks()`
  * `update_task()`
  * `delete_task()`
  * `toggle_task_status()`
  * `main_menu()`
* All functions in a single `main.py` file under `/src`

---

## 6. Output Formatting & UX

* Use clean, aligned table formatting for task list
* Use checkmarks or “Complete/Incomplete” for status
* Provide success/failure messages after each operation
* Keep CLI simple, minimal, and responsive

---

## 7. Claude Code Generation Guidelines

* Do not include any manual boilerplate; all code must be generated via Claude Code
* Generate docstrings for each function
* Follow PEP-8 formatting and clean Python project structure
* Include comments for complex logic (especially ID management and CLI loop)
* Ensure the code is immediately runnable in Python 3.13+

---

## 8. Testing / Verification

* Manually test all operations:

  1. Add multiple tasks
  2. View tasks with correct formatting
  3. Update task title/description
  4. Delete a task
  5. Toggle task completion
* Ensure tasks are properly stored in memory and IDs are unique
