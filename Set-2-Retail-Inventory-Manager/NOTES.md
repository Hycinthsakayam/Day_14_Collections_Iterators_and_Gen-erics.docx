# Notes

- A dictionary keyed by SKU makes product lookup and updates straightforward.
- The script demonstrates adding a product, changing stock, removing a product and listing items below their reorder level.
- The tuple sort key orders category ascending, stock descending and product name ascending.
- `deque(maxlen=10)` automatically keeps only the latest ten stock movements.
- `Repository[T]` is a generic container reused for both `Product` and `Supplier`.
- `total_ordering` fills in comparison methods from `__eq__` and `__lt__`.
- Integer `==` compares values; `is` compares object identity. Small-integer caching is an implementation detail.
