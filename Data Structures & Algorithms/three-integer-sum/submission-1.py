# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         unique = set()
#         listoflist = []
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 for k in range(j+1, len(nums)):
#                     if nums[i] + nums[j] + nums[k] == 0:
#                            triplet = tuple(sorted([nums[i],nums[j],nums[k]]))
#                            if triplet not in unique:
#                               unique.add(triplet)
#                               listoflist.append(list(triplet))

#         return listoflist

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # first sort the nums before doing 2 sum logic
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n-2):

            # eliminate dupicates
            if i>0 and nums[i] == nums[i-1]:
                continue

            left = i +1
            right = n-1
            while left < right :
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    res.append([nums[i], nums[left],nums[right]])
                    left +=1
                    right -=1
                    
                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right +1]:
                        right -= 1

                elif total < 0:
                    left+= 1
                else:
                    right -=1
                
        
        return res

            

            
            