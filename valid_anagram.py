# id=242 slug=valid-anagram lang=python3

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter

        return Counter(s) == Counter(t)




