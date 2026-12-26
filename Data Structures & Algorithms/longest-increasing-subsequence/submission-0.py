class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        lis = [1] * len(nums)
        for i in range(len(nums)-1,-1,-1):
            for j in range(i+1,len(nums)):
                if nums[i] < nums[j]:
                    lis[i] = max(lis[i],1+lis[j])
        return max(lis)
        # best = 1
        # # for right in range(len(nums)-1,-1,-1)
        # #     left = right - 1
        
        # for right in range(len(nums)-1, 0, -1):
        #     left = right - 1
        #     count = 1
        #     for left in range(left,-1,-1):
        #         if nums[right] <= nums[left]:
        #             right -= 1
        #         else:
        #             count += 1
        #         if left == right:
        #             break
        
        #         best = max(best,count)
        # return best
# 3 > 2 => True
# 3 > 3 => False
# 2 > 3 => False
# 3 > 3 => False

        

        