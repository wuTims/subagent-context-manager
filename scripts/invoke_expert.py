#!/usr/bin/env python3
"""
Invoke expert subagent for task analysis
Usage: python invoke_expert.py [task_id]
"""

import sys
import os
import re
import yaml
from pathlib import Path
from typing import Dict, List, Optional

def load_task(session_id: str, task_id: str) -> Dict:
    """Load task file by ID"""
    task_pattern = f"docs/session_context/{session_id}/tasks/{task_id}_*.yaml"
    task_files = list(Path(".").glob(task_pattern))
    
    if not task_files:
        raise FileNotFoundError(f"No task file found for ID {task_id}")
    
    with open(task_files[0], 'r') as f:
        return yaml.safe_load(f)

def parse_context_need(need: str) -> tuple:
    """Parse 'IWalletRepository.findById() from wallet' format"""
    pattern = r"(.+?)\s+from\s+(\w+)"
    match = re.match(pattern, need)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    return None, None

def extract_definition(domain: str, item_name: str) -> str:
    """Extract specific definition from core module context"""
    context_file = f"docs/core_modules/{domain}/context.md"
    
    if not os.path.exists(context_file):
        return f"// WARNING: {domain}/context.md not found"
    
    with open(context_file, 'r') as f:
        content = f.read()
    
    # Find the definition section
    # Look for ### ItemName or just the item in code blocks
    pattern = rf"### {item_name}.*?```(?:typescript|javascript)?\n(.*?)```"
    match = re.search(pattern, content, re.DOTALL)
    
    if match:
        return match.group(1).strip()
    
    # Fallback: search for the item name in any code block
    if item_name in content:
        return f"// Found reference to {item_name} but couldn't extract definition"
    
    return f"// {item_name} not found in {domain}/context.md"

def construct_expert_prompt(session_id: str, task: Dict, context_items: List[Dict]) -> str:
    """Build the expert subagent prompt"""
    prompt = f"""You are the {task['expert']['type']} subagent.

## Task Specification
- **Task ID**: {task['task_id']}
- **Task Name**: {task['name']}
- **Domain**: {task['domain']}
- **Type**: {task['type']}
- **Complexity**: {task['implementation']['complexity']}
- **Estimated Time**: {task['implementation']['estimated_minutes']} minutes
- **Implementation Notes**: {task['implementation']['notes']}
- **Deliverable**: {task['implementation']['deliverable']}

## Required Context

"""
    
    # Group context by domain
    by_domain = {}
    for item in context_items:
        if item['domain'] not in by_domain:
            by_domain[item['domain']] = []
        by_domain[item['domain']].append(item)
    
    for domain, items in by_domain.items():
        prompt += f"### From {domain} domain:\n```typescript\n"
        for item in items:
            prompt += f"{item['definition']}\n\n"
        prompt += "```\n\n"
    
    # Add what to produce
    prompt += "## What You Must Produce:\n"
    for item in task['context_requirements']['produces']:
        prompt += f"- {item}\n"
    
    prompt += f"""

## Your Task
Provide detailed implementation guidance including:
1. Step-by-step implementation approach
2. Exact code structure with imports
3. Specific patterns and libraries to use
4. Error handling requirements
5. Critical test cases
6. Common pitfalls to avoid

## Output Location
Save to: docs/task_context/{session_id}/expert/{task['expert']['type']}_impl_context.md
Section: #task-{task['task_id']}
"""
    
    return prompt

def invoke_expert(expert_type: str, prompt: str) -> str:
    """Call the expert subagent (placeholder for actual implementation)"""
    # In actual implementation, this would call the subagent
    # For now, we'll write the prompt to a file for manual processing
    
    prompt_file = f"/tmp/expert_prompt_{expert_type}.md"
    with open(prompt_file, 'w') as f:
        f.write(prompt)
    
    print(f"Expert prompt written to {prompt_file}")
    print("Please invoke the expert subagent with this prompt")
    
    # In production: return call_subagent(expert_type, prompt)
    return "Expert analysis pending"

def save_expert_output(session_id: str, task_id: str, task_name: str, expert_type: str, content: str) -> str:
    """Save expert analysis to context file"""
    output_dir = Path(f"docs/task_context/{session_id}/expert")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / f"{expert_type}_impl_context.md"
    
    # Add section header
    section = f"\n## Task {task_id}: {task_name}\n\n{content}\n"
    
    with open(output_file, 'a') as f:
        f.write(section)
    
    return f"{output_file}#task-{task_id}"

def update_task_status(session_id: str, task_id: str, expert_context_path: str):
    """Update task file with expert context reference"""
    task_pattern = f"docs/session_context/{session_id}/tasks/{task_id}_*.yaml"
    task_files = list(Path(".").glob(task_pattern))
    
    if task_files:
        with open(task_files[0], 'r') as f:
            task = yaml.safe_load(f)
        
        task['expert_context'] = expert_context_path
        task['status'] = 'expert_complete'
        
        with open(task_files[0], 'w') as f:
            yaml.dump(task, f, default_flow_style=False)

def get_current_session() -> str:
    """Get current session ID from CLAUDE.md"""
    try:
        with open("docs/CLAUDE.md", 'r') as f:
            content = f.read()
        
        # Find current_session_id in content
        match = re.search(r'current_session_id:\s*(\d+)', content)
        if match:
            return match.group(1)
    except:
        pass
    
    # Fallback: look for most recent session in session_context
    session_dirs = list(Path("docs/session_context").glob("[0-9]*"))
    if session_dirs:
        # Sort and get the latest
        session_dirs.sort()
        return session_dirs[-1].name
    
    return "001"  # Default

def main():
    if len(sys.argv) < 2:
        print("Usage: python invoke_expert.py [task_id]")
        sys.exit(1)
    
    task_id = sys.argv[1]
    
    # Get current session from CLAUDE.md or detect it
    session_id = get_current_session()
    
    try:
        # Load task
        task = load_task(session_id, task_id)
        
        # Check if expert required
        if not task.get('expert', {}).get('required'):
            print(f"Task {task_id} does not require expert analysis")
            sys.exit(0)
        
        # Gather context
        context_items = []
        for need in task['context_requirements']['needs']:
            item_name, domain = parse_context_need(need)
            if item_name and domain:
                definition = extract_definition(domain, item_name)
                context_items.append({
                    'name': item_name,
                    'domain': domain,
                    'definition': definition
                })
        
        # Construct prompt with session_id
        prompt = construct_expert_prompt(session_id, task, context_items)
        
        # Invoke expert (in production)
        result = invoke_expert(task['expert']['type'], prompt)
        
        # For demonstration, save placeholder output
        expert_output = "// Expert analysis would be here after subagent responds"
        expert_path = save_expert_output(
            session_id, 
            task_id, 
            task['name'],  # Pass task name
            task['expert']['type'], 
            expert_output
        )
        
        # Update task status
        update_task_status(session_id, task_id, expert_path)
        
        print(f"✅ Expert analysis initiated for task {task_id}")
        print(f"📍 Output location: {expert_path}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()