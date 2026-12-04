class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        min_diff=float('inf')
        n=len(nums)
        ans=0
        nums.sort()
        for i in range(n-2):
            left=i+1
            right=n-1
            while left< right:
                total=nums[i] + nums[left] + nums[right]
                diff=abs(target-total)
                if diff<min_diff:
                    min_diff=diff
                    ans=total
                if total<target:
                    left=left+1
                elif target<total:
                    right=right-1
                else:
                    return total
        return ans


        