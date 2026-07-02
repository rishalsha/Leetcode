# id=334 slug=increasing-triplet-subsequence lang=python3

class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:

        if len(nums) < 3:
            return False

        i=0
        j=1
        k=2

        while(k<len(nums)):

            if i<j and j<k :
                if nums[i] < nums[j] and nums[j]<nums[k]:
                    return True

                if nums[i] < nums[j]:
                    k++
                elif nums[j] < nums[k]:
                    i++
                elif nums[j]<nums[i] or  nums[j] > nums[k]:
                    j+=1
        return False


