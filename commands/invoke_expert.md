# /invoke_expert Command

## Usage
/invoke_expert [task_id]

## Purpose
Get expert analysis for a task requiring specialized knowledge

## Script
python docs/scripts/invoke_expert.py [task_id]

## Example
/invoke_expert 003

## Returns
- Success: Path to expert analysis (e.g., task_context/001/expert/cardano_impl_context.md#task-003)
- Failure: Error message if task doesn't exist or doesn't need expert

## Notes
- Automatically detects current session from CLAUDE.md
- Only works for tasks with expert.required: true
- Creates or appends to expert context file