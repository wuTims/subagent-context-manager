#!/usr/bin/env python3
"""
Close session and synthesize lessons learned
Usage: python session_close.py
"""

import re
import sys
import os
import yaml
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

def get_current_session() -> Optional[str]:
    """Get current session ID from CLAUDE.md"""
    with open("docs/CLAUDE.md", 'r') as f:
        content = f.read()
    
    # Find current_session_id in YAML front matter or content
    import re
    match = re.search(r'current_session_id:\s*(\d+)', content)
    if match:
        return match.group(1)
    return None

def load_task_index(session_id: str) -> Dict:
    """Load task index for session"""
    index_file = f"docs/session_context/{session_id}/task_index.yaml"
    with open(index_file, 'r') as f:
        return yaml.safe_load(f)

def gather_completed_tasks(session_id: str, task_index: Dict) -> List[Dict]:
    """Load all completed task details"""
    completed = []
    for task_id, task_name in task_index['task_list'].items():
        if task_index['status'].get(task_id) == 'completed':
            task_file = list(Path(f"docs/session_context/{session_id}/tasks").glob(f"{task_id}_*.yaml"))[0]
            with open(task_file, 'r') as f:
                task_data = yaml.safe_load(f)
                task_data['task_id'] = task_id
                completed.append(task_data)
    return completed

def gather_expert_contexts(session_id: str) -> List[str]:
    """List all expert context files"""
    expert_dir = Path(f"docs/task_context/{session_id}/expert")
    if expert_dir.exists():
        return [str(f) for f in expert_dir.glob("*_impl_context.md")]
    return []

def generate_session_summary(session_id: str, task_index: Dict, completed_tasks: List[Dict]) -> str:
    """Generate executive summary for session"""
    total = task_index['total_tasks']
    completed_count = len(completed_tasks)
    
    summary = f"""# Session Summary: {session_id}_{task_index['feature']}

## Executive Summary
Session {session_id} focused on implementing {task_index['feature']}.
Completed {completed_count} of {total} planned tasks ({completed_count/total*100:.0f}%).

## Tasks Completed
"""
    
    for task in completed_tasks:
        summary += f"- **{task['task_id']}: {task['name']}**\n"
        summary += f"  - Deliverable: {task['implementation']['deliverable']}\n"
        if task.get('expert_context'):
            summary += f"  - Expert Analysis: Available\n"
    
    # Add incomplete tasks
    incomplete = []
    for task_id, status in task_index['status'].items():
        if status != 'completed':
            task_name = task_index['task_list'].get(task_id, 'Unknown')
            incomplete.append(f"- {task_id}: {task_name} (Status: {status})")
    
    if incomplete:
        summary += "\n## Tasks Remaining\n"
        for item in incomplete:
            summary += f"{item}\n"
    
    summary += f"\n## Session Metrics\n"
    summary += f"- Estimated Time: {task_index['estimated_hours']} hours\n"
    summary += f"- Created: {task_index['created']}\n"
    summary += f"- Closed: {datetime.now().isoformat()}\n"
    
    return summary

def extract_lessons_learned(completed_tasks: List[Dict], expert_contexts: List[str]) -> List[str]:
    """Extract reusable lessons from session work"""
    lessons = []
    
    # Analyze completed tasks for patterns
    for task in completed_tasks:
        if task.get('expert', {}).get('type') == 'cardano_expert':
            if 'CBOR' in task.get('name', ''):
                lessons.append("CBOR parsing requires extensive error handling for malformed data")
        
        if task.get('expert', {}).get('type') == 'redis_expert':
            lessons.append("Redis TTL should match JWT expiry to prevent orphaned sessions")
    
    # In production, would analyze expert context files for insights
    # For now, return found lessons
    return lessons

def update_claude_md(session_id: str, feature: str, lessons: List[str]):
    """Update CLAUDE.md with lessons learned"""
    with open("docs/CLAUDE.md", 'r') as f:
        content = f.read()
    
    # Find Accumulated Knowledge Base section
    kb_section = f"""
### Session History
{session_id}_{feature.lower().replace(' ', '_')}:
  date: {datetime.now().strftime('%Y-%m-%d')}
  key_insights:
"""
    
    for lesson in lessons:
        kb_section += f'    - "{lesson}"\n'
    
    # Clear current session
    content = re.sub(r'current_session_id:\s*\d+', 'current_session_id: null', content)
    
    # Add session history (would need proper YAML manipulation in production)
    # For now, just append before the end
    if "Session History" in content:
        # Insert after Session History marker
        content = content.replace("Session History", f"Session History\n{kb_section}")
    
    with open("docs/CLAUDE.md", 'w') as f:
        f.write(content)

def main():
    try:
        # Get current session
        session_id = get_current_session()
        if not session_id:
            print("❌ No active session found")
            sys.exit(1)
        
        print(f"📦 Closing session {session_id}...")
        
        # Load task index
        task_index = load_task_index(session_id)
        
        # Gather completed work
        completed_tasks = gather_completed_tasks(session_id, task_index)
        expert_contexts = gather_expert_contexts(session_id)
        
        # Generate summary
        summary = generate_session_summary(session_id, task_index, completed_tasks)
        summary_file = f"docs/session_context/{session_id}/session_summary.md"
        with open(summary_file, 'w') as f:
            f.write(summary)
        
        # Extract lessons
        lessons = extract_lessons_learned(completed_tasks, expert_contexts)
        
        # Update CLAUDE.md
        update_claude_md(session_id, task_index['feature'], lessons)
        
        # Mark session as closed
        general_context_file = f"docs/session_context/{session_id}/general_context.md"
        if os.path.exists(general_context_file):
            with open(general_context_file, 'a') as f:
                f.write(f"\n\n## Session Closed\nClosed at: {datetime.now().isoformat()}\n")
        
        print(f"✅ Session {session_id} closed successfully")
        print(f"📄 Summary saved to {summary_file}")
        print(f"📚 {len(lessons)} lessons added to CLAUDE.md")
        
    except Exception as e:
        print(f"❌ Error closing session: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()