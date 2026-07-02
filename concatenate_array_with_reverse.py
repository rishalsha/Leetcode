 id=4299 slug=concatenate-array-with-reverse lang=python3

class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        ans = nums

        n = len(nums)
        for i in range(n):
            ans.append(nums[n-i-1])
        return ans
