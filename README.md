# Subagent Context Manager

> 🚧 **Work in Progress** - This project is under active development. Documentation and features are subject to change.

## 📋 Overview

A sophisticated context management system for Claude Code that enables lean, isolated task execution through specialized sub-agents. The system maintains comprehensive context awareness while allowing expert agents to work independently, passing only essential information back to the main orchestrator.

### Core Concept

Break down complex tasks into isolated, manageable units that can be handled by specialized sub-agents. Each agent maintains its own context window, preventing contamination and ensuring the main agent retains a clear understanding of the overall session without information overload.

## 🎯 Purpose

- **Lean Context Management**: Isolate task contexts to prevent information overflow
- **Expert Specialization**: Deploy domain-specific sub-agents for targeted implementation
- **Knowledge Persistence**: Automatically synthesize and store learnings in a central knowledge base
- **Module Awareness**: Maintain comprehensive understanding of implemented core modules to prevent breaking changes

## 📁 Project Structure

```
project-root/
├── docs/
│   ├── main_architecture.md                # Core architecture document
│   ├── CLAUDE.md                           # Project configuration with Knowledge Base
│   │
│   ├── commands/                           # Claude Code command definitions
│   │   ├── new_session.md                  # Initialize new session
│   │   ├── next_task.md                    # Load next task
│   │   ├── complete_task.md                # Mark task complete
│   │   ├── session_status.md               # Check progress
│   │   ├── session_close.md                # Close and synthesize
│   │   ├── set_rework.md                   # Flag for rework
│   │   ├── update_core_module.md           # Update module registry
│   │   └── invoke_expert.md                # Call specialized agent
│   │
│   ├── templates/                          # Reusable templates
│   │   ├── task_index.template.yaml
│   │   ├── task.template.yaml
│   │   ├── general_context.template.md
│   │   ├── session_summary.template.md
│   │   ├── task_review.template.md
│   │   └── task_test.template.md
│   │
│   ├── core_modules/                       # Module interface registry
│   │   └── <domain>/
│   │       └── context.md                  # Interfaces, types, data models
│   │
│   ├── session_context/                    # High-level session data
│   │   └── <session_id>/
│   │       ├── general_context.md          # Overview and goals
│   │       ├── task_index.yaml             # Task tracker
│   │       ├── tasks/                      # Individual task files
│   │       │   └── XXX_<task_name>.yaml
│   │       └── session_summary.md          # Final synthesis
│   │
│   ├── task_context/                       # Implementation details
│   │   └── <session_id>/
│   │       └── expert/                     # Expert analyses
│   │           ├── cardano_impl_context.md
│   │           ├── auth_impl_context.md
│   │           ├── sync_impl_context.md
│   │           ├── defi_impl_context.md
│   │           ├── prisma_impl_context.md
│   │           └── redis_impl_context.md
│   │
│   ├── reviews/                            # Code review artifacts
│   │   └── <session_id>/
│   │       ├── task_<id>_<name>_review.md
│   │       └── session_review_summary.md
│   │
│   └── testing/                            # Test documentation
│       └── <session_id>/
│           ├── task_<id>_<name>_test.md
│           ├── mocking_requirements.md
│           └── session_test_summary.md
│
└── src/                                    # Source code
```

## 🔄 Workflow

### Visual Flow Diagram

```mermaid
graph TD
    Start([HITL: Start Feature]) --> NS[new_session feature-name]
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
    GIT --> UCM[update_core_module]
    UCM --> |Updates| CORE[core_modules/domain/context.md]
    
    CORE --> REV[Code Reviewer Subagent]
    REV --> |Creates| RVW[reviews/session/task_review.md]
    
    RVW --> CHK{Issues Found?}
    CHK -->|Yes| RW[set_rework flag]
    RW --> |Re-analyze| DE
    
    CHK -->|No| TEST[Automation Tester Subagent]
    TEST --> |Creates| TST[testing/session/task_test.md]
    
    TST --> NEXT{More Tasks?}
    NEXT -->|Yes| MA
    NEXT -->|No| SC[session_close]
    
    SC --> SCA[Session Close Subagent]
    SCA --> |Updates| CLAUDE[CLAUDE.md Knowledge Base]
    SCA --> |Creates| SUM[session_summary.md]
```

### Workflow Phases

#### 1️⃣ Initialization Phase
- Human triggers `/new_session` with feature name
- Task Breakdown Subagent analyzes requirements
- Produces granular task list with dependencies and context requirements

#### 2️⃣ Implementation Phase
For each task:
1. Main Agent reads task from running context
2. If expert needed → Domain Expert creates implementation context
3. Main Agent implements using expert guidance
4. Incremental validation (build, lint)
5. Commit with structured message
6. Update core modules with new interfaces

