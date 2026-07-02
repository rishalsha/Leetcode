# id=605 slug=can-place-flowers lang=python3

class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:

        def leftEmpty(i):

            if i - 1 < 0 :
                return True

            return flowerbed[i-1] == 0
        def rightEmpty(i):

            if i +1 >= len(flowerbed) :
                return True


            return flowerbed[i+1] == 0

        for i in range(len(flowerbed)):

            if leftEmpty(i) and flowerbed[i] == 0 and rightEmpty(i):
                n-=1
                flowerbed[i] =1

        return n<= 0


