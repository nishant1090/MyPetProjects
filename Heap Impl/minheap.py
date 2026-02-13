from queue import Queue


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None


class MinHeap:
    def __init__(self):
        self.root = None

    def push(self, val):
        newnode = Node(val)

        if not self.root:
            self.root = newnode
            return

        q = Queue()
        q.put(self.root)

        while not q.empty():
            node = q.get()

            if not node.left:
                node.left = newnode
                newnode.parent = node
                break
            else:
                q.put(node.left)

            if not node.right:
                node.right = newnode
                newnode.parent = node
                break
            else:
                q.put(node.right)

        self.heapifyup(newnode)

    def heapifyup(self, node):
        while node.parent and node.parent.val > node.val:
            node.parent.val, node.val = node.val, node.parent.val
            node = node.parent

    def pop(self):
        if not self.root:
            return -1

        if not self.root.left and not self.root.right:
            val = self.root.val
            self.root = None
            return val

        min_val = self.root.val

        # Find last node (rightmost node at last level)
        q = Queue()
        q.put(self.root)
        lastnode = None

        while not q.empty():
            lastnode = q.get()
            if lastnode.left:
                q.put(lastnode.left)
            if lastnode.right:
                q.put(lastnode.right)

        # Replace root value with last node value
        self.root.val = lastnode.val

        # Remove last node
        parent = lastnode.parent
        if parent.left == lastnode:
            parent.left = None
        else:
            parent.right = None

        lastnode.parent = None

        self.heapifydown()
        return min_val

    def heapifydown(self):
        node = self.root

        while node:
            smallest = node

            if node.left and node.left.val < smallest.val:
                smallest = node.left
            if node.right and node.right.val < smallest.val:
                smallest = node.right

            if smallest == node:
                break

            node.val, smallest.val = smallest.val, node.val
            node = smallest


# ------------------ TEST ------------------

minheap = MinHeap()
minheap.push(9)
minheap.push(3)
minheap.push(1)
minheap.push(5)
minheap.push(4)

print(minheap.pop())  
print(minheap.pop())  

minheap.push(7)
print(minheap.pop())  
print(minheap.pop())  
print(minheap.pop())  
print(minheap.pop())  
