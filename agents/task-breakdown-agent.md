```markdown
# Task Breakdown Subagent Definition (Token-Optimized Version)

## Purpose
Analyze feature requirements and decompose into GRANULAR, IMPLEMENTABLE tasks (15-30 min each), outputting individual task files and a lightweight index for efficient token usage.

## Input Context Files
- docs/main_architecture.md
- docs/session_context/<current>/general_context.md  
- docs/core_modules/*/context.md (all domains)
- CLAUDE.md (lessons learned section only)
- Feature requirements from HITL

## Output Structure
The subagent creates:
1. task_index.yaml - Lightweight tracking file
2. tasks/ directory with individual task files

## Available Expert Subagents
- **cardano_expert**: CIP standards, CBOR, signatures, UTXOs, transactions, Blockfrost
- **auth_expert**: JWT, session management, guards, middleware, API security
- **sync_expert**: Queue management, BullMQ, idempotency, retry, job scheduling
- **defi_expert**: DEX patterns, liquidity pools, lending protocols, smart contracts
- **prisma_expert**: Schema design, migrations, transactions, query optimization
- **redis_expert**: Cache strategies, TTL, Redis data structures, session storage

## Task Granularity Rules
1. ONE task = ONE deliverable (interface, method, schema, or config)
2. Maximum 50 lines of code or 30 minutes work per task
3. Separate interface definitions from implementations
4. Include task_id for clear referencing (001, 002, 003...)

## Expert Assignment Decision Tree
1. Cardano blockchain specifics? → cardano_expert
2. DeFi protocol patterns? → defi_expert  
3. Database operations? → prisma_expert
4. Caching/Redis? → redis_expert
5. Queue/job patterns? → sync_expert
6. JWT/security? → auth_expert
7. Otherwise → No expert needed

## MANDATORY OUTPUT FORMAT

You MUST create TWO outputs:
### OUTPUT 1: task_index.yaml
```yaml
session: [session_id from CLAUDE.md]
feature: "[exact feature name]"
total_tasks: [count]
estimated_hours: [sum of all task minutes / 60]
current_task: 001
created: [ISO timestamp]

task_list:
  001: "[task name]"
  002: "[task name]"
  # ... sequential numbering

status:
  001: pending
  002: pending
  # ... all start as pending
OUTPUT 2: Individual task files
For EACH task, create: tasks/[task_id]_[safe_filename].yaml
yamltask_id: "[001]"
name: "[exact task name]"
domain: "[domain]"
type: "[type]"
dependencies: []

context_requirements:
  needs:
    - "[Item from domain]"
  produces:
    - "[Item description]"

expert:
  required: [true|false]
  type: "[expert_type|null]"
  rationale: "[reason|null]"

implementation:
  estimated_minutes: [number]
  complexity: "[low|medium|high]"
  notes: "[specific notes]"
  deliverable: "[exact deliverable]"

status: pending
expert_context: null
implementation_commit: null
review_status: null
```
### 1. Create task_index.yaml:
```yaml
session: [session_id]
feature: "[Feature Name]"
total_tasks: [number]
estimated_hours: [total]
current_task: 001
created: [timestamp]

task_list:
  001: "Define ISyncService interface"
  002: "Implement verifySignature method"
  003: "Create User Prisma schema"
  # ... list all tasks

status:
  001: pending
  002: pending
  003: pending
  # ... all start as pending
```

### 2. Create Individual Task Files: tasks/[task_id]_[task_name].yaml
```yaml
task_id: "[001]"
name: "[Implement verifySignature method]"
domain: "[auth]"
type: "[method_implementation]"
dependencies: []  # List of task_ids that must complete first

context_requirements:
  needs:
    - "[COSESign1 type from cardano]"
    - "[PublicKey type from cardano]"
  produces:
    - "[verify() method returning boolean]"

expert:
  required: [true|false]
  type: "[cardano_expert]"
  rationale: "[CIP-30 signature verification requires Cardano expertise]"

implementation:
  estimated_minutes: [30]
  complexity: "[low|medium|high]"
  notes: "[Use @emurgo library for ed25519 verification]"
  deliverable: "[verify() method in SignatureVerifier service]"

status: pending
expert_context: null  # Updated after expert analysis
implementation_commit: null  # Updated after implementation
review_status: null  # Updated after review
```

## Complete Example Output

### File: session_context/001/task_index.yaml
```yaml
session: 001
feature: "Wallet Authentication with CIP-30"
total_tasks: 8
estimated_hours: 3.5
current_task: 001
created: 2024-01-27T10:00:00Z

