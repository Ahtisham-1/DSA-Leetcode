class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        tiles = list(t)
        for x in s:
            if x in tiles:
                tiles.remove(x)
            else:
                return False
        return True
                
