import unittest


class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()
        for c in s:
            if c.isdigit():
                digits.add(int(c))

        digits = list(digits)
        digits.sort(reverse=True)
        return -1 if not digits or len(digits) == 1 else digits[1]


class TestSolution(unittest.TestCase):
    def test_multiple_digits(self):
        self.assertEqual(Solution().secondHighest("dfa12321afd"), 2)

    def test_duplicate_largest_digit(self):
        self.assertEqual(Solution().secondHighest("a99b08"), 8)

    def test_fewer_than_two_distinct_digits(self):
        self.assertEqual(Solution().secondHighest("abc1111"), -1)
        self.assertEqual(Solution().secondHighest("abc"), -1)


if __name__ == "__main__":
    unittest.main()
