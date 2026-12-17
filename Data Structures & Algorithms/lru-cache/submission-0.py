class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.left, self.right = None, None
class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.right, self.right.left = self.right, self.left
        
    def remove(self, node):
        node_prev, node_next = node.left, node.right
        node_prev.right, node_next.left = node_next, node_prev

    # 1->2->3->4->blank
    def insert(self, node):
        curr_right = self.right.left
        curr_right.right, self.right.left = node,node
        node.right,node.left = self.right, curr_right

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)
        if len(self.cache) > self.cap:
            lru = self.left.right
            self.remove(self.cache[lru.key])   
            del self.cache[lru.key]     
