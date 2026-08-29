import unittest

from module import priorityQueue


class TestPriorityQueue(unittest.TestCase):
    def setUp(self):
        self.queue_path = "data/test_queue.json"
        with open(self.queue_path, "w", encoding="utf-8") as file:
            file.write("[]")

    def test_01_queue_starts_empty(self):
        pq = priorityQueue(self.queue_path)
        self.assertTrue(pq.is_empty())

    def test_02_insert_returns_id_and_pushes_item(self):
        pq = priorityQueue(self.queue_path)

        item_id = pq.insert("Task A", 5)

        self.assertEqual(item_id, 1)
        self.assertFalse(pq.is_empty())

    def test_03_insert_generates_sequential_ids(self):
        pq = priorityQueue(self.queue_path)

        self.assertEqual(pq.insert("Task A", 5), 1)
        self.assertEqual(pq.insert("Task B", 2), 2)
        self.assertEqual(pq.insert("Task C", 8), 3)

    def test_04_peek_returns_lowest_priority_item(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 8)

        item = pq.peek()

        self.assertEqual(item.id, 2)
        self.assertEqual(item.value, "Task B")
        self.assertEqual(item.priority, 2)

    def test_05_extract_min_returns_and_removes_smallest_item(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 8)

        item = pq.extract_min()

        self.assertEqual(item.id, 2)
        self.assertEqual(item.value, "Task B")
        self.assertEqual(item.priority, 2)
        self.assertEqual(pq.peek().priority, 5)

    def test_06_extract_min_keeps_priority_order(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 10)
        pq.insert("Task B", 3)
        pq.insert("Task C", 7)
        pq.insert("Task D", 1)

        priorities = [pq.extract_min().priority for _ in range(4)]

        self.assertEqual(priorities, [1, 3, 7, 10])

    def test_07_extract_min_uses_lower_id_for_equal_priority(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 5)
        pq.insert("Task C", 5)

        self.assertEqual(pq.extract_min().id, 1)
        self.assertEqual(pq.extract_min().id, 2)
        self.assertEqual(pq.extract_min().id, 3)

    def test_08_extract_max_returns_highest_priority_item(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 8)

        item = pq.extract_max()

        self.assertEqual(item.id, 3)
        self.assertEqual(item.value, "Task C")
        self.assertEqual(item.priority, 8)

    def test_09_extract_max_uses_higher_id_for_equal_priority(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 5)
        pq.insert("Task C", 5)

        self.assertEqual(pq.extract_max().id, 3)

    def test_10_delete_returns_removed_item(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 8)

        deleted = pq.delete(2)

        self.assertEqual(deleted.id, 2)
        self.assertEqual(deleted.value, "Task B")
        self.assertEqual(deleted.priority, 2)

    def test_11_delete_removes_item_from_queue(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)

        pq.delete(1)

        with self.assertRaises(ValueError):
            pq.delete(1)

    def test_12_delete_nonexistent_id_raises_value_error(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)

        with self.assertRaises(ValueError):
            pq.delete(999)

    def test_13_update_value_changes_only_value(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Old Task", 5)

        updated = pq.update(1, value="New Task")

        self.assertEqual(updated.id, 1)
        self.assertEqual(updated.value, "New Task")
        self.assertEqual(updated.priority, 5)

    def test_14_update_priority_reorders_heap_upward(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 8)

        pq.update(3, priority=1)

        self.assertEqual(pq.peek().id, 3)
        self.assertEqual(pq.peek().priority, 1)

    def test_15_update_priority_reorders_heap_downward(self):
        pq = priorityQueue(self.queue_path)
        pq.insert("Task A", 5)
        pq.insert("Task B", 2)
        pq.insert("Task C", 1)

        pq.update(3, priority=10)

        self.assertEqual(pq.peek().id, 2)
        self.assertEqual(pq.peek().priority, 2)

    def test_data_persists_after_creating_new_queue(self):
        pq1 = priorityQueue("data/test_queue.json")

        item_id = pq1.insert("Persistent Task", 5)

        pq2 = priorityQueue("data/test_queue.json")

        item = pq2.peek()

        self.assertEqual(item.id, item_id)
        self.assertEqual(item.value, "Persistent Task")
        self.assertEqual(item.priority, 5)


if __name__ == "__main__":
    unittest.main()
