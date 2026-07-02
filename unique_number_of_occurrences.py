# id=1319 slug=unique-number-of-occurrences lang=python3

class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        map = {}

        for num in arr:

            if num in map:
                map[num] +=1
            else:
                map[num] = 1

        seen = set()

        for key , value in map.items():
            if value in seen:
                return False

            seen.add(value)

        return True




