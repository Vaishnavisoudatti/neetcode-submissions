# class Solution:
#     def findMin(self, nums: List[int]) -> int:
#         minelem = nums[0]
#         for i in range(len(nums)-1):
#             if nums[i] < nums[i+1]:
#                 continue
#             else:
#                 minelem = nums[i+1]
#                 break
#         return minelem

class Solution:
    def findMin(self, nums: List[int]) -> int:
        # but now binary search only appplicable for sorted array ? do i sort first ?
        arraylen = len(nums)
        left = 0
        right = arraylen-1
        target = nums[0]
        while left < right:
            mid = (left + right)//2
            if nums[left] < nums[right]:
                return nums[left]
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
            
            if left == right:
                return nums[left]
        return nums[left]
