class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

def height(root):
    if root is None:
        return 0

    return root.height

def get_balance_factor(node):
    if node is None:
        return 0

    return height(node.left)-height(node.right)

def left_rotate(node):
    new_root = node.right
    old_root_right = new_root.left

    new_root.left = node
    node.right = old_root_right

    node.height = 1 + max(height(node.left), height(node.right))
    new_root.height = 1 + max(height(new_root.left), height(new_root.right))

    return new_root

def right_rotate(node):
    new_root = node.left
    old_root_left = new_root.right

    new_root.right = node
    node.left = old_root_left

    node.height = 1 + max(height(node.left), height(node.right))
    new_root.height = 1 + max(height(new_root.left), height(new_root.right))

    return new_root

def pre_order(node):
    if node is None:
        return
    print(node.key, end=" ")
    pre_order(node.left)
    pre_order(node.right)


def insert(root, key):
    if root is None:
        return Node(key)
    # print(root.key, key)

    if root.key > key:
        root.left = insert(root.left, key)

    elif root.key < key:
        root.right = insert(root.right, key)

    else:
        return root

    root.height = 1 + max(height(root.left), height(root.right))

    balance_factor = get_balance_factor(root)

    # left-left
    if balance_factor > 1 and root.left.key > key:
        return right_rotate(root)

    # right-right
    if balance_factor < -1 and root.right.key < key:
        return left_rotate(root)

    # left-right
    if balance_factor > 1 and root.left.key < key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # right-left
    if balance_factor < -1 and root.right.key > key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root

if __name__ == "__main__":
    root = Node(10)
    root = insert(root, 20)
    root = insert(root, 30)
    root = insert(root, 40)
    root = insert(root, 50)
    root = insert(root, 25)
    
    # Print the preorder traversal
    pre_order(root)
