class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        seen = {}
        for num in nums:
            seen[num] = seen.get(num , 0) + 1
        return sorted(seen , key=seen.get , reverse=True)[:k]
        
