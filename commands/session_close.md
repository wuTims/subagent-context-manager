# /session_close Command

## Usage
/session_close

## Purpose
Close current session, synthesize work, and extract lessons learned

## Script
python docs/scripts/session_close.py

## Example
/session_close

## Returns
- Success: Confirmation with summary location
- Failure: Error if no active session

## Output
- Creates: session_context/{session_id}/session_summary.md
- Updates: CLAUDE.md with lessons learned
- Clears: current_session_id in CLAUDE.md

## Notes
- Automatically gathers all completed tasks
- Extracts reusable lessons for future sessions
- Works even with incomplete tasks