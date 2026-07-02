# id=345 slug=reverse-vowels-of-a-string lang=python3

class Solution:
    def reverseVowels(self, s: str) -> str:
        i=0
        j = len(s)-1

        vowels = 'AaEeIiOoUu'

        s = list(s)

        while(i<j):

            if s[i] in vowels and s[j] in vowels:
                temp = s[i]
                s[i]=s[j]
                s[j]=temp
                i+=1
                j-=1

            elif s[i] not in vowels:
                i+=1
            elif s[j] not in vowels:
                j-=1

        return  "".join(s)
