class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        data: dict = {}
        for num in nums:
            if data.get(num, None) != None:
                return True
            else:
                data[num] = True
        return False