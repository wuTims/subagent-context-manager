# WIP README
- Still a WIP, mostly just jotting down ideas and keeping track of currently planned structure.

## Purpose
Creating a mroe defined sub-agent workflow that manages context in a lean manner. The general idea is to be able to break down tasks to be as isolated as possible. In this way, we can have expert sub-agents easily create core implementation details that can then be passed back to the Main agent. The Main agent only needs to read the output produced by the sub-agents and can still maintain a strong understand of the current session context. Once the proposed session focus is complete, we can initiate another sub-agent flow to take all of the generated contexts, summarize the implementation, and add to the overall Knowledge Bank in CLAUDE.md. We also maintain a core_modules folder that contains context files of every implemented core module separated by domain. This is an attempt to ensure Claude always has context of the already implemented core modules and doesn't implement code that breaks them or doesn't use them. 

## Proposed Folder Strucutre
project-root/
├── docs/
│   ├── main_architecture.md                     # Core architecture document
│   ├── CLAUDE.md                                # Project configuration with Knowledge Base
│   │
│   ├── commands/                                # Claude Code command definitions
│   │   ├── new_session.md
│   │   ├── next_task.md                        # NEW: Load next task
│   │   ├── complete_task.md                    # NEW: Mark task complete
│   │   ├── session_status.md
│   │   ├── session_close.md
│   │   ├── set_rework.md
│   │   ├── update_core_module.md
│   │   └── invoke_expert.md
│   │
│   ├── templates/                               # Template files
│   │   ├── task_index.template.yaml
│   │   ├── task.template.yaml
│   │   ├── general_context.template.md
│   │   ├── session_summary.template.md
│   │   ├── task_review.template.md
│   │   └── task_test.template.md
│   │
│   ├── core_modules/                           # Master list of interfaces/types per domain
│   │   └── <domain>/
│   │       └── context.md                      # All defined interfaces, types, data models
│   │
│   ├── session_context/                        # Per-session high-level context
│   │   └── <session_id>/
│   │       ├── general_context.md              # Session overview and goals
│   │       ├── task_index.yaml                 # Lightweight task tracker
│   │       ├── tasks/                          # Individual task files
│   │       │   ├── 001_<task_name>.yaml
│   │       │   ├── 002_<task_name>.yaml
│   │       │   └── ...
│   │       └── session_summary.md              # Created by session_close
│   │
│   ├── task_context/                           # Per-session implementation details
│   │   └── <session_id>/
│   │       └── expert/                         # Expert subagent analyses
│   │           ├── cardano_impl_context.md
│   │           ├── auth_impl_context.md
│   │           ├── sync_impl_context.md
│   │           ├── defi_impl_context.md
│   │           ├── prisma_impl_context.md
│   │           └── redis_impl_context.md
│   │
│   ├── reviews/                                # Code review documentation
│   │   └── <session_id>/
│   │       ├── task_<id>_<name>_review.md     
│   │       └── session_review_summary.md       
│   │
│   └── testing/                                # Test scenario documentation
│       └── <session_id>/
│           ├── task_<id>_<name>_test.md        
│           ├── mocking_requirements.md         
│           └── session_test_summary.md         
│
└── src/                                        # [existing source code structure]

## Flow Diagram
```mermaid
graph TD
    Start([HITL: Start Feature]) --> NS[/new_session feature-name]
    NS --> TB[Task Breakdown Subagent]
    
    TB --> |Analyzes| ARCH[main_architecture.md]
    TB --> |Analyzes| CTX[session & core contexts]
    TB --> |Produces| TBD[Task Breakdown with Dependencies]
    
    TBD --> MA[Main Agent Creates running_context.md]
    MA --> |Identifies Expert Tasks| EXP{Expert Analysis Needed?}
    
    EXP -->|Yes| DE[Domain Expert Subagent]
    DE --> |Creates| IMP[domain_impl_context.md]
    IMP --> |Updates| RC[running_context.md with references]
    
    EXP -->|No| IMPL[Main Agent Implements Task]
    RC --> IMPL
    
    IMPL --> |Commits Code| GIT[Git Commit]
    GIT --> UCM[/update_core_module]
    UCM --> |Updates| CORE[core_modules/domain/context.md]
    
    CORE --> REV[Code Reviewer Subagent]
    REV --> |Creates| RVW[reviews/session/task_review.md]
    
    RVW --> CHK{Issues Found?}
    CHK -->|Yes| RW[/set_rework flag]
    RW --> |Re-analyze| DE
    
    CHK -->|No| TEST[Automation Tester Subagent]
    TEST --> |Creates| TST[testing/session/task_test.md]
    
    TST --> NEXT{More Tasks?}
    NEXT -->|Yes| MA
    NEXT -->|No| SC[/session_close]
    
    SC --> SCA[Session Close Subagent]
    SCA --> |Updates| CLAUDE[CLAUDE.md Knowledge Base]
    SCA --> |Creates| SUM[session_summary.md]
```

