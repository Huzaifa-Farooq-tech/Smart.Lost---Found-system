# Commit 1: Core Data Structures

## Purpose
This commit adds the custom data structures used by Partner 2's part of the Smart Lost and Found System. They are implemented manually using Python lists and separate chaining, rather than relying on built-in container classes for the underlying storage.

## Files
- `hash_table.py` — A separate-chaining hash table with `put()` and `get()` operations. It is used to index open items by normalized category.
- `queue_ds.py` — A FIFO queue with `enqueue()`, `dequeue()`, `is_empty()`, and `size()` operations. It supports processing pending claims in order.
- `stack_ds.py` — A LIFO stack with `push()`, `pop()`, `peek()`, and `is_empty()` operations. It stores the latest admin claim decisions during the manager workflow.

## Integration
Keep all three files together in the same project directory. The next commit adds `search_claim_manager.py`, which imports these modules by their exact filenames.

## Suggested commit message
`Add custom hash table, queue, and stack data structures`
