class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.hash_table = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.hash_table:
            return -1

        node = self.hash_table[key]

        self.remove(node)
        self.add_node_to_tail(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.hash_table:
            node = self.hash_table[key]
            node.value = value

            self.remove(node)
            self.add_node_to_tail(node)
            return

        if self.size == self.capacity:
            lru_node = self.head.next
            self.remove(lru_node)
            del self.hash_table[lru_node.key]
        
        node = Node(key, value)
        self.hash_table[key] = node
        self.add_node_to_tail(node)

    def remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

        node.next = None
        node.prev = None
        self.size -= 1

    def add_node_to_tail(self, node: Node) -> None:
        last = self.tail.prev

        last.next = node
        node.prev = last

        node.next = self.tail
        self.tail.prev = node
        self.size += 1


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
