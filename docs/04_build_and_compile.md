# Build and Compilation Reference

## Native source build

The general process has stayed conceptually stable:

```text
source files
    ↓
preprocessor
    ↓
compiler
    ↓
object files
    ↓
linker
    ↓
server executable
```

## Historical toolchains

Older emulator documentation commonly refers to:

- GCC;
- MinGW;
- Cygwin;
- Visual Studio;
- GNU Make;
- Autoconf/configure.

Exact compiler versions depended on the release and operating system.

Do not assume a 2004 build will compile cleanly with a current compiler without changes.

## Modern toolchains

Modern C++ emulator development commonly uses:

- GCC;
- Clang;
- MSVC;
- CMake;
- Make/Ninja;
- Git.

The exact supported combination should be taken from the target emulator's current documentation.

## C vs C++ commands

Typical examples:

```bash
gcc -c battle.c
g++ -c battle.cpp
```

Then a linker combines object files into a native executable.

These commands are illustrative only; do not treat them as a complete emulator build recipe.

## Script compilation is different

A script such as:

```text
prontera,150,150,4	script	Example	{
    mes "Hello.";
    close;
}
```

is not compiled by:

```bash
gcc example.txt
```

Instead, the map server's script subsystem parses it.

## Source change vs script change

### Change an NPC

Usually:

```text
edit script
→ restart/reload script
```

### Change native source

Usually:

```text
edit C/C++
→ compile
→ link
→ replace executable
→ restart server
```

## Historical build-system evolution

A simplified progression:

```text
2004-era
Make / configure / Visual Studio projects
        ↓
2000s
Makefiles + IDE projects
        ↓
2010s
Git/SVN transition + increasingly portable build files
        ↓
modern
CMake / Make / Ninja / IDE generators
```

The exact history differs by fork and revision.

## Build reproducibility

For historical research, record:

```text
emulator:
revision/commit:
OS:
compiler:
compiler version:
build system:
database:
database schema revision:
client compatibility target:
renewal/pre-renewal:
custom patches:
```

This prevents a common problem where someone says "this script worked in 2008" without identifying which emulator revision it targeted.
