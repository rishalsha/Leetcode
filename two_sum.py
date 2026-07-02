# id=1 slug=two-sum lang=python3

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        map ={}

        for i in range(len(nums)) :

            rem = abs(target-nums[i])

            if rem in map:

                return [i,map[rem]]
            else:
                map[nums[i]] = i


