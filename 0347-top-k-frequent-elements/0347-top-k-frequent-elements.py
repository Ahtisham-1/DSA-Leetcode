class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # seen = {}
        # for num in nums:
        #     seen[num] = seen.get(num , 0) + 1
        # return sorted(seen , key=seen.get , reverse=True)[:k]

        seen = {} 
        buckets = [[] for i in range(len(nums)+1)]

        for num in nums:
            seen[num] = seen.get(num , 0) + 1

        for key, value in seen.items():
            buckets[value].append(key)

        res =[]
        for i  in range(len(buckets)-1 , 0 , -1):
            for n in buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res

            

