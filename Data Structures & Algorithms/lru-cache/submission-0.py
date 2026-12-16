class LRUCache:
    class Node:
        def __init__(self, key=0, val=0):
            self.key = key
            self.val = val
            self.prev = None
            self.next = None


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dic = {}
        self.head = self.Node()
        self.tail = self.Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        

    def get(self, key: int) -> int:
        if key in self.dic:
            node = self.dic[key]
        else:
            return -1
        self._remove(node)
        self._add_to_tail(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.dic:
            node = self.dic[key]
            node.val = value
            self._remove(node)
            self._add_to_tail(node)
        else:
            node = self.Node(key, value)
            self._add_to_tail(node)
            self.dic[key] = node
            if len(self.dic) > self.capacity:
                remove = self.head.next.key
                self._remove(self.head.next)
                del self.dic[remove]

    def _remove(self, node):
        # remove node
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _add_to_tail(self, node):
        # add tail to node
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node
