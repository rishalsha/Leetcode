# id=4312 slug=limit-occurrences-in-sorted-array lang=python3

class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:

        count = 0
        res = []
        prev = nums[0]

        for i in nums:

            if i == prev:
                count +=1
                if count <= k:
                    res.append(i)
            else:
                count = 1
                res.append(i)


            prev = i


