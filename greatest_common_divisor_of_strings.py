# id=1146 slug=greatest-common-divisor-of-strings lang=python3

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:

        def gcd(a,b):

            if a==0:
                return b

            return gcd(b, a%b)

        if str1 + str2 != str2 + str1:
            return ""

        n = gcd(len(str1),len(str2))

        return(str2[:n])
