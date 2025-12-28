# Research: Todo Console App

**Feature**: 001-todo-console-app
**Date**: 2025-12-29
**Purpose**: Resolve technical decisions for implementation

## Research Topics

### Topic 1: Unique ID Generation Strategy

**Question**: How to generate unique task identifiers without external dependencies?

**Decision**: Incremental integer counter starting from 1, stored in Task Manager class.

**Rationale**:
- Simple and reliable for single-user, in-memory application
- No external dependencies required
- Easily understood by users for task reference
- Performance: O(1) time complexity for generation
- No collision risk in single-threaded execution

**Alternatives Considered**:
- UUID (rejected): Requires uuid module (though standard library), less user-friendly for display
- Timestamp-based IDs (rejected): Potential collisions, harder for users to reference
- Random integers (rejected): Collision detection required, adds complexity

---

### Topic 2: In-Memory Data Structure

**Question**: What data structure best supports task CRUD operations and undo functionality?

**Decision**: List of Task objects with a dictionary mapping ID to index for O(1) lookup.

**Rationale**:
- List maintains insertion order (natural for task ordering)
- Dictionary provides O(1) lookup by ID for update/delete operations
- Simple to implement and understand
- Fits within constitution's "simple, readable Python" principle

**Alternatives Considered**:
- List only (rejected): O(n) lookup time for delete/update by ID
- Dictionary ID -> Task (rejected): Loses insertion order without additional tracking
- Database-like in-memory structure (rejected): Over-engineering for single-user scope

---

### Topic 3: Undo Operation Implementation

**Question**: How to implement reversible operations for task management?

**Decision**: Stack-based history tracking. Each operation (add, update, delete, mark_complete) pushes a record to a history stack. Undo operation pops from stack and reverses the change.

**Rationale**:
- Direct implementation of reversibility principle
- Simple mental model for users and developers
- Allows undoing multiple operations sequentially
- Memory overhead minimal for expected task count (< 100)

**Alternatives Considered**:
- Command pattern with explicit Command classes (rejected): Over-engineering for simple operations
- Copy-on-write state snapshots (rejected): Memory inefficient for frequent operations
- No undo (rejected): Violates constitution principle

---

### Topic 4: CLI Menu Loop Implementation

**Question**: How to structure the console menu and user input handling?

**Decision**: Simple while True loop with menu display, input collection, and command dispatch pattern.

**Rationale**:
- Follows user-provided flow (show menu → take input → call manager → print result)
- Easy to understand and modify
- No external dependencies required
- Aligns with "simple readable Python" principle

**Alternatives Considered**:
- Click or argparse libraries (rejected): External dependencies, violates simplicity principle
- Menu-driven state machine (rejected): Over-engineering for linear menu flow

---

### Topic 5: Input Validation Strategy

**Question**: How to handle invalid user input (empty titles, invalid IDs, non-numeric input)?

**Decision**: Defensive validation at service layer with clear error messages. CLI layer collects input, passes to service layer, service validates and returns success/error.

**Rationale**:
- Separates concerns (UI vs business logic)
- Provides clear error messages to users (per constitution's "Console-Based UX" principle)
- Prevents invalid state from entering system
- Easy to test and extend

**Alternatives Considered**:
- Validation in CLI only (rejected): Business logic could receive invalid data)
- Try/except with no validation (rejected): Unclear error messages)

---

### Topic 6: Task Display Formatting

**Question**: How to display tasks in a readable console format?

**Decision**: Simple formatted strings with task ID, title, description, and completion indicator. Use a visual marker (e.g., [x] or [ ]) for completed status.

**Rationale**:
- Human-readable as required by constitution
- No external formatting libraries needed
- Clear visual indication of completion status
- Scales well with multiple tasks

**Alternatives Considered**:
- Table-like ASCII formatting (rejected): Complex for variable-length descriptions)
- External libraries like rich/texttable (rejected): Violates no-dependency principle)

---

## Resolved Unknowns

All technical context items have been resolved. No NEEDS CLARIFICATION items remain.

## Edge Case Handling

Based on research, edge cases will be handled as follows:

| Edge Case | Resolution |
|------------|------------|
| Invalid task ID (non-numeric) | Parse error with clear message in CLI |
| Task ID not found | Service returns error message, displayed by CLI |
| Empty task title | Service validates, returns error message |
| Long task titles/descriptions | Accept without limit (simple principle), display in full |
| Special characters in text | Accept as-is, Python handles strings natively |
| ID collisions | Impossible with incremental counter in single-threaded execution |
| Concurrent operations | Not in scope (single-user model) |

## Summary

All technical decisions align with constitution principles:
- **Spec-First**: Decisions based on spec requirements
- **Simple Python**: Standard library only, straightforward implementations
- **Console UX**: Clear text prompts, readable output
- **Reversibility**: Stack-based undo system

Ready for Phase 1 design (data model, contracts, quickstart).
