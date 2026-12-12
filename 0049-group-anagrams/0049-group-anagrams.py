class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groupDicts = {}
        for ch in strs:
            key = "".join(sorted(ch.lower()))
            if key not in groupDicts:
                groupDicts[key] = []
            groupDicts[key].append(ch)
        return list(groupDicts.values())
