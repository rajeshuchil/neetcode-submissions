class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = {}
        for c in s:
            if c not in seen:
                seen[c] = seen.get(c, 0) + 1
        
        for c in t:
            if c not in seen:
                return False
        
        return True

        
        