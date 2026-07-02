# id=1528 slug=kids-with-the-greatest-number-of-candies lang=python3

class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:

        mx = max(candies)

        def isGreat(n):
            return n>=mx

        res = []
        for i in range(len(candies)):
            res.append(isGreat(candies[i]+extraCandies))



