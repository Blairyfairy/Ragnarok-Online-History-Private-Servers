# Example Build Notes

## Native C example

```bash
gcc examples/language_comparisons/c_vs_script.c -o c_example
./c_example
```

## Native C++ example

```bash
g++ examples/language_comparisons/cpp_vs_script.cpp -o cpp_example
./cpp_example
```

## NPC scripts

Do not do:

```bash
gcc npc.txt
```

Instead, place the script in the appropriate directory/configuration for the target emulator and let its script engine parse it.

## Reproducibility record

When studying historical code, create a text record:

```text
Emulator:
Commit/revision:
Branch:
OS:
Compiler:
Compiler version:
Build system:
Database:
Schema:
Client target:
Renewal:
Custom patches:
```
