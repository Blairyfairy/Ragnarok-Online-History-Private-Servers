# C/C++ vs Ragnarok Script Cheat Sheet

| Concept | Native C/C++ | Ragnarok script |
|---|---|---|
| Build | compiler + linker | parsed by emulator |
| Typical files | `.c`, `.cpp`, `.h`, `.hpp` | `.txt` |
| Entry point | `main()` or server subsystem | NPC/event label |
| Variables | C/C++ typed variables | emulator-defined variable scopes |
| Functions | C/C++ functions/classes | script functions/commands |
| Game state | native structures/APIs | script commands exposed by server |
| Network | native packet code | only through exposed commands |
| Database | native DB library/code | SQL/script commands if supported |
| Deployment | rebuild executable | reload/restart script as supported |
| Compatibility | compiler/source dependent | emulator/revision dependent |

## Key warning

The script language is "C-like", not "C source with a different file extension."
