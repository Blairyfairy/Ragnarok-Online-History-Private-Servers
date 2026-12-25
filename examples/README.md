# Example Scripts

All examples in this directory are **original clean-room examples** designed to illustrate concepts.

They are not copied from historical server files.

## Directories

### `2004_style/`

Demonstrates a deliberately conservative, classic command-oriented style:

- labels;
- simple variables;
- menus;
- direct item rewards;
- straightforward warps.

### `transitional/`

Demonstrates patterns that became common as scripts grew more sophisticated:

- reusable functions;
- timers;
- arrays/collections conceptually;
- event controllers.

### `modern/`

Demonstrates modern design patterns:

- state-driven quests;
- dungeon controllers;
- randomized rewards;
- separation of configuration and logic;
- defensive checks.

### `language_comparisons/`

Shows the distinction between:

```text
C/C++ native implementation
        vs
Ragnarok script DSL
```

## Compatibility note

Examples are educational templates, not guaranteed drop-in files.

Before installing any script:

1. Check the target emulator.
2. Check its exact revision.
3. Check every command.
4. Check IDs/constants.
5. Check variable scope.
6. Test on a development server.

Never paste a modern script into an old server assuming compatibility.
