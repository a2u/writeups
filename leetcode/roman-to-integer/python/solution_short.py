class Solution:
    def romanToInt(self, s: str) -> int:
        values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        nums = [values[c] for c in s]
        return sum(-a if a < b else a for a, b in zip(nums, nums[1:] + [0]))
