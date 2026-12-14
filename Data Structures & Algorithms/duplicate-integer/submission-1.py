class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        data: dict = {}
        for num in nums:
            if num in data:
                return True
            else:
                data[num] = True
        return False