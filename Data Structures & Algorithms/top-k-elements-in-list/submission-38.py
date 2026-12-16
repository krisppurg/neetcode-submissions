class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want an array of length k returning the most frequent elements within the array
        #u_nums = frozenset(nums)
        # iterate through nums and generate a dict and keep counter
        # once we have constructed, then what we basically need to do is rank them
        # {1: 1, 2:2, 3:4} -> [(4,3), ...]
        data: dict = {}
        bucket = [[] for _ in range(len(nums))]

        for num in nums:
            data[num] = data.get(num, 0)+1
    
        for key, val in data.items():
            bucket[val-1].append(key)

        result = []
    
        for i in range(len(bucket)-1, -1, -1):
            entry = bucket[i]
            for j in range(len(entry)):
                result.append(entry[j])
                if len(result) == k:
                    return result