#### 3️⃣ Review Phase
1. Code Reviewer analyzes implementation
2. Creates review document
3. If issues found → Set rework flag and return to Implementation
4. Else → Automation Tester creates test scenarios

#### 4️⃣ Synthesis Phase
1. All tasks complete
2. Human triggers `/session_close`
3. Session Close Subagent:
   - Synthesizes all work
   - Extracts lessons learned
   - Updates CLAUDE.md knowledge base
   - Creates session summary

## 🛠 Commands

### Session Management
| Command | Description |
|---------|-------------|
| `/new_session` | Initialize new development session |
| `/session_status` | Display current progress and task completion |
| `/session_close` | Close session and synthesize learnings |

### Task Management
| Command | Description |
|---------|-------------|
| `/next_task` | Load next task from queue |
| `/complete_task` | Mark task as complete |
| `/set_rework` | Flag task for re-analysis |
| `/invoke_expert` | Call specialized sub-agent |

### Context Management
| Command | Description |
|---------|-------------|
| `/update_core_module` | Add interfaces/types to core modules |
| `/synthesize_experts` | Combine multiple expert contexts |

## 🤖 Sub-agents

### Task Breakdown Subagent
**Purpose**: Analyze feature requirements and create granular task breakdown

**Context Files**:
- `docs/main_architecture.md`
- `docs/session_context/<current>/general_context.md`
- `docs/core_modules/*/context.md`
- `CLAUDE.md`

### Domain Expert Subagents
**Purpose**: Provide detailed implementation guidance for domain-specific tasks

**Types**: 
- `auth_expert`
- `cardano_expert`
- `sync_expert`
- `defi_expert`
- `prisma_expert`
- `redis_expert`

**Context Files**:
- `docs/main_architecture.md`
- `docs/core_modules/<domain>/context.md`
- `CLAUDE.md` (lessons learned section)
- Task definition from running context

### Code Reviewer Subagent
**Purpose**: Review implemented code against requirements and best practices

**Context Files**:
- `docs/task_context/<session>/running_context.md`
- `docs/session_context/<session>/general_context.md`
- `docs/main_architecture.md`
- Recent git commits
- `CLAUDE.md`

### Automation Tester Subagent
**Purpose**: Generate test scenarios and identify mocking requirements

**Context Files**:
- `docs/task_context/<session>/running_context.md`
- `docs/reviews/<session>/task_<name>_review.md`
- Recent git commits
- `docs/core_modules/<domain>/context.md`

### Session Close Subagent
**Purpose**: Synthesize session work into executive summary and lessons learned

**Context Files**:
- `docs/task_context/<session>/*`
- `docs/session_context/<session>/general_context.md`
- `docs/reviews/<session>/*`
- `docs/testing/<session>/*`

## 📝 Output Format Specifications

### Expert Subagent Output Format

Expert subagents must append to: `task_context/[session_id]/expert/[expert_type]_impl_context.md`

```markdown
## Task [task_id]: [task_name]

### Implementation Approach
1. [Step 1]
2. [Step 2]
3. [Step 3]

### Code Structure
\```typescript
// Exact imports needed
import { X } from 'y';

// Class/function skeleton
export class ServiceName {
  // Constructor with dependencies
  // Method signatures
}
\```

### Specific Patterns
- **Pattern Name**: [How to implement]
- **Library Usage**: [Exact methods and versions]

### Error Handling
- **ErrorType1**: [How to handle]
- **ErrorType2**: [How to handle]

### Testing Requirements
**Must Test**:
- [Test case 1]
- [Test case 2]

**Mock Requirements**:
- [Service]: Use [mock approach]

### Gotchas
⚠️ [Common mistake to avoid]
⚠️ [Performance consideration]
```

### Session Close Subagent Output Format

#### Output 1: Session Summary
Location: `session_context/[session_id]/session_summary.md`

```markdown
# Session Summary: [session_id]_[feature_name]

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
```

#### Output 2: CLAUDE.md Update
Append to the `## Accumulated Knowledge Base` section:

```yaml
### Session History
[session_id]_[feature_name]:
  date: [YYYY-MM-DD]
  key_insights:
    - "[Reusable insight 1]"
    - "[Reusable insight 2]"
    - "[Reusable insight 3]"
```

## TODO

- [ ] Define remaining sub-agents with consistent output formats
- [ ] Ensure all sub-agents have similar Goals, Rules, and Outputs structure
- [ ] Review overall workflow for completeness
- [ ] Populate docs/ structure with templates
- [ ] Have Claude review the design
- [ ] Test complete workflow end-to-end

## Getting Started

1. Clone the repository
2. Set up the folder structure as outlined above
3. Configure CLAUDE.md with your project specifics
4. Initialize your first session with `/new_session`
5. Follow the workflow phases for development

---
