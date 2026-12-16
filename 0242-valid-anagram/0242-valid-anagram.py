class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_for_s = {}
        count_for_t = {}

        for ch in s:
            count_for_s[ch] = count_for_s.get(ch, 0) + 1

        for ch in t:
            count_for_t[ch] = count_for_t.get(ch, 0) + 1

        if count_for_s == count_for_t:
            return True
        return False
