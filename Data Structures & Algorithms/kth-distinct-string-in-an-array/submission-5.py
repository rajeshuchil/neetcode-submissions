class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        seen = set()
        for n in arr:
            if arr.count(n) > 1:
                seen.add(n)
        
        for n in arr:
            if n not in seen:
                k -= 1
                if k == 0:
                    return n
        return ""
            