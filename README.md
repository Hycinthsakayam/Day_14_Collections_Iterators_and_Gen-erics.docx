# Day 14 – Collections, Iterators and Generics

This day was mostly about choosing the right collection for the job. I used the three scenarios from the assignment and kept each one in its own folder so it is easy to run and check.

## What I worked on

### Set 1 – Support Ticket Queue
The program starts with 30 tickets, removes repeated tickets from the same user with the same summary, and keeps the earliest one. It then sorts the cleaned list, processes it with a priority heap, and prints category and user counts. There is also a small custom iterator for the high-priority tickets.

### Set 2 – Retail Inventory Manager
Inventory is stored by SKU, so products can be looked up directly. The script demonstrates adding, updating and removing stock records, low-stock listing, sorting, a recent activity deque, and a generic repository used for both products and suppliers. It also includes a short integer identity/caching example.

### Set 3 – Course Waitlist
Registrations are de-duplicated and ordered by score, registration time and learner ID. A heap shows promotion order, a generator yields eligible learners one at a time, and a frozenset stores the required prerequisite courses.

## Folder contents

Each set contains `main.py` – the program, `output.txt` – output captured by running the program, `NOTES.md` – why the collection or approach was used, and `test_cases.md` – quick checks for the requirements.

## Run a set

Open the set folder in the terminal and run:

```bash
python main.py
```

The programs use Python's standard library only.

## Concepts covered

Lists, tuples, sets, dictionaries, sorting with keys, `operator.attrgetter`, `heapq`, `Counter`, `defaultdict`, `deque`, iterator protocol, generators, generics, `TypeVar`, `frozenset`, and `total_ordering`.

The data is sample data for practice. The timing and integer identity examples can vary by machine or Python implementation.
