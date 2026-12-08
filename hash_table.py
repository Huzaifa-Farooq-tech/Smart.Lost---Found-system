class HashTable:
    """Separate-chaining Hash Table implemented without dict as the storage."""
    def __init__(self, capacity=17):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for index, (old_key, _) in enumerate(bucket):
            if old_key == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        for stored_key, value in self.buckets[self._index(key)]:
            if stored_key == key:
                return value
        return None
