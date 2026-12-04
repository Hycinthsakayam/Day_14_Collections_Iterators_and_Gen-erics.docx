# Test cases

| Check | Expected result |
|---|---|
| Input data | 30 ticket records are loaded |
| Duplicate removal | Same user + summary keeps earliest ticket |
| Sorting | Priority desc, then creation time, then ticket number |
| Heap | Highest-priority ticket is served first |
| Counts | Category and user counts are displayed |
| Iterator | High-priority tickets can be consumed one at a time |
