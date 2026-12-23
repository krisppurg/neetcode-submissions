class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            first = target-nums[i]
            if first in seen:
                return [seen[first], i]
            seen[nums[i]] = i