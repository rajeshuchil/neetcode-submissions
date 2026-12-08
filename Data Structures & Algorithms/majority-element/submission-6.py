class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        n = len(nums)
        for N in nums:
            seen[N] = seen.get(N, 0)+ 1
            if N in seen and seen[N] > n/2:
                return N        

