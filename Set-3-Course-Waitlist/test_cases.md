# Test cases

| Check | Expected result |
|---|---|
| Duplicate registrations | Same learner/course pair counted once |
| Waitlist order | Score desc, registration time asc, learner ID asc |
| Heap | Promotions follow the same priority order |
| Comparator | Matches the key-based sorted order |
| Generator | Eligible learners are yielded one at a time |
| Prerequisites | Missing courses are reported using set difference |
