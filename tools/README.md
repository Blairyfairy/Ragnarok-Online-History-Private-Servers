# Tools

## inspect_script.py

This is deliberately **not** a full Ragnarok parser.

It inventories a script so you can quickly see:

- likely commands;
- labels;
- variable-looking tokens;
- line count.

Example:

```bash
python3 tools/inspect_script.py examples/2004_style/simple_npc.txt
```

## build_example.sh

This demonstrates the difference between native C/C++ compilation and NPC scripting.

It does not build an emulator.
