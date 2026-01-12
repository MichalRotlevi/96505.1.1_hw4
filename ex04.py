import random
from typing import Optional


class Node:
    def __init__(self, value):
        self.value = value
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None
        self.parent: Optional[Node] = None

    def print(self):
        if self.left:
            self.left.print()
        print(self.value, ", ", sep="", end="")
        if self.right:
            self.right.print()

    def depth(self) -> int:
        depth = 0
        if self.left:
            depth = max(depth, self.left.depth())
        if self.right:
            depth = max(depth, self.right.depth())
        return depth + 1

    def min(self) -> 'Node':
        if self.left:
            return self.left.min()
        return self

    def max(self) -> 'Node':
        if self.right:
            return self.right.max()
        return self

    def get_number_of_nodes(self) -> int:
        count = 1
        if self.left:
            count += self.left.get_number_of_nodes()
        if self.right:
            count += self.right.get_number_of_nodes()
        return count

    def get_k_node(self, k: int) -> 'Node':
        left_count = self.left.get_number_of_nodes() if self.left else 0

        if left_count == k - 1:
            return self
        if left_count < k - 1:
            return self.right.get_k_node(k - left_count - 1)
        return self.left.get_k_node(k)


class Tree:
    def __init__(self, key=lambda x: x):
        self.root = None
        self.key = key

    def search_or_insert(self, value) -> Node:
        x = self.root
        y: Optional[Node] = None

        while x is not None:
            y = x
            if self.key(value) == self.key(x.value):
                return x
            if self.key(value) > self.key(x.value):
                x = x.right
            else:
                x = x.left

        new_node = Node(value)

        if y is None:
            self.root = new_node
        elif self.key(value) > self.key(y.value):
            y.right = new_node
        else:
            y.left = new_node

        new_node.parent = y
        return new_node

    def insert(self, value):
        x = self.root
        y: Optional[Node] = None

        while x is not None:
            if self.key(value) == self.key(x.value):
                return
            y = x
            if self.key(value) > self.key(x.value):
                x = x.right
            else:
                x = x.left

        new_node = Node(value)

        if y is None:
            self.root = new_node
            return

        if self.key(value) > self.key(y.value):
            y.right = new_node
        else:
            y.left = new_node

        new_node.parent = y

    def get_number_of_nodes(self):
        return self.root.get_number_of_nodes() if self.root else 0

    def print(self):
        if self.root:
            self.root.print()
        print()

    def depth(self):
        return self.root.depth() if self.root else 0

    def min(self):
        return self.root.min().value if self.root else None

    def median(self):
        if not self.root:
            return None
        n = self.get_number_of_nodes()
        return self.root.get_k_node(n // 2)


def main():
    tree = Tree(key=lambda x: x)

    values = [7, 2, 9, 1, 5, 8, 3]
    for v in values:
        tree.insert(v)

    tree.print()
    print("depth:", tree.depth())
    print("min:", tree.min())
    print("median:", tree.median().value)


if __name__ == "__main__":
    main()
