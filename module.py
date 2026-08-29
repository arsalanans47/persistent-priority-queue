import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class priorityItem:
    id: int
    value: str
    priority: int


class priorityQueue:
    def __init__(self, storage_path: str = "data/queue.json"):
        self._heap: list[priorityItem] = []
        self._next_id: int = 1
        self._storage_path = Path(storage_path)

        self._load()

    def _comes_before(self, first: priorityItem, second: priorityItem) -> bool:
        return (first.priority, first.id) < (second.priority, second.id)

    ### we will use the index formula
    # parent = (index - 1) // 2
    def _parent_index(self, index: int) -> int:
        return (index - 1) // 2

    # left = 2 * index + 1
    def _left_child_index(self, index: int) -> int:
        return 2 * index + 1

    # right = 2 * index + 2
    def _right_child_index(self, index: int) -> int:
        return 2 * index + 2

    def _heapify_up(self, index: int) -> None:
        while index > 0:
            parent_index = self._parent_index(index)

            if not self._comes_before(self._heap[index], self._heap[parent_index]):
                break

            self._heap[index], self._heap[parent_index] = (
                self._heap[parent_index],
                self._heap[index],
            )

            index = parent_index

    def _heapify_down(self, index: int) -> None:
        size = len(self._heap)

        while True:
            left_index = self._left_child_index(index)
            right_index = self._right_child_index(index)

            smallest_index = index

            if left_index < size and self._comes_before(
                self._heap[left_index], self._heap[smallest_index]
            ):
                smallest_index = left_index

            if right_index < size and self._comes_before(
                self._heap[right_index], self._heap[smallest_index]
            ):
                smallest_index = right_index

            if smallest_index == index:
                break

            self._heap[index], self._heap[smallest_index] = (
                self._heap[smallest_index],
                self._heap[index],
            )

            index = smallest_index

    def _heapify_all(self) -> None:
        for index in range(len(self._heap) // 2 - 1, -1, -1):
            self._heapify_down(index)

    def _load(self) -> None:
        if not self._storage_path.exists():
            self._heap = []
            self._next_id = 1
            return

        with self._storage_path.open("r", encoding="utf-8") as file:
            content = file.read().strip()

        if not content:
            self._heap = []
            self._next_id = 1
            return

        data = json.loads(content)

        self._heap = [
            priorityItem(id=item["id"], value=item["value"], priority=item["priority"])
            for item in data
        ]

        if self._heap:
            self._next_id = max(item.id for item in self._heap) + 1
        else:
            self._next_id = 1

        self._heapify_all()

    def _save(self) -> None:
        data = [
            {"id": item.id, "value": item.value, "priority": item.priority}
            for item in self._heap
        ]

        with self._storage_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def peek(self) -> priorityItem:
        if self.is_empty():
            raise IndexError("priority queue is empty")

        return self._heap[0]

    def insert(self, value: str, priority: int) -> int:
        if not isinstance(value, str):
            raise TypeError("value must be a string")
        if isinstance(priority, bool) or not isinstance(priority, int):
            raise TypeError("priority must be an integer")

        item = priorityItem(id=self._next_id, value=value, priority=priority)

        self._heap.append(item)
        self._heapify_up(len(self._heap) - 1)

        self._next_id += 1
        self._save()

        return item.id

    def is_empty(self) -> bool:
        return not self._heap

    def _max_index(self) -> int:
        if self.is_empty():
            raise IndexError("priority queue is empty")

        first_leaf = len(self._heap) // 2
        max_index = first_leaf

        for index in range(first_leaf + 1, len(self._heap)):
            if self._comes_before(self._heap[max_index], self._heap[index]):
                max_index = index

        return max_index

    def extract_min(self) -> priorityItem:
        if self.is_empty():
            raise IndexError("priority queue is empty")

        minimum = self._heap[0]

        last_item = self._heap.pop()

        if self._heap:
            self._heap[0] = last_item
            self._heapify_down(0)
        self._save()
        return minimum

    def extract_max(self) -> priorityItem:
        if self.is_empty():
            raise IndexError("priority queue is empty")

        max_index = self._max_index()
        maximum = self._heap[max_index]
        last_item = self._heap.pop()

        if max_index < len(self._heap):
            self._heap[max_index] = last_item

            parent_index = self._parent_index(max_index)

            if self._comes_before(self._heap[max_index], self._heap[parent_index]):
                self._heapify_up(max_index)
            else:
                self._heapify_down(max_index)

        self._save()
        return maximum

    def _find_index(self, item_id: int) -> int:
        for index, item in enumerate(self._heap):
            if item.id == item_id:
                return index

        raise ValueError(f"Item with id {item_id} not found in the priority queue")

    def delete(self, item_id: int) -> priorityItem:
        index = self._find_index(item_id)

        deleted_item = self._heap[index]
        last_item = self._heap.pop()

        if index < len(self._heap):
            self._heap[index] = last_item

            if index > 0:
                parent_index = self._parent_index(index)

                if self._comes_before(self._heap[index], self._heap[parent_index]):
                    self._heapify_up(index)
                else:
                    self._heapify_down(index)
            else:
                self._heapify_down(index)
        self._save()
        return deleted_item

    def update(
        self, item_id: int, value: str | None = None, priority: int | None = None
    ) -> priorityItem:
        index = self._find_index(item_id)
        item = self._heap[index]

        if value is not None:
            if not isinstance(value, str):
                raise TypeError("value must be a string")
            item.value = value

        if priority is not None:
            if isinstance(priority, bool) or not isinstance(priority, int):
                raise TypeError("priority must be an integer")

            item.priority = priority

            if index > 0:
                parent_index = self._parent_index(index)

                if self._comes_before(self._heap[index], self._heap[parent_index]):
                    self._heapify_up(index)
                else:
                    self._heapify_down(index)
            else:
                self._heapify_down(index)

        self._save()
        return item
