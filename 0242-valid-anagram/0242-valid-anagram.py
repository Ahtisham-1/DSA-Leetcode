class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        string_s = {}
        string_t = {}
        for index, value in enumerate(s):
            string_s[value] = string_s.get(value, 0) + 1
        for index, value in enumerate(t):
            string_t[value] = string_t.get(value, 0) + 1

        if string_s == string_t:
            return True
        return False
