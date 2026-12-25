# Version / Family Matrix

This is a conceptual compatibility matrix, not a promise that every release has the exact characteristics listed.

| Era | Family/context | Native implementation | Script layer | Build style | Typical research interest |
|---|---|---|---|---|---|
| 2004 | early eAthena | C | custom C-like | Make/configure/IDE | original private-server architecture |
| 2005–2009 | mature eAthena | C | custom C-like | Make/IDE | classic NPC/quest patterns |
| 2010–2012 | late eAthena | C, transitional structures | custom C-like | Make/IDE | renewal and large databases |
| 2010s | Hercules | C/C++ lineage depending revision | custom Ragnarok script | modernized build systems | major independent fork |
| 2010s | rAthena | increasingly C++ | custom Ragnarok script | Make/CMake/IDE | modern descendant |
| 2020s | rAthena | C++ | custom Ragnarok script | Git + modern toolchains | active open-source development |
| 2026 | current projects | C++/fork-dependent | custom script DSL | current project toolchain | current server development |

## Do not use this table as a compatibility guarantee

The precise source language can change gradually within a branch. A repository may contain both `.c` and `.cpp` files during migration.

The most reliable method is:

```text
checkout exact revision
→ inspect source
→ inspect build files
→ inspect script parser
→ inspect documentation
```

## Client-version vs emulator-version

These are separate dimensions.

For example:

```text
client date/version
       ≠
emulator revision
       ≠
database revision
       ≠
script compatibility
```

A private server can use a relatively old client with a newer emulator, provided the relevant protocol/data compatibility is implemented.

## Renewal vs pre-renewal

This is another independent compatibility axis.

Do not assume:

```text
newer emulator = renewal
old emulator = pre-renewal
```

A modern emulator can often be configured for different gameplay models.

Always inspect the target configuration and database.
