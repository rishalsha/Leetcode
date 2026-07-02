# id=2219 slug=maximum-number-of-words-found-in-sentences lang=python3

class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:

        maximum = 0

        for word in sentences:

            n = len(word.split())

            if n > maximum:
                maximum = n
        return maximum



