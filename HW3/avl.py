import sys

# ═══════════════════════════════════════════
#  NODE
# ═══════════════════════════════════════════
class Node:
    def __init__(self, key):
        self.key         = key
        self.left        = None
        self.right       = None
        self.height      = 0    # height of this node
        self.descendants = 1    # count of nodes in this subtree (including self)


# ═══════════════════════════════════════════
#  HELPER UTILITIES
# ═══════════════════════════════════════════

def get_height(node):
    # null nodes have height -1
    if node is None:
        return -1
    return node.height

def get_descendants(node):
    # null nodes have 0 descendants
    if node is None:
        return 0
    return node.descendants

def update(node):
    # recalculate height and descendants from children
    # called after any structural change
    node.height      = 1 + max(get_height(node.left), get_height(node.right))
    node.descendants = 1 + get_descendants(node.left) + get_descendants(node.right)

def get_balance(node):
    # positive = left heavy
    # negative = right heavy
    # 0        = balanced
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)


# ═══════════════════════════════════════════
#  ROTATIONS
# ═══════════════════════════════════════════
#
# ROTATE RIGHT:
#
#      node                left
#      /                  /    \
#    left      →      left.right  node
#       \
#     left.right
#
# PSEUDOCODE:
#   new_root      = node.left
#   node.left     = new_root.right
#   new_root.right = node
#   update node first (it's now lower)
#   update new_root second (it's now higher)
#   return new_root

def rotate_right(node):
    new_root        = node.left
    node.left       = new_root.right
    new_root.right  = node

    update(node)      # node is now lower, update first
    update(new_root)  # new_root is now higher, update second

    return new_root


# ROTATE LEFT:
#
#   node                  right
#      \                 /     \
#      right    →     node    right.left
#      /
#  right.left
#
# PSEUDOCODE:
#   new_root      = node.right
#   node.right    = new_root.left
#   new_root.left = node
#   update node first (it's now lower)
#   update new_root second (it's now higher)
#   return new_root

def rotate_left(node):
    new_root        = node.right
    node.right      = new_root.left
    new_root.left   = node

    update(node)      # node is now lower, update first
    update(new_root)  # new_root is now higher, update second

    return new_root


# ═══════════════════════════════════════════
#  REBALANCE
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   check balance factor of this node
#
#   LEFT HEAVY (bf > 1):
#     if left child is right heavy → double rotation (left-right)
#       first rotate left child left
#       then rotate node right
#     else → single rotation
#       just rotate node right
#
#   RIGHT HEAVY (bf < -1):
#     if right child is left heavy → double rotation (right-left)
#       first rotate right child right
#       then rotate node left
#     else → single rotation
#       just rotate node left

def rebalance(node):
    bf = get_balance(node)

    # ── left heavy ──────────────────────────
    if bf > 1:
        if get_balance(node.left) < 0:      # left-right case
            node.left = rotate_left(node.left)
        return rotate_right(node)

    # ── right heavy ─────────────────────────
    if bf < -1:
        if get_balance(node.right) > 0:     # right-left case
            node.right = rotate_right(node.right)
        return rotate_left(node)

    return node   # already balanced, no rotation needed


# ═══════════════════════════════════════════
#  INSERT
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   if empty spot → place new node here
#   if key smaller → go left
#   if key bigger  → go right
#   update this node's height and descendants
#   rebalance if needed
#   return node back up

def insert(node, key):
    # ── base case ───────────────────────────
    if node is None:
        return Node(key)

    # ── recurse ─────────────────────────────
    if key < node.key:
        node.left  = insert(node.left,  key)
    else:
        node.right = insert(node.right, key)

    # ── update then rebalance ────────────────
    update(node)
    return rebalance(node)


# ═══════════════════════════════════════════
#  EFFICIENT COUNT IN RANGE
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   if null → return 0
#
#   if node.key < lo:
#     everything left is too small, only go right
#
#   if node.key > hi:
#     everything right is too big, only go left
#
#   if node.key is IN range:
#     this node counts
#     left subtree  → only care about lower bound (count_greater_than)
#     right subtree → only care about upper bound (count_less_than)

def count_in_range(node, lo, hi):
    if node is None:
        return 0

    # ── node is below range ─────────────────
    # left subtree is definitely below too, skip it
    if node.key < lo:
        return count_in_range(node.right, lo, hi)

    # ── node is above range ─────────────────
    # right subtree is definitely above too, skip it
    if node.key > hi:
        return count_in_range(node.left, lo, hi)

    # ── node is IN range ────────────────────
    # left subtree:  all < node.key, so all < hi, only check >= lo
    # right subtree: all > node.key, so all > lo, only check <= hi
    return (1
            + count_greater_than(node.left,  lo)
            + count_less_than(node.right, hi))


def count_greater_than(node, lo):
    # count nodes with key >= lo
    if node is None:
        return 0

    if node.key < lo:
        # this node and left subtree are too small, only go right
        return count_greater_than(node.right, lo)

    # node is >= lo, so its entire right subtree is also >= lo
    return (1
            + get_descendants(node.right)
            + count_greater_than(node.left, lo))


def count_less_than(node, hi):
    # count nodes with key <= hi
    if node is None:
        return 0

    if node.key > hi:
        # this node and right subtree are too big, only go left
        return count_less_than(node.left, hi)

    # node is <= hi, so its entire left subtree is also <= hi
    return (1
            + get_descendants(node.left)
            + count_less_than(node.right, hi))


# ═══════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════

def main():
    root = None

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        op    = parts[0]

        if op == 'i':
            key  = parts[1]
            root = insert(root, key)

        elif op == 'r':
            lo = parts[1]
            hi = parts[2]
            print(count_in_range(root, lo, hi))

main()