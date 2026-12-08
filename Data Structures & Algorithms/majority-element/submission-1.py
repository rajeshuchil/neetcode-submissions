class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        seen = {}
        n = len(nums)
        for N in nums:
            if N in seen and N > n/2:
                return N        

            seen.get(N, 0) + 1