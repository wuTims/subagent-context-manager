# /complete_task Command

## Usage
/complete_task [task_id] [commit_hash]

## Purpose
Mark task as completed and update index

## Actions
1. Read task_index.yaml
2. Update status for task_id to "completed"
3. Increment current_task
4. Update task file with implementation_commit
5. Add completed timestamp
6. If next task has dependencies, check if all met

## Tokens Used
~50 tokens (only updating small files)

## Result
```yaml
Task 002 marked complete
Commit: abc123
Next task: 003 - Implement verifyEd25519 method
Dependencies satisfied: Yes
```