import sys

# ═══════════════════════════════════════════
#  NODE
# ═══════════════════════════════════════════
class Node:
    def __init__(self, key):
        self.key   = key
        self.left  = None
        self.right = None


# ═══════════════════════════════════════════
#  INSERT
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   if we hit empty space → put the new node here
#   if new key is smaller → go left
#   if new key is bigger  → go right
#   return the node back up (so parent keeps its pointer)

def insert(node, key):
    if node is None:
        return Node(key)

    if key < node.key:
        node.left  = insert(node.left,  key)
    else:
        node.right = insert(node.right, key)

    return node


# ═══════════════════════════════════════════
#  COUNT IN RANGE
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   if we hit None → return 0, nothing here
#
#   count = 0
#   if this node's key is between lo and hi → count = 1
#
#   check left subtree  → add to count
#   check right subtree → add to count
#
#   return count

def count_in_range(node, lo, hi):
    if node is None:
        return 0

    count = 0

    if lo <= node.key <= hi:
        count = 1

    count += count_in_range(node.left,  lo, hi)
    count += count_in_range(node.right, lo, hi)

    return count


# ═══════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════
#
# PSEUDOCODE:
#   root = None (empty tree)
#
#   loop forever reading input:
#       read the operation (i or r)
#
#       if 'i':
#           read one key
#           root = insert(root, key)
#
#       if 'r':
#           read lo and hi
#           print count_in_range(root, lo, hi)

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
