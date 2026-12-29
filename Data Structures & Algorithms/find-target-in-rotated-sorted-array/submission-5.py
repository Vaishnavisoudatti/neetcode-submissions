# class Solution:
#     def search(self, nums: List[int], target: int) -> int:
#         # brute force approach
#         if len(nums) == 1 and target == nums[0] :
#             return 0

#         for i in range(len(nums)):
#             if nums[i] == target:
#                 return i
#         return -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # optimzed approach
        
        if len(nums) == 1 and target == nums[0] :
            return 0

        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left + right)//2

            if target == nums[mid]:
                return mid
            #check if LEFT half is sorted
            if nums[left] <= nums[mid]:
                # target present in left half
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1
                else:
                    left=mid +1
                #if target not in sorted halsf what to do here 
            elif nums[mid] <= nums[right]: #check if right half is sorted
                #target present in sorted half
                if nums[mid]<= target <= nums[right]:
                    left = mid +1
                else:
                    right = mid -1
                #if target not in sorted halsf what to do here 

            if nums[left] == target:
                return left
        
        return -1
        