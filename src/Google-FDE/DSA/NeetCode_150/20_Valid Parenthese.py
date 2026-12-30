
class Solution:
    def isValid(self, s: str) -> bool:
        
        close_brac_map = {
            '[': ']',
            '{': '}',
            '(': ')'
        }

        stack = []

        for b in s:
            # if open bracket
            if b in list(close_brac_map.keys()):
                stack.append(b)
                continue

            if not stack:
                return False

            # close bracket
            curr_open_brac = stack.pop()

            open_brac_rep =  close_brac_map[curr_open_brac]

            if b != open_brac_rep:
                return False
            else:
                continue

        return True if len(stack) == 0 else False


s = '([])'
sol = Solution()
print(sol.isValid(s))

        
