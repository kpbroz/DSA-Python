class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

def height(node):
    if node is None:
        return 0

    return node.height

def get_balance_factor(node):
    return height(node.left) - height(node.right)

def get_inorder_successor(node):
    curr = node

    while curr.left:
        curr = curr.left

    return curr

def left_rotate(node):
    new_root = node.right
    old_root_right = new_root.left

    node.right = old_root_right
    new_root.left = node

    node.height = 1 + max(height(node.left), height(node.right))
    new_root.height = 1 + max(height(new_root.left), height(new_root.right))

    return new_root


def right_rotate(node):
    new_root = node.left
    old_root_left = new_root.right

    node.left = old_root_left
    new_root.right = node

    node.height = 1 + max(height(node.left), height(node.right))
    new_root.height = 1 + max(height(new_root.left), height(new_root.right))

    return new_root


def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(
        height(root.left), height(root.right)
    )

    balance = get_balance_factor(root)

    # LL
    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    # RR
    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    # LR
    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # RL
    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def delete(node, key):
    if node is None:
        return node

    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left
        else:
            successor = get_inorder_successor(node.right)
            node.key = successor.key
            node.right = delete(node.right, successor.key)

    node.height = 1 + max(height(node.left), height(node.right))

    balance_factor = get_balance_factor(node)

    ## LL
    if balance_factor > 1 and get_balance_factor(node.left) >= 0:
        return right_rotate(node)

    ## RR
    if balance_factor < -1 and get_balance_factor(node.right) <= 0:
        return left_rotate(node)

    if balance_factor > 1 and get_balance_factor(node.left) < 0:
        node.left = left_rotate(node.left)
        return right_rotate(node)

    ## RL
    if balance_factor < -1 and get_balance_factor(node.right) > 0:
        node.right = right_rotate(node.right)
        return left_rotate(node)

    return node


def pre_order(root):
    if root is None:
        return

    print(root.key, end=" ")
    pre_order(root.left)
    pre_order(root.right)

if __name__ == "__main__":

    root = None

    for key in [10, 20, 30, 40, 50, 25]:
        root = insert(root, key)

    print("Before deletion:")
    pre_order(root)

    root = delete(root, 40)

    print("\nAfter deletion:")
    pre_order(root)
