# Script Migration Guide

## Goal

Convert an old script to a newer emulator without assuming syntax and semantics are identical.

## Step 1 — Identify the source environment

Record:

```text
source emulator:
source revision:
renewal/pre-renewal:
database format:
client era:
custom patches:
```

## Step 2 — Inventory commands

Extract every command used.

Example:

```text
mes
next
menu
getitem
warp
monster
announce
set
```

Then verify each command in the target emulator.

## Step 3 — Inventory variables

Classify variables:

```text
temporary
character
account
global
NPC-local
instance/dungeon
```

A variable with the same spelling can have different lifetime/scope semantics across systems.

## Step 4 — Check constants

Old scripts frequently depend on:

- item IDs;
- monster IDs;
- map names;
- class IDs;
- skill IDs;
- custom constants.

Use the target database/source.

## Step 5 — Check control flow

Older scripts may use:

- labels;
- `goto`;
- nested menus;
- implicit fallthrough;
- event labels.

Modernize cautiously. Preserve game behavior first, refactor second.

## Step 6 — Check timers

Timers are particularly revision-sensitive.

Verify:

- timer command;
- timer scope;
- cancellation behavior;
- character logout behavior;
- map cleanup;
- instance cleanup.

## Step 7 — Check SQL

Never assume a historical SQL query matches the modern schema.

Verify:

```text
table
column
type
connection behavior
escaping/parameterization expectations
```

## Step 8 — Test incrementally

Use this sequence:

```text
parse/load test
      ↓
NPC interaction
      ↓
quest state
      ↓
reward
      ↓
logout/login
      ↓
restart/reload
      ↓
multiple players
      ↓
edge cases
```

## Example modernization

### Older conceptual pattern

```text
set $quest,1;
if ($quest == 1) goto Complete;
```

### Modernized conceptual pattern

Prefer clear state transitions and helper functions where supported:

```text
.@state = getquest(...);
if (.@state == COMPLETE) {
    ...
}
```

The exact command is emulator/version dependent. The point is to use the target revision's quest-state facilities rather than mechanically preserving every old idiom.

## Golden rule

**Port semantics first. Port syntax second.**

A script that parses but behaves incorrectly is not successfully migrated.
