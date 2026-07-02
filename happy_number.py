# id=202 slug=happy-number lang=python3

class Solution:
    def isHappy(self, n: int) -> bool:

        def getnum(n):

            s = 0
            while(n>0):

                s+=pow(n%10,2)
                n//=10
            return s


        seen = set()

        while(n!=1):

            if n in seen:
                return False
            else:
                seen.add(n)

            n = getnum(n)



        return True


