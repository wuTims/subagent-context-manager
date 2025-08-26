# /new_session Command

## Usage
/new_session [session_name]

## Actions
1. Read CLAUDE.md to find last session_id (or start at 001)
2. Increment session_id
3. Execute `date +%Y-%m-%d` for system date
4. Create folder structure:
   - docs/session_context/<session_id>/
   - docs/session_context/<session_id>/tasks/
   - docs/task_context/<session_id>/expert/
   - docs/reviews/<session_id>/
   - docs/testing/<session_id>/
5. Create general_context.md from template
6. Initialize empty task_index.yaml
7. Update CLAUDE.md current_session_id

## Result
Empty session ready for Task Breakdown Subagent