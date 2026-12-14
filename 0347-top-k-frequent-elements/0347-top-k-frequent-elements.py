class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        numDict = {}
        for dig in nums:
            numDict[dig] = numDict.get(dig, 0) + 1
        return sorted(numDict, key=numDict.get, reverse=True)[:k]
