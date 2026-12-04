# Notes

- The duplicate key is the normalised pair of user name and summary. The first-created ticket for each pair is retained.
- The sorted view uses a key of negative priority, creation time and ticket number.
- The heap stores the same ordering so the highest priority ticket is popped first; earlier tickets win ties.
- `Counter` is used for category counts and `defaultdict` for per-user counts.
- `TicketIterator` implements both `__iter__` and `__next__`, and returns selected high-priority tickets one by one.
