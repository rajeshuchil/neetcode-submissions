class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        seen = set()
        for n in nums:
            seen[n] = seen.get(n,0) + 1
        result = []
        for n in range(1, len(nums) + 1):
            if n not in seen:
                result.append(i)
        return result