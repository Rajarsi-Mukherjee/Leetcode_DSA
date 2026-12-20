class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        sum=0
        for i in range(n):
            maxi=float('-inf')
            mini=float('inf')
            r=0
            for j in range(i+1,n+1):
              maxi = max(maxi, nums[j-1])
              mini = min(mini, nums[j-1])
              r=maxi-mini
              sum+=r
        return sum
        