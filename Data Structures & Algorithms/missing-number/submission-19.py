class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        expected_sum = (len(nums))*(len(nums)+1) // 2
        return expected_sum-sum(nums)
        #nums = sorted(nums)
        #for i in range(len(nums)+1):
        #    if len(nums) < i+1: return i
        #    if i != nums[i]:
        #        return i
        #return 0


# iterate through all of the expected ones
# for each expected one:
#    if len(nums) < the_expected+1:
#         return the_expected
#    if nums[the_expected] != the_expected:
#          return the_expected
# [0,1,2,3,4,5,6]
# [0,1,2,3,4,5]