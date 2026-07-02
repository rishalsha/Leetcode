# id=151 slug=reverse-words-in-a-string lang=python3

class Solution:
    def reverseWords(self, s: str) -> str:

        words = s.split()

        words = words[::-1]

        res =""

        for i in range(words):
            res+=words[i]

            if i < len(words)-1:
                res+=" "

