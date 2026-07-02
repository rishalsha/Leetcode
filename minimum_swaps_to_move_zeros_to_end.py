 # id=4316 slug=minimum-swaps-to-move-zeros-to-end lang=python3

class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:

        count  = 0

        i=0
        j=len(nums)-1

        while(i<j):

            if nums[i] == 0 and nums[j] != 0:
                count +=1
                j-=1
                i+=1

            if nums[i] != 0:
                i+=1

            elif nums[j] == 0:
                j-=1

        return count



