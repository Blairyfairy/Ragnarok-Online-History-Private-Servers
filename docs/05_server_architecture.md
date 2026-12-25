# Server Architecture

## Classic three-server model

The historical eAthena architecture is commonly described as:

```text
             +----------------+
             | Login Server   |
             +-------+--------+
                     |
                     v
             +----------------+
             | Char Server    |
             +-------+--------+
                     |
                     v
             +----------------+
             | Map Server(s)  |
             +-------+--------+
                     |
                     v
                 Players
```

Each process has a different role.

## Login server

Conceptually handles:

- authentication;
- account access;
- server listing;
- connection handoff.

## Character server

Conceptually handles:

- character selection;
- character storage;
- character/account relationships;
- guild/friend/party-related persistent state depending on architecture.

## Map server

Handles the live game world:

- maps;
- players;
- monsters;
- NPCs;
- combat;
- movement;
- scripts;
- timers;
- events.

This is why NPC scripts are closely associated with the map server.

## Multiple map servers

Historical eAthena documentation describes support for multiple map-server processes.

Conceptually:

```text
                 char
                  |
        +---------+---------+
        |         |         |
      map 1     map 2     map 3
```

## Script runtime placement

The script interpreter belongs conceptually with the map-server runtime:

```text
NPC text
  ↓
parser
  ↓
script runtime
  ↓
map-server state
```

## Why this matters

A script can call a command such as:

```text
warp "prontera",150,150;
```

because the map server owns the game-world state.

A script cannot magically change a network packet protocol unless the native emulator exposes an appropriate command or hook.
