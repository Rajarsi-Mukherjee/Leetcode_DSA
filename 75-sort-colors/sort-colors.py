# class Solution:
#     def sortColors(self, nums: list[int]) -> None:
#         """
#         Do not return anything, modify nums in-place instead.
#         """
#         zero=0
#         one=0
#         two=0
#         n=len(nums)
#         for i in range(n):
#             if nums[i]==0:
#                 zero=zero+1
#             elif nums[i]==1:
#                 one=one+1
#             else:
#                 two=two+1
#         i=0
#         while zero>0:
#             nums[i]=0
#             i+=1
#             zero=zero-1
#         while one>0:
#             nums[i]=1
#             i+=1
#             one=one-1
#         while two>0:
#             nums[i]=2
#             i+=1
#             two=two-1
        
            
        



class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        low=0
        mid=0
        high=len(nums)-1
        while mid<=high:
         if nums[mid]==0:
           nums[low],nums[mid]=nums[mid],nums[low]
           mid=mid+1
           low=low+1
         elif nums[mid]==1:
           mid=mid+1
         else:
            nums[mid],nums[high]=nums[high],nums[mid]
            high=high-1
        