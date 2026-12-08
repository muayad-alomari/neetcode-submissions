class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        curMax,curMin=0,0
        globalMax,globalMin = nums[0],nums[0]
        total = 0

        for i in range(len(nums)):
            curMax = max(curMax + nums[i],nums[i])
            curMin = min(curMin + nums[i],nums[i])
            total += nums[i]
            globalMax = max(globalMax,curMax)
            globalMin = min(globalMin,curMin)
        return max(globalMax, total - globalMin) if globalMax > 0 else globalMax   


        