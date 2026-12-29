class Solution:
    def findLucky(self, arr: List[int]) -> int:
        seen = {}
        for n in arr:
            seen[n] = seen.get(n, 0) + 1
        result = -1
        for num, freq in seen.items():
            if num == freq:
                result =  max(result, num)
        return result