class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = [[] for i in range(len(nums) + 1)]
        d = {}
        res = []

        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0) + 1

        for key, value in d.items():
            count[value].append(key)

        for j in range(len(count)-1, 0, -1):
            for n in count[j]:
                res.append(n)
                if len(res) == k:
                    return res
        
