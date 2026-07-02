# id=238 slug=product-of-array-except-self lang=python3

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        leftProd = []

        prod = 1

        n = len(nums)

        for i in range(n):

            leftProd.append(prod)

            prod *= nums[i]



        rightProd = []

        prod = 1

        for i in range(n-1,-1,-1):
            rightProd.append(prod)
            prod *= nums[i]

        rightProd = rightProd[::-1]



        res = []
        for i in range(n):

            res.append(leftProd[i]*rightProd[i])

        return res
