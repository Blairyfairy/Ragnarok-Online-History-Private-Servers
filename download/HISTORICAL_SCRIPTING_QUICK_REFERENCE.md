# Historical Scripting Quick Reference

## 2004 mental model

```text
eAthena C source
       |
       +--> map server
               |
               +--> script engine
                       |
                       +--> NPC .txt files
```

## Modern mental model

```text
rAthena C++ source
       |
       +--> map server
               |
               +--> script engine
                       |
                       +--> NPC script files
```

## What changes

### Native side

```text
C → C/C++ → C++
```

### Script side

```text
C-like Ragnarok DSL
       |
       +--> more commands/features over time
       |
       +--> still a separate DSL
```

## Practical rule

If you are editing:

```text
src/*.c
src/*.cpp
```

you are probably changing the native emulator.

If you are editing:

```text
npc/*.txt
script/*.txt
```

you are probably changing the script layer.

Always verify the exact repository layout.
