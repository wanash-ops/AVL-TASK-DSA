class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1  # Leaf node has height 1


class AVLTree:
    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        if node:
            node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    # Right rotation (fixes Left-Left imbalance)
    def rotate_right(self, y):
        x = y.left
        t2 = x.right

        # Perform rotation
        x.right = y
        y.left = t2

        # Update heights (child first, then parent)
        self.update_height(y)
        self.update_height(x)

        return x  # New root of this subtree

    # Left rotation (fixes Right-Right imbalance)
    def rotate_left(self, x):
        y = x.right
        t2 = y.left

        # Perform rotation
        y.left = x
        x.right = t2

        # Update heights (child first, then parent)
        self.update_height(x)
        self.update_height(y)

        return y  # New root of this subtree

    def insert(self, root, key):
        # 1. Standard BST insertion
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            # Duplicate keys are ignored in this implementation
            return root

        # 2. Update height of ancestor node
        self.update_height(root)

        # 3. Check balance factor to detect imbalance
        balance = self.get_balance(root)

        # 4. Rebalance if imbalanced
        # Case 1: Left-Left (LL)
        if balance > 1 and key < root.left.key:
            return self.rotate_right(root)

        # Case 2: Right-Right (RR)
        if balance < -1 and key > root.right.key:
            return self.rotate_left(root)

        # Case 3: Left-Right (LR)
        if balance > 1 and key > root.left.key:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)

        # Case 4: Right-Left (RL)
        if balance < -1 and key < root.right.key:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)

        return root

    def preorder(self, root):
        if not root:
            return []
        return [root.key] + self.preorder(root.left) + self.preorder(root.right)

    def inorder(self, root):
        if not root:
            return []
        return self.inorder(root.left) + [root.key] + self.inorder(root.right)


if __name__ == "__main__":
    tree = AVLTree()
    root = None

    # Insert elements that trigger LL, RR, LR, and RL imbalances
    elements = [30, 20, 10, 40, 50, 25, 45]
    for el in elements:
        root = tree.insert(root, el)
        print(f"After inserting {el:2d} -> Preorder: {tree.preorder(root)}, Balance of root: {tree.get_balance(root)}")

    print("\nFinal Inorder (sorted):", tree.inorder(root))
    print("Final Preorder (tree structure):", tree.preorder(root))
