class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for N in nums:
            if N in seen:
                return True
            
            seen[N] = i

        return False
                