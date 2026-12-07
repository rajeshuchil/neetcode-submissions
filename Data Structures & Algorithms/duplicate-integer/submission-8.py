class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for i in range(len(nums)):
            for N in nums:
                if N in seen:
                    return False
                else:
                    seen[N] = i