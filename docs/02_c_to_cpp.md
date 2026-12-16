# C → C++: What Actually Changed?

## Early C implementation

eAthena's historical documentation identifies the emulator as written in C.

A simplified source tree looked conceptually like:

```text
src/
  login/
  char/
  map/
  common/
  battle/
  script/
```

The exact directory names vary by revision, but the architectural separation is the useful concept.

### Why C?

C was practical for:

- portability;
- predictable memory layout;
- networking;
- low-level packet manipulation;
- relatively small runtime overhead;
- mature GCC/MinGW tooling.

## C compilation

A simplified build pipeline is:

```text
foo.c
  |
  | C compiler
  v
foo.o
  |
  | linker
  v
map-server
```

With multiple modules:

```text
battle.c ─┐
map.c ────┤
script.c ─┤──> object files ──> map-server executable
clif.c ───┤
pc.c ─────┘
```

## The C-like script language

The server's script language borrowed familiar programming concepts:

```text
if (...)
set ...
callfunc(...)
end;
```

But this does not mean the script was passed through GCC.

The server reads script text and its own script parser translates it into an internal representation executed by the map server.

## C++ transition

Modern descendants such as rAthena use C++.

C++ adds:

- classes;
- templates;
- stronger abstraction;
- namespaces;
- RAII;
- standard-library containers;
- better organization of larger codebases.

A modernized conceptual source tree may look like:

```text
src/
  char/
  login/
  map/
  common/
  custom/
  map/
    script.cpp
    script.hpp
```

## C++ compilation

Conceptually:

```text
foo.cpp
  |
  | C++ compiler
  v
foo.o
  |
  | linker
  v
map-server
```

## What did NOT happen?

The change from C to C++ did not mean:

```text
NPC script -> C++ source
```

Instead:

```text
C implementation -> C++ implementation
                       |
                       +--> still contains a script engine
                                  |
                                  +--> custom script language
```

## Three kinds of code you may encounter

### 1. Native source

Examples:

- `.c`
- `.h`
- `.cpp`
- `.hpp`

Requires a compiler/toolchain when changed.

### 2. Script source

Usually:

- `.txt`

Read by the emulator's script subsystem.

Does not normally require recompiling the emulator merely because a script changes.

### 3. Data/configuration

Examples vary by emulator generation:

- YAML;
- SQL;
- TXT;
- CSV-like tables;
- emulator-specific database files.

These are data rather than native executable source.

## Why this matters when reading old repositories

If you open an old server and see:

```c
ACMD_FUNC(...)
```

or native C/C++ structures, you are looking at emulator implementation.

If you see:

```text
prontera,150,150,4	script	Guide	...
```

you are looking at the NPC scripting layer.

They interact, but they are not the same language.
