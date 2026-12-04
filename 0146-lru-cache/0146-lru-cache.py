class Node:
    def __init__(self, key=None, val=None, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {}

        # head.next will be LRU
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
    
    def _append(self, node):
        tail = self.tail
        prev = tail.prev

        prev.next = node
        node.prev = prev

        node.next = tail
        tail.prev = node

    def _refresh(self, node):
        self._remove(node)
        self._append(node)
    
    def _evict(self):
        lru = self.head.next
        del self.nodes[lru.key]
        self._remove(lru)

    def get(self, key: int) -> int:
        # if key in map
        #   refresh node
        #   return
        # else return -1
        if key in self.nodes:
            node = self.nodes[key]
            self._refresh(node)
            return node.val
        return -1
        
    def put(self, key: int, value: int) -> None:
        # if key in map
        #  update node val + refresh node
        #  exit
        if key in self.nodes:   
            node = self.nodes[key]
            self._refresh(node)
            node.val = value
            return

        # if capacity full
        #  evict LRU
        if len(self.nodes) == self.capacity:
            self._evict()

        # create and append node
        node = Node(key, value)
        self._append(node)
        self.nodes[node.key] = node

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)