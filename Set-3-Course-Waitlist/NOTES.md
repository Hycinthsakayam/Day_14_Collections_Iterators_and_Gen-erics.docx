# Notes

- A registration is a duplicate when learner ID and course match.
- The final order is score descending, earlier registration first, then learner ID.
- The heap uses negative score because Python's `heapq` is a min-heap.
- `RankedLearner` demonstrates comparator-style ordering with `total_ordering`.
- The generator yields eligible learners lazily rather than building another list.
- A `frozenset` stores mandatory prerequisites. Set operations show missing and additional completed courses.
