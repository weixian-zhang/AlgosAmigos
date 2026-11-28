
class TreeNode:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        balance = True

        def dfs(node: TreeNode, lh=0, rh=0) -> int:
            nonlocal balance
            
            if not node:
                return 0

            left_height = dfs(node.left)

            right_height = dfs(node.right)

            if abs(left_height - right_height) > 1:
                balance = False

            return 1 + max(left_height, right_height)

        dfs(root)

        return balance


s = Solution()
root = TreeNode(
    1,
    TreeNode(
        2,
        TreeNode(3, TreeNode(4), TreeNode(4)),
        TreeNode(3),
    ),
    TreeNode(2),
)

print(s.isBalanced(root))

        
        