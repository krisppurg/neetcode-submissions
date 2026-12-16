class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data = {}

        for num in nums:
            data[num] = data.get(num, 0) + 1

        bucket = [[] for _ in range(max(data.values()))]

        for num, freq in data.items():
            bucket[freq - 1].append(num)

        result = []

        for entry in reversed(bucket):
            for num in entry:
                result.append(num)

                if len(result) == k:
                    return result