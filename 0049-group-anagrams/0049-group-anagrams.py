class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groupDict = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in groupDict:
                groupDict[key] = []
            groupDict[key].append(s)
        return list(groupDict.values())
