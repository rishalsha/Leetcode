# id=66 slug=plus-one lang=python3

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        res = str ( int("".join(digits))+1)
        return int(res.split(""))

