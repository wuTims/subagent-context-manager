#!/usr/bin/env python3
"""
Update core module context with new definitions
Usage: python update_core_module.py [domain] [type] [name]
"""

import sys
import os
import re
import subprocess
from pathlib import Path
from datetime import datetime
from typing import Optional

def validate_domain(domain: str) -> bool:
    """Check if domain is valid"""
    valid_domains = ['auth', 'wallet', 'blockchain', 'sync', 'parser', 'analytics']
    return domain in valid_domains

def get_section_for_type(def_type: str) -> str:
    """Map definition type to markdown section"""
    mapping = {
        'interface': '## Interfaces',
        'type': '## Types',
        'model': '## Data Models',
        'enum': '## Enums',
        'constant': '## Constants'
    }
    return mapping.get(def_type, '## Types')

def extract_from_git(name: str) -> Optional[str]:
    """Extract definition from recent git commits"""
    try:
        # Get recent changed files
        result = subprocess.run(['git', 'diff', '--name-only', 'HEAD~1'], 
                              capture_output=True, text=True)
        changed_files = result.stdout.strip().split('\n')
        
        # Search for definition in changed files
        for file in changed_files:
            if file.endswith('.ts') or file.endswith('.prisma'):
                with open(file, 'r') as f:
                    content = f.read()
                    
                # Look for the definition
                patterns = [
                    rf'export interface {name}.*?{{.*?}}',
                    rf'interface {name}.*?{{.*?}}',
                    rf'export type {name}.*?=.*?;',
                    rf'type {name}.*?=.*?;',
                    rf'model {name}.*?{{.*?}}'
                ]
                
                for pattern in patterns:
                    match = re.search(pattern, content, re.DOTALL)
                    if match:
                        return match.group(0)
    except:
        pass
    return None

def extract_from_files(domain: str, def_type: str, name: str) -> Optional[str]:
    """Search standard locations for definition"""
    search_paths = []
    
    if def_type == 'interface':
        search_paths.append(f"src/modules/{domain}/interfaces")
    elif def_type == 'type':
        search_paths.append(f"src/modules/{domain}/types")
    elif def_type == 'model':
        search_paths.append("prisma/schema.prisma")
    
    for path in search_paths:
        if os.path.exists(path):
            if os.path.isdir(path):
                for file in Path(path).glob("*.ts"):
                    with open(file, 'r') as f:
                        content = f.read()
                        if name in content:
                            # Extract the definition
                            return extract_definition_from_content(content, name)
            else:
                with open(path, 'r') as f:
                    content = f.read()
                    if name in content:
                        return extract_definition_from_content(content, name)
    
    return None

def extract_definition_from_content(content: str, name: str) -> Optional[str]:
    """Extract specific definition from file content"""
    patterns = [
        rf'export interface {name}.*?{{.*?}}',
        rf'interface {name}.*?{{.*?}}', 
        rf'export type {name}.*?=.*?;',
        rf'type {name}.*?=.*?;',
        rf'model {name}.*?{{.*?}}'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, content, re.DOTALL)
        if match:
            return match.group(0)
    return None

def ensure_context_file(domain: str):
    """Ensure core module context file exists"""
    dir_path = f"docs/core_modules/{domain}"
    file_path = f"{dir_path}/context.md"
    
    os.makedirs(dir_path, exist_ok=True)
    
    if not os.path.exists(file_path):
        template = f"""# {domain.title()} Module Context

## Interfaces

## Types

## Data Models

## Enums

## Constants

## Module Dependencies
- Imports from: []
- Exported to: []

## Last Updated
- Session: 001
- Date: {datetime.now().strftime('%Y-%m-%d')}
"""
        with open(file_path, 'w') as f:
            f.write(template)

def add_to_context(domain: str, def_type: str, name: str, definition: str):
    """Add definition to context file"""
    file_path = f"docs/core_modules/{domain}/context.md"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    section = get_section_for_type(def_type)
    
    # Check if already exists
    if f"### {name}" in content:
        print(f"Warning: {name} already exists in {domain}/context.md")
        response = input("Update existing? (y/n): ")
        if response.lower() != 'y':
            return False
    
    # Format the new entry
    entry = f"""
### {name}
```typescript
{definition}
```

Metadata:
- Added: Session 001, Task current
- File: src/modules/{domain}/{def_type}s/
- Dependencies: []
- Used by: []
"""
    
    # Find section and append
    if section in content:
        # Insert after section header
        parts = content.split(section)
        if len(parts) > 1:
            # Find next section
            next_section_pattern = r'\n## \w+'
            match = re.search(next_section_pattern, parts[1])
            if match:
                insert_pos = match.start()
                parts[1] = parts[1][:insert_pos] + entry + parts[1][insert_pos:]
            else:
                parts[1] = parts[1] + entry
            
            content = section.join(parts)
    else:
        # Section doesn't exist, add it
        content += f"\n{section}\n{entry}"
    
    with open(file_path, 'w') as f:
        f.write(content)
    
    return True

def main():
    if len(sys.argv) < 4:
        print("Usage: python update_core_module.py [domain] [type] [name]")
        sys.exit(1)
    
    domain = sys.argv[1]
    def_type = sys.argv[2]
    name = sys.argv[3]
    
    # Validate inputs
    if not validate_domain(domain):
        print(f"Error: Invalid domain: {domain}")
        print("Valid domains: auth, wallet, blockchain, sync, parser, analytics")
        sys.exit(1)
    
    # Ensure context file exists
    ensure_context_file(domain)
    
    # Try to extract definition
    definition = extract_from_git(name)
    if not definition:
        definition = extract_from_files(domain, def_type, name)
    
    if not definition:
        print(f"Error: Could not find {name} definition")
        print("Please ensure it's been implemented and committed")
        sys.exit(1)
    
    # Add to context
    if add_to_context(domain, def_type, name, definition):
        print(f"Success: Added {name} to {domain}/context.md")
        print(f"Location: docs/core_modules/{domain}/context.md")
    else:
        print("Error: Failed to add definition")
        sys.exit(1)

if __name__ == "__main__":
    main()
