import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.data:
            node.left = self._insert(node.left, key)
        if key > node.data:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False
        if key == node.data:
            return True
        if key < node.data:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.data:
            node.left = self._delete(node.left, key)
        elif key > node.data:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            max_node = self._max_node(node.left)
            node.data = max_node.data
            node.left = self._delete(node.left, max_node.data)
        return node

    def _max_node(self, node):
        current = node
        while current.right is not None:
            current = current.right
        return current

    def print_tree(self):
        self._order_up(self.root, 0)

    def _order_up(self, node, level):
        if node is None:
            return
        self._order_up(node.left, level + 1)
        print("." * level + str(node.data))
        self._order_up(node.right, level + 1)

tree = BinarySearchTree()


for line in sys.stdin:
    command = line.split()

    operation = command[0]

    if operation == "ADD":
        n = int(command[1])
        if tree.search(n):
            print("ALREADY")
        else:
            tree.insert(n)
            print("DONE")

    elif operation == "DELETE":
        n = int(command[1])
        if tree.search(n):
            tree.delete(n)
            print("DONE")
        else:
            print("CANNOT")

    elif operation == "SEARCH":
        n = int(command[1])
        if tree.search(n):
            print("YES")
        else:
            print("NO")

    elif operation == "PRINTTREE":
        tree.print_tree()