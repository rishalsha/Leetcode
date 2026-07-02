# id=2327 slug=largest-number-after-digit-swaps-by-parity lang=python3

class Solution:
    def largestInteger(self, num: int) -> int:

        num = str(num)

        odd = []
        even = []
        o=0
        e =0

        for n in num:

            if int(n) % 2 ==0:
                even.append(n)
            else:
                odd.append(n)

        res = ""
        o=e=0

        odd.sort(reverse=True)
        even.sort(reverse=True)


        for ch in num:

            if int(ch) %2 ==0:
                res+=even[e]
                e+=1
            else:
                res+=odd[o]
                o+=1


        return int(res)




