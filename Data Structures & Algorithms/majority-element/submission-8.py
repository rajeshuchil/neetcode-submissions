class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        for N in nums:
            seen.get(N, 0)+1
            if N in seen and seen[N] > n/2:
                return N
        