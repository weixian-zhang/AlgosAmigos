from collections import Counter
import math

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        num_counter = Counter(nums)
        answer = nums.copy()
        
        if 0 in num_counter:

            # has more than 1 0
            if num_counter[0] > 1:
                r = []
                for i in range(len(nums)):
                    r.append(0)
                return r

            # has exactly 1 0
            zero_idx = nums.index(0)
            answer[zero_idx] = 1

            arr_prod = math.prod(answer)

            answer = [0 for x in answer]
            answer[zero_idx] = arr_prod

            return answer

        # no 0
        arr_prod = math.prod(answer)

        for i in range(len(nums)):
            answer[i] = int(arr_prod / nums[i])

        return answer


nums = [-1,1,0,-3,3] #[1,2,3,4]
s = Solution()
print(s.productExceptSelf(nums))

