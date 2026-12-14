class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        findDicts = {}
        for num in nums:
            findDicts[num] = findDicts.get(num, 0) + 1
        return sorted(findDicts , key=findDicts.get , reverse=True)[:k]