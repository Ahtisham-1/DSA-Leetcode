class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Brute force way
        # for x in range(len(nums)):
        #     for y in range(x + 1, len(nums)):
        #         if nums[x] + nums[y] == target:
        #             return [x, y]

        prevMap = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i
