class Solution:
    def findLucky(self, arr: List[int]) -> int:
        seen = {}
        for n in arr:
            seem[n] = seen.get(n, 0) + 1
        result = -1
        for num, frew in seen.items():
            if num == freq:
                result =  max(result, num)
        return result