## General Flow Chart
┌─────────────────────────────────────────────────────────────┐
│                     INITIALIZATION PHASE                      │
├─────────────────────────────────────────────────────────────┤
│ 1. HITL triggers /new_session                                │
│ 2. Task Breakdown Subagent analyzes feature requirements     │
│ 3. Produces granular task list with:                         │
│    - Dependencies                                            │
│    - Context requirements                                    │
│    - Expert subagent needs                                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    IMPLEMENTATION PHASE                       │
├─────────────────────────────────────────────────────────────┤
│ For each task:                                               │
│ 1. Main Agent reads task from running_context                │
│ 2. IF expert needed:                                         │
│    - Domain Expert creates implementation context            │
│    - Updates running_context with reference                  │
│ 3. Main Agent implements using expert guidance               │
│ 4. Incremental validation (build, lint)                      │
│ 5. Commit with structured message                            │
│ 6. Update core_modules with new interfaces                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                      REVIEW PHASE                            │
├─────────────────────────────────────────────────────────────┤
│ 1. Code Reviewer analyzes implementation                     │
│ 2. Creates review document                                   │
│ 3. IF issues found:                                          │
│    - Set rework flag                                         │
│    - Return to Implementation Phase                          │
│ 4. ELSE:                                                     │
│    - Automation Tester creates test scenarios                │
│    - Identifies mocking requirements                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                      SYNTHESIS PHASE                         │
├─────────────────────────────────────────────────────────────┤
│ 1. All tasks complete                                        │
│ 2. HITL triggers /session_close                              │
│ 3. Session Close Subagent:                                   │
│    - Synthesizes all work                                    │
│    - Extracts lessons learned                                │
│    - Updates CLAUDE.md knowledge base                        │
│    - Creates session summary                                 │
└─────────────────────────────────────────────────────────────┘
## Commands
### Session Management

/new_session - Initialize new development session with incremented ID
/session_status - Display current session progress and task completion
/session_close - Close session and synthesize learnings into CLAUDE.md

### Task Management

/create_task - Add new task to running_context with dependencies
/set_rework - Flag task for re-analysis after failed implementation
/mark_complete - Mark task as complete and trigger review if needed

### Context Management

/update_core_module - Add interfaces/types to core_modules/<domain>/context.md
/synthesize_experts - Combine multiple expert contexts for cross-domain task

## Subagents
### Task Breakdown Subagent
Purpose: Analyze feature requirements and create granular task breakdown
Context Files:

docs/main_architecture.md
docs/session_context/<current>/general_context.md
docs/core_modules/*/context.md
CLAUDE.md

### Domain Expert Subagents
Purpose: Provide detailed implementation guidance for domain-specific tasks
Types: auth_expert, cardano_expert, sync_expert, defi_expert, prisma_expert, redis_expert
Context Files:

docs/main_architecture.md
docs/core_modules/<domain>/context.md
CLAUDE.md (lessons learned section)
Specific task definition from running_context

### Code Reviewer Subagent
Purpose: Review implemented code against requirements and best practices
Context Files:

docs/task_context/<session>/running_context.md
docs/session_context/<session>/general_context.md
docs/main_architecture.md
Recent git commits
CLAUDE.md

### Automation Tester Subagent
Purpose: Generate test scenarios and identify mocking requirements
Context Files:

docs/task_context/<session>/running_context.md
docs/reviews/<session>/task_<name>_review.md
Recent git commits
docs/core_modules/<domain>/context.md

### Session Close Subagent
Purpose: Synthesize session work into executive summary and lessons learned
Context Files:

docs/task_context/<session>/*
docs/session_context/<session>/general_context.md
docs/reviews/<session>/*
docs/testing/<session>/*

## WIP Consistent Output Format Definition
### For Expert Subagents
# Expert Subagent Output Instructions

## MANDATORY OUTPUT FORMAT

You MUST append to: `task_context/[session_id]/expert/[your_expert_type]_impl_context.md`
Use this EXACT format:
## Task [task_id]: [task_name]

### Implementation Approach
1. [Step 1]
2. [Step 2]
3. [Step 3]

### Code Structure
```typescript
// Exact imports needed
import { X } from 'y';

// Class/function skeleton
export class ServiceName {
  // Constructor with dependencies
  
  // Method signatures
}
```
### Specific Patterns

Pattern Name: [How to implement]
Library Usage: [Exact methods and versions]

Error Handling

ErrorType1: [How to handle]
ErrorType2: [How to handle]

Testing Requirements
Must Test:

[Test case 1]
[Test case 2]

### Mock Requirements:

[Service]: Use [mock approach]

### Gotchas
⚠️ [Common mistake to avoid]
⚠️ [Performance consideration]

### VALIDATION
After writing, verify:
☐ Section header includes task_id
☐ All code blocks have language tags
☐ Specific library versions mentioned
☐ No vague instructions
For Session Close Subagent
markdown# Session Close Subagent Instructions

## MANDATORY OUTPUTS

### OUTPUT 1: session_summary.md
Create at: `session_context/[session_id]/session_summary.md`

## Session Summary: [session_id]_[feature_name]

## Executive Summary
[2-3 sentences of what was accomplished]

### Tasks Completed
- **[task_id]: [task_name]**
  - Deliverable: [what was created]
  - Status: [completed|rework|pending]

### Tasks Remaining
- [task_id]: [task_name] - [reason not completed]

### Key Technical Decisions
- [Decision 1 and rationale]
- [Decision 2 and rationale]

### Metrics
- Planned: [X] tasks, [Y] hours
- Completed: [X] tasks, [Y] hours
- Completion Rate: [%]

### Recommendations for Next Session
1. [Recommendation 1]
2. [Recommendation 2]
OUTPUT 2: CLAUDE.md Update
Append to the ## 📚 Accumulated Knowledge Base section:
yaml### Session History
[session_id]_[feature_name]:
  date: [YYYY-MM-DD]
  key_insights:
    - "[Reusable insight 1]"
    - "[Reusable insight 2]"
    - "[Reusable insight 3]"
OUTPUT 3: Status Updates

Set current_session_id: null in CLAUDE.md
Add session_status: closed to general_context.md

# TODO
1. Define rest of sub-agents
    - Need to ensure the sub-agents have the same instructions for consistent output format
    - Should have similar Goals, Rules, Outputs
2. Review overall flow
3. Fill out docs/ structure
4. Have Claude review design
5. Test flow

