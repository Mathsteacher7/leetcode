class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def isSymmetric(root: TreeNode | None) -> bool:
    if root is None:
        return True

    def isMirror(p, q) -> bool:
        if p is None and q is None:
            return True
        elif p is None or q is None or p.val != q.val:
            return False
        else:
            return isMirror(p.left, q.right) and isMirror(p.right, q.left)

    return isMirror(root.left, root.right)
