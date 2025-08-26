# /update_core_module Command

## Usage
/update_core_module [domain] [type] [name]

## Purpose
Add newly created interfaces, types, or models to core module context

## Script
python docs/scripts/update_core_module.py [domain] [type] [name]

## Parameters
- domain: auth | wallet | blockchain | sync | parser | analytics
- type: interface | type | model | enum | constant
- name: Name of the definition to add

## Examples
/update_core_module auth interface ISignatureVerifier
/update_core_module wallet type WalletCredentials
/update_core_module auth model User

## Returns
- Success: Confirmation with file location
- Failure: Error if definition not found or invalid domain

## Notes
- Automatically extracts definition from recent git commits or standard paths
- Creates domain context file if it doesn't exist
- Warns if definition already exists