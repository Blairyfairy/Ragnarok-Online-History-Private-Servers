# Ragnarok's C-Like Script Language

## What it is

The NPC language is a domain-specific scripting language designed around game-server operations.

It is intentionally familiar to C/C++ programmers:

- semicolons;
- braces in some constructs;
- variables;
- conditionals;
- functions;
- labels;
- arithmetic;
- boolean expressions.

But it has its own commands and runtime.

## Core mental model

```text
NPC file
   |
   v
script parser
   |
   v
internal script representation
   |
   v
map-server script runtime
   |
   +--> player
   +--> NPC
   +--> map
   +--> monster
   +--> inventory
   +--> database
```

## Typical command categories

The exact command set varies by emulator and revision.

Common categories include:

- dialogue;
- menus;
- variables;
- item operations;
- warps;
- NPC spawning;
- monster spawning;
- timers;
- map flags;
- player state;
- account/character state;
- SQL;
- functions;
- labels/events.

The current rAthena command reference is the authoritative place to check modern command availability.

## Variables

A simplified conceptual progression:

```text
.@temporary = 1;
#character = 2;
$global = 3;
```

Do not assume every emulator revision uses exactly the same variable syntax or scope rules. Always check the target emulator's documentation.

## Labels

Older and modern scripts frequently use event labels:

```text
OnInit:
    // setup
    end;

OnTouch:
    mes "Hello.";
    close;
```

Labels make event-driven NPC programming possible without a conventional `main()` function.

## Functions

A script can expose reusable logic:

```text
function script GiveStarterReward {
    getitem 501,1;
    return;
}
```

The exact syntax and supported return behavior depend on the emulator.

## Timers

Event-driven timers are especially important for dungeons:

```text
OnTimer60000:
    announce "One minute has passed.", bc_map;
    end;
```

The exact timer API differs by implementation.

## Why scripts are powerful

A server owner can create an entire event using only script and data:

```text
NPC
 |
 +-- dialogue
 +-- menu
 +-- quest state
 +-- monsters
 +-- reward
 +-- cooldown
 +-- dungeon completion
```

No native compilation is required if the required script commands already exist.

## When C++ is necessary

Native source becomes appropriate when the script layer cannot express the desired behavior.

Examples:

- new packet behavior;
- new core combat mechanics;
- new server-wide data structures;
- new script command;
- performance-critical engine behavior;
- changes to database loading;
- new map-server subsystems.

A common workflow is:

```text
Need feature
   |
   +--> existing script command can do it?
   |          |
   |         YES ---> write script
   |
   NO
   |
   +--> existing source API can expose it?
              |
             YES ---> add/modify C++
                         + script command
              |
             NO
              |
              +--> implement native subsystem
```
