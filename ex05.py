class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.parent = None

    def print_mermaid(self, node_id: str):
        if self.left:
            print(f"    {node_id} --> {node_id}l(({self.left.value}))")
            self.left.print_mermaid(node_id + "l")
        else:
            print(f"    {node_id} ~~~ {node_id}l(( ))")
            print(f"    style {node_id}l fill:#fff,stroke-width:0px")

        if self.right:
            print(f"    {node_id} --> {node_id}r(({self.right.value}))")
            self.right.print_mermaid(node_id + "r")
        else:
            print(f"    {node_id} ~~~ {node_id}r(( ))")
            print(f"    style {node_id}r fill:#fff,stroke-width:0px")


class Tree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if not self.root:
            self.root = Node(value)
            return

        cur = self.root
        while True:
            if value < cur.value:
                if cur.left:
                    cur = cur.left
                else:
                    cur.left = Node(value)
                    cur.left.parent = cur
                    return
            else:
                if cur.right:
                    cur = cur.right
                else:
                    cur.right = Node(value)
                    cur.right.parent = cur
                    return

    def print_mermaid(self):
        if not self.root:
            return
        print("graph TD")
        print(f"    t(({self.root.value}))")
        self.root.print_mermaid("t")

def main():
    t = Tree()
    for x in [10, 2, 4, 16, 15, 17, 20]:
        t.insert(x)
        t.print_mermaid()

if __name__ == "__main__":
    main()



