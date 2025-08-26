# /next_task Command

## Usage
/next_task

## Purpose
Load the next pending task with minimal token usage

## Actions
1. Read task_index.yaml (20 lines) to get current_task
2. Load tasks/{current_task}_*.yaml (30 lines)
3. Display task details to user
4. If expert_required and expert_context exists:
   - Load specific section from expert context file
5. Total tokens: ~200-300

## Output
```yaml
Loading Task 002: Implement decodeCborSignature method
Domain: auth
Type: method_implementation
Expert Analysis: Available at task_context/001/expert/cardano_impl_context.md#decode-cbor
Dependencies: 001 (completed)
Ready to implement: Yes
```