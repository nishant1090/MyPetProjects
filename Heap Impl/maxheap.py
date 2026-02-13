from queue import Queue
class Node:
    def __init__(self, val):
        self.val = val
        self.left : Node = None
        self.right : Node = None
        self.parent: Node = None

class MaxHeap:

    def __init__(self):
        self.root : Node = None

    def push(self, val):
        new_node = Node(val)
        if not self.root:
            self.root = new_node
            return
        
        q = Queue()
        q.put(self.root)
        while not q.empty():

            node = q.get()

            if node.left == None:
                node.left = new_node
                new_node.parent = node
                break
            else:
                q.put(node.left)
            
            if node.right == None:
                node.right = new_node
                new_node.parent = node
                break
            else:
                q.put(node.right)
        
        self.heapifyup(new_node)
    def heapifyup(self, node):

        while node.parent and node.parent.val < node.val:
            node.val, node.parent.val = node.parent.val, node.val
            node = node.parent

        return

    def pop(self):

        if not self.root:
            return
        
        element = self.root.val
        if not self.root.left and not self.root.right:
            self.root = None
            return element
        q = Queue()
        q.put(self.root)
        lastNode : Node = None
        while not q.empty():
            node = q.get()

            lastNode = node
            if node.left:
                q.put(node.left)
            
            if node.right:
                q.put(node.right)
        
        self.root.val = lastNode.val
        if lastNode == lastNode.parent.left:
            lastNode.parent.left = None
        else:
            lastNode.parent.right = None
        
        self.heapifydown()
        return element

    def heapifydown(self):
        t = self.root

        while t:
            swapnode = None

            if t.left and t.right:
                swapnode = t.left if t.left.val >= t.right.val else t.right
                if t.val >= swapnode.val:
                    break

            elif t.left:
                if t.val < t.left.val:
                    swapnode = t.left
                else:
                    break

            elif t.right:
                if t.val < t.right.val:
                    swapnode = t.right
                else:
                    break

            if swapnode:
                t.val, swapnode.val = swapnode.val, t.val
                t = swapnode
            else:
                break
            

            

maxheap = MaxHeap() 

maxheap.push(0)
maxheap.push(10)
maxheap.push(6)
maxheap.push(4)
maxheap.push(8)
maxheap.push(7)

print(maxheap.pop())
print(maxheap.pop())
print(maxheap.pop())

maxheap.push(100)
maxheap.push(5)
print(maxheap.pop())
print(maxheap.pop())
print(maxheap.pop())








            
            

