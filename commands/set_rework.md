# /set_rework Command

## Usage
/set_rework [task_id] [reason]

## Actions
1. Update task file status to "rework"
2. Add rework_reason field
3. Update task_index.yaml current_task to this task
4. Clear implementation_commit if exists

## Result
Task marked for rework, becomes current task again