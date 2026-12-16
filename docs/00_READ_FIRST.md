# Read This First

## Three facts to remember

### 1. eAthena was historically C

The historical eAthena documentation describes the emulator as written in C.

### 2. rAthena is C++

The current rAthena project documentation describes rAthena as written in C++.

### 3. The NPC language is a separate C-like DSL

The script engine is implemented by the native server and interprets script files. The script is not simply compiled into C or C++.

## Therefore

```text
2004-ish:

       C
       ↓
   eAthena server
       ↓
  C-like script DSL
       ↓
    NPC .txt


Today:

       C++
       ↓
   rAthena server
       ↓
  C-like script DSL
       ↓
    NPC .txt
```

That is the central historical relationship this repository documents.
