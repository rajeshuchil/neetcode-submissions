class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = {}
        for c in arr:
            freq[c] = freq.get(c, 0) + 1

        for c in arr:
            if freq[c]==1:
                k -= 1

            if k == 0:
                return c
        
        return ""