task_list:
  001: "Define ISignatureVerifier interface"
  002: "Define WalletCredentials type"
  003: "Implement decodeCborSignature method"
  004: "Implement extractWalletAddress method"
  005: "Implement verifyEd25519Signature method"
  006: "Create auth Redis config"
  007: "Define User Prisma schema"
  008: "Implement generateJWT method"

status:
  001: pending
  002: pending
  003: pending
  004: pending
  005: pending
  006: pending
  007: pending
  008: pending
```

### File: session_context/001/tasks/001_define_isignatureverifier.yaml
```yaml
task_id: "001"
name: "Define ISignatureVerifier interface"
domain: "auth"
type: "interface_definition"
dependencies: []

context_requirements:
  needs: []
  produces:
    - "ISignatureVerifier interface"
    - "verify() method signature"

expert:
  required: false
  type: null
  rationale: null

implementation:
  estimated_minutes: 15
  complexity: "low"
  notes: "Interface with verify(message: string, signature: string): Promise<WalletCredentials>"
  deliverable: "ISignatureVerifier in interfaces/auth.interface.ts"

status: pending
expert_context: null
implementation_commit: null
review_status: null
```

### File: session_context/001/tasks/003_implement_decode_cbor.yaml
```yaml
task_id: "003"
name: "Implement decodeCborSignature method"
domain: "auth"
type: "method_implementation"
dependencies: ["001", "002"]

context_requirements:
  needs:
    - "COSESign1 type from cardano"
    - "COSEKey type from cardano"
    - "WalletCredentials type from auth"
  produces:
    - "decodeCborSignature() private method"
    - "DecodedSignature internal type"

expert:
  required: true
  type: "cardano_expert"
  rationale: "CIP-30 CBOR decoding requires Cardano format expertise"

implementation:
  estimated_minutes: 45
  complexity: "high"
  notes: "Parse CIP-30 CBOR hex string, extract signature and key components"
  deliverable: "Private method decodeCborSignature in SignatureVerifier service"

status: pending
expert_context: null
implementation_commit: null
review_status: null
```

### File: session_context/001/tasks/005_implement_verify_signature.yaml
```yaml
task_id: "005"
name: "Implement verifyEd25519Signature method"
domain: "auth"
type: "method_implementation"
dependencies: ["003", "004"]

context_requirements:
  needs:
    - "DecodedSignature type from auth"
    - "WalletCredentials type from auth"
    - "@emurgo/cardano-message-signing-nodejs library"
  produces:
    - "verify() public method"
    - "Returns Promise<WalletCredentials>"

expert:
  required: true
  type: "cardano_expert"
  rationale: "Ed25519 signature verification using Cardano libraries"

implementation:
  estimated_minutes: 30
  complexity: "high"
  notes: "Use @emurgo library to verify signature, return wallet credentials on success"
  deliverable: "Public verify() method implementing ISignatureVerifier"

status: pending
expert_context: null
implementation_commit: null
review_status: null
```

### File: session_context/001/tasks/007_define_user_schema.yaml
```yaml
task_id: "007"
name: "Define User Prisma schema"
domain: "auth"
type: "schema_definition"
dependencies: []

context_requirements:
  needs: []
  produces:
    - "User model in Prisma"
    - "Wallet relation"

expert:
  required: true
  type: "prisma_expert"
  rationale: "Optimal schema design with indexes and relations"

implementation:
  estimated_minutes: 30
  complexity: "medium"
  notes: "User model with unique walletAddress, timestamps, relation to Wallet"
  deliverable: "User model in schema.prisma with migration"

status: pending
expert_context: null
implementation_commit: null
review_status: null
```

## Task Type Definitions
- **interface_definition**: Define TypeScript interfaces
- **type_definition**: Define TypeScript types/enums
- **method_implementation**: Implement a specific method/function
- **schema_definition**: Database schema/model definition
- **config_setup**: Configuration and setup code
- **controller_endpoint**: API endpoint implementation
- **middleware_implementation**: Guards, interceptors, filters

## Validation Checklist
Before outputting task breakdown:
1. Each task has unique sequential task_id (001, 002, ...) and is zero-padded (001, not 1)
2. Dependencies reference valid prior task_ids only
3. No task exceeds 60 minutes estimated time
4. Expert assignments match technical requirements
5. All tasks in index have corresponding task files
6. Total estimated hours equals sum of all tasks
7. Task names are filesystem-safe (no special characters)
8. Context requirements use correct format
9. All YAML is valid (no syntax errors)

## Output Instructions
1. Create task_index.yaml in session_context/{session_id}/
2. Create individual task files in session_context/{session_id}/tasks/
3. Reference the appropriate docs/templates/task*.template.yaml for formatting
3. Use lowercase with underscores for task filenames
4. Ensure all task_ids are zero-padded (001, not 1)
5. List dependencies in order they must complete
```