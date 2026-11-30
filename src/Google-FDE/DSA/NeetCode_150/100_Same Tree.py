
class TreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:


        def pre_order(node: TreeNode, nums = []):
            if not node:
                nums.append(float('-inf'))
                return nums

            nums.append(node.val)

            pre_order(node.left, nums)

            pre_order(node.right, nums)

            return nums


        p_nums = pre_order(p,[])

        q_nums = pre_order(q, [])

        if len(p_nums) != len(q_nums):
            return False

        for i in range(len(p_nums)):
            if p_nums[i] != q_nums[i]:
                return False

        return True


s = Solution()
p = TreeNode(1, TreeNode(-1))
q= TreeNode(1, None, TreeNode(-1))

print(s.isSameTree(p, q))