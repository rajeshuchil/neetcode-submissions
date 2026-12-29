class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        seen = {}
        n = len(grid)
        for row in grid:
            for num in row:
                seen[num] = seen.get(num, 0) + 1
        
        repeated = 0
        missing = 0

        for i in range(1, n*n + 1):
            if seen.get(i, 0) == 2:
                repeated = i
            if seen.get(i, 0) == 0:
                missing = i
        return [repeated,missing]