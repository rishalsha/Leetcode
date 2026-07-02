# id=1944 slug=truncate-sentence lang=python3

class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        return " ".join(s.split()[:k])

