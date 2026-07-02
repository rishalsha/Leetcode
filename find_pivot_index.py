# id=724 slug=find-pivot-index lang=python3

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:

        total = sum(nums)

        left = 0
        n= len(nums)

        for i in range(n):

            right =  total - left - nums[i]

            if left == right :
                return i

            left+= nums[i]

        return -1

