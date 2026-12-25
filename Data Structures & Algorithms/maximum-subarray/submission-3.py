# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         best = -999999999
#         for i in range(len(nums)):
#             total = 0
#             for j in range(i,len(nums)):
#                 total += nums[j]
#                 best = max(best,total)
#         return 

# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         maxSub = nums[0]
#         curSum = 0
#         for num in nums:
#             if curSum < 0:
#                 curSum = 0
#             curSum += num
#             maxSub = max(curSum, maxSub)
#         return maxSub

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSub = nums[0]
        curSum = 0
        for num in nums:
            if curSum < 0:
                curSum = 0
            curSum += num
            maxSub = max(curSum, maxSub)
        return maxSub