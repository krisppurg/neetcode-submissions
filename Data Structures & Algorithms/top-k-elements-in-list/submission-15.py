class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want an array of length k returning the most frequent elements within the array
        #u_nums = frozenset(nums)
        # iterate through nums and generate a dict and keep counter
        # once we have constructed, then what we basically need to do is rank them
        # {1: 1, 2:2, 3:4} -> [(4,3), ...]
        data: dict = {}
        for num in nums:
            data[num] = data.get(num, 0)+1

        # to finally gather the list ranking them, we would have to iterate through the entire indefinitely.
        # so we have to sort eventually

        arr = sorted([(v, key) for key, v in data.items()], reverse=True)
        result = []
        for v, key in arr:
            if len(result) == k:
                break
            result.append(key)
        return result