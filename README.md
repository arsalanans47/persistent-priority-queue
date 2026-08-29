# Persistent Priority Queue

A small Python implementation of a persistent min-heap priority queue.

This project builds a job queue where the job with the lowest priority value is executed first. I implemented a min-heap so the next job to run is always the most urgent one. When two jobs have the same priority, the tie is resolved by the smaller item ID, meaning the lower ID job is processed first.

The queue stores items in JSON format, so data survives after the program exits. When a new `priorityQueue` object is created, it automatically loads the existing JSON data, rebuilds the heap with `_heapify_all()`, and continues preserving the correct job execution order.

## Features

- Min-heap job scheduling implementation
- Jobs with the lowest priority execute first
- Equal-priority jobs are resolved by the lower ID
- Persistent storage using a JSON file
- Automatic loading from storage on object creation
- Automatic saving after insert, extract, delete, and update operations
- Stable ordering for equal priorities using item IDs
- Support for:
  - `insert`
  - `peek`
  - `extract_min`
  - `extract_max`
  - `delete`
  - `update`
  - `is_empty`

## Project Structure

```text
persistent-priority-queue/
|-- data/
|   |-- queue.json
|   `-- test_queue.json
|-- module.py
|-- test_module.py
`-- README.md
```

## How It Works

Each queue item is represented by the `priorityItem` dataclass:

```python
@dataclass
class priorityItem:
  id: int
  value: str
  priority: int
```

The queue is implemented as a min-heap for job execution. Jobs with lower `priority` values are treated as more urgent, so they are returned first by `peek()` and `extract_min()`.

If two jobs have the same priority, the job with the lower `id` comes first. This acts as the tie-breaker and ensures that equal-priority jobs are executed in ID order.

The queue stores data in JSON like this:

```json
[
  {
    "id": 1,
    "value": "Persistent Task",
    "priority": 5
  }
]
```

## Persistence

By default, the queue uses:

```text
data/queue.json
```

You can also pass a custom storage path:

```python
pq = priorityQueue("data/test_queue.json")
```

When the queue starts, it:

1. Checks whether the JSON storage file exists.
2. Loads saved items from the file.
3. Recreates `priorityItem` objects.
4. Sets the next ID to `max(existing_id) + 1`.
5. Calls `_heapify_all()` to restore heap order.

Every modifying operation saves the heap back to the JSON file.

## Usage

```python
from module import priorityQueue

pq = priorityQueue()

task_id = pq.insert("Complete assignment", 2)
pq.insert("Low priority task", 10)
pq.insert("Urgent task", 1)

print(pq.peek())
# priorityItem(id=3, value='Urgent task', priority=1)

item = pq.extract_min()
print(item)
# priorityItem(id=3, value='Urgent task', priority=1)
```

## API

### `priorityQueue(storage_path="data/queue.json")`

Creates a queue instance and loads existing data from the storage file if it exists.

```python
pq = priorityQueue()
```

### `insert(value, priority)`

Adds a new item to the queue and returns its generated ID.

```python
item_id = pq.insert("Task A", 5)
```

Rules:

- `value` must be a string
- `priority` must be an integer
- `bool` is not accepted as a priority

### `peek()`

Returns the minimum-priority item without removing it.

```python
item = pq.peek()
```

Raises `IndexError` if the queue is empty.

### `extract_min()`

Removes and returns the next job to execute, which is the item with the lowest priority value. If multiple jobs share the same priority, the lower ID job is selected first.

```python
item = pq.extract_min()
```

Raises `IndexError` if the queue is empty.

### `extract_max()`

Removes and returns the item with the highest priority value.

```python
item = pq.extract_max()
```

For equal priorities, `extract_max()` returns the item with the higher ID.

Raises `IndexError` if the queue is empty.

### `delete(item_id)`

Deletes an item by ID and returns the deleted item.

```python
deleted = pq.delete(1)
```

Raises `ValueError` if the item ID does not exist.

### `update(item_id, value=None, priority=None)`

Updates an item's value, priority, or both.

```python
updated = pq.update(1, value="Updated Task", priority=3)
```

If the priority changes, the heap is reordered automatically.

Raises:

- `ValueError` if the item ID does not exist
- `TypeError` if `value` is not a string
- `TypeError` if `priority` is not an integer

### `is_empty()`

Returns `True` if the queue has no items.

```python
if pq.is_empty():
  print("Queue is empty")
```

## Running Tests

From the `persistent-priority-queue` directory, run:

```bash
python test_module.py
```

Or:

```bash
python -m unittest test_module.py
```

The test suite covers the required operations and verifies that data persists after creating a new queue object using the same JSON storage file.

## Example: Persistence Across Objects

```python
from module import priorityQueue

pq1 = priorityQueue("data/queue.json")
item_id = pq1.insert("Persistent Task", 5)

pq2 = priorityQueue("data/queue.json")
item = pq2.peek()

print(item.id == item_id)
# True
```

Because `pq2` loads from the same JSON file, it can access the data inserted by `pq1`.

## Real-World Use Cases

Priority queues are useful whenever work must be processed by importance instead of simple insertion order. Common examples include:

- Job schedulers that run urgent tasks before lower-priority background work.
- Event-driven systems that process the next scheduled event first.
- Pathfinding algorithms such as Dijkstra's algorithm, where the next closest node is selected first.
- Customer support or incident queues where higher-severity tickets need faster handling.
- Operating system task scheduling and resource allocation.

## Notes

- This project uses only Python's standard library.
- The class names are currently written as `priorityQueue` and `priorityItem`.
