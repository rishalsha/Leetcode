# id=1786 slug=count-the-number-of-consistent-strings lang=python3

class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:

        count = 0

        allowed = set(allowed)

        for word in  words:
            flag = 1
            for ch in word:
                if ch not in allowed:
                    flag = 0
                    break

            if flag:
                count+=1
        return count



