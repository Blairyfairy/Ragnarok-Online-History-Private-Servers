# Ragnarok Online Private-Server Emulator & Scripting History — 2004 to Today

**Project:** Historical and practical reference repository  
**Prepared for:** Blair Page  
**Scope:** Ragnarok Online server emulation, eAthena/Athena-derived families, C/C++ server source, and the custom C-like NPC scripting layer.

> This repository is an educational reference, not a redistribution of Gravity client files, leaked Aegis material, proprietary server source, or old commercial game assets.

## What this repository explains

This collection follows the evolution of the Ragnarok Online private-server ecosystem from the early 2000s through the modern rAthena/Hercules era:

1. What the early Athena/eAthena architecture looked like.
2. Why early emulators were primarily written in **C**.
3. How the server's C/C++ implementation relates to the **separate NPC scripting language**.
4. How eAthena's C implementation evolved into C++-based descendants such as rAthena.
5. How compilation works: source code → compiler → native server binaries.
6. How NPC scripts work: text files → parser/compiler/bytecode-like script representation → runtime execution by the map server.
7. How database formats, configuration, source layouts, and build systems changed.
8. How a historical script can be modernized without confusing script syntax with C/C++ source.
9. Original, clean-room examples in `examples/` that illustrate the concepts without copying copyrighted historical server code.

## The most important distinction

A Ragnarok emulator normally has **two different programming layers**:

```text
                SERVER IMPLEMENTATION
                ---------------------
C / C++ source
      |
      | compiler (GCC / Clang / MSVC)
      v
native login / char / map executables
      |
      +----------------------------+
                                   |
                                   v
                          SCRIPT RUNTIME
                          -------------
                     NPC/quest script text
                              |
                              v
                    parser / script compiler
                              |
                              v
                       runtime execution
                              |
                              v
                    map-server game state
```

An NPC script is **not normally "C compiled into its own language."**

The early emulator itself was written in C, while its NPC scripting engine provided a separate, intentionally C-like scripting language. Modern rAthena is written in C++ while retaining a custom Ragnarok scripting language.

The rAthena documentation explicitly describes the project as C++ today, while historical eAthena documentation describes eAthena as written in C. eAthena's historical wiki also describes its custom scripting engine as C-like. See the references in `docs/SOURCES.md`.

## Repository map

```text
.
├── README.md
├── LICENSE
├── docs/
│   ├── 01_timeline_2004_2026.md
│   ├── 02_c_to_cpp.md
│   ├── 03_script_language.md
│   ├── 04_build_and_compile.md
│   ├── 05_server_architecture.md
│   ├── 06_database_and_config_evolution.md
│   ├── 07_script_migration_guide.md
│   ├── 08_version_matrix.md
│   ├── 09_terminology.md
│   └── SOURCES.md
├── examples/
│   ├── README.md
│   ├── 2004_style/
│   │   ├── simple_npc.txt
│   │   ├── warp_and_shop.txt
│   │   └── quest_flow.txt
│   ├── transitional/
│   │   ├── functions_and_arrays.txt
│   │   ├── timers.txt
│   │   └── instance_like_flow.txt
│   ├── modern/
│   │   ├── daily_quest.txt
│   │   ├── dungeon_controller.txt
│   │   ├── random_reward.txt
│   │   └── event_instance_skeleton.txt
│   └── language_comparisons/
│       ├── c_vs_script.c
│       ├── cpp_vs_script.cpp
│       └── pseudocode_to_script.txt
├── tools/
│   ├── build_example.sh
│   ├── inspect_script.py
│   └── README.md
└── download/
    ├── HISTORICAL_SCRIPTING_QUICK_REFERENCE.md
    ├── C_TO_SCRIPT_CHEATSHEET.md
    ├── EXAMPLE_BUILD_NOTES.md
    └── STUDY_CHECKLIST.md
```

## Recommended use

If your goal is to understand an old private server and then bring its logic forward:

1. Read `docs/01_timeline_2004_2026.md`.
2. Read `docs/02_c_to_cpp.md`.
3. Read `docs/03_script_language.md`.
4. Compare the files in `examples/2004_style/` and `examples/modern/`.
5. Use `docs/07_script_migration_guide.md` when converting older scripts.
6. Consult the current rAthena command reference before deploying a script.

## Important compatibility warning

There is no single "Ragnarok script version."

Compatibility depends on at least:

- emulator family and fork;
- source revision/commit;
- renewal vs pre-renewal behavior;
- database schema;
- script command availability;
- client packet support;
- map-server configuration;
- SQL schema;
- item/monster constants;
- server-side custom modifications.

A script that looks valid can still fail because its command, constant, variable type, database field, or source implementation is different.

## Historical anchors

The documented history identifies eAthena as an English continuation/fork of Athena, with eAthena emerging in 2004. The historical eAthena archive preserves old releases and development snapshots. Modern rAthena describes itself as a continuation of eAthena and is written in C++.

This repository intentionally summarizes that history rather than bundling old emulator releases.

## Sources

See `docs/SOURCES.md` for the official/current GitHub documentation and historical references used to construct this repository.
