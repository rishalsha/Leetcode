# id=22 slug=generate-parentheses lang=python3

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def track(crt, open , close):

            if len(crt) == 2*n:
                res.append(crt)
                return

            if open<n:
                track(crt+'(' , open+1, close)

            if close < open:
                track(crt+')', open, close+1)


        track("",0,0)

        return res
