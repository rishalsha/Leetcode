# id=1848 slug=sum-of-unique-elements lang=python3

class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:

        map = {}

        for i in nums :
            if i in map:
                map[i]+=1
            else:
                map[i] = 1

        sum = 0

        for key, value in map.items():
            if value == 1:
                sum+=key

        return key

