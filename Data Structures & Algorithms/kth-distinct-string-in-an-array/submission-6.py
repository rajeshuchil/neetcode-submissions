class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        seen = set()
        duplicates = set()

        for n in arr:
            if n in seen:
                duplicates.add(n)
            else:
                seen.add(n)
        for n in arr:
            if n not in duplicates:
                k -= 1
                if k == 0:
                    return n
        return ""

        