# Database and Configuration Evolution

## TXT vs SQL

Historical eAthena documentation describes both TXT and SQL database modes.

### TXT

Advantages:

- simple;
- easy to inspect;
- minimal external dependencies;
- convenient for experimentation.

Disadvantages:

- weaker concurrent database behavior;
- awkward for large persistent datasets;
- difficult relational querying.

### SQL

Commonly associated with MySQL/MariaDB-style deployments.

Advantages:

- relational queries;
- persistent account/character data;
- easier administration at scale;
- better integration with web/admin tooling.

## Static game data

Depending on emulator generation and fork, static data may be stored in:

- text databases;
- SQL tables;
- YAML;
- other structured files.

Modern forks have increasingly moved toward structured, machine-readable data.

## Script/database relationship

A quest may look conceptually like:

```text
script
  |
  +--> read player variable
  |
  +--> check item
  |
  +--> set quest state
  |
  +--> optionally query SQL
  |
  +--> grant item
```

The script itself should not be confused with the SQL database.

## Migration warning

Never blindly copy:

- item IDs;
- monster IDs;
- SQL column names;
- YAML keys;
- constants;
- script commands

from one emulator revision to another.

Validate them against the target repository.
