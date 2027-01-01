from collections import Counter

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        total_prod = 1
        for num in nums:
            total_prod *= num

        clone_nums = nums.copy()

        zeros_counter = Counter(clone_nums)

        # no 0
        if not 0 in zeros_counter:
            for i in range(len(nums)):
                clone_nums[i] = int(total_prod / clone_nums[i])

        # one 0
        if zeros_counter[0] == 1:
            zero_index = clone_nums.index(0)
            
            clone_nums[zero_index] = 1

            total_prod = 1
            for num in clone_nums:
                total_prod *= num

            for i in range(len(clone_nums)):
                if i != zero_index:
                    clone_nums[i] = 0
                else:
                    clone_nums[i] = total_prod

        # more than one 0
        if zeros_counter[0] > 1:
            return [0 for n in nums]

        return clone_nums


nums = [-1,1,0,-3,3] #[1,2,3,4]
s = Solution()
print(s.productExceptSelf(nums))

