# class Solution:
#     def trap(self, height: List[int]) -> int:
#      # donttry to find [pairs and their areaa but insted -calculate water at eavch ht[i] water at i =  min(left max,right_max) -ht[i] calculate water at each i
#      n = len(height) 
#      max_water = 0 
#      sum_w = 0
#      for i in range(n):
#         left_max = 0
#         right_max =0 
#         for j in range(0,i):
#             left_max= max(left_max,height[j])
#         for k in range(i+1,n):
#             right_max= max(right_max,height[k])
#         water = min(left_max,right_max) - height[i]
#         if water > 0:
#             sum_w += water
#         else:
#             continue
#      return sum_w  

# class Solution:
#     def trap(self, height: List[int]) -> int:
#         # Don't try to find pairs and their areas.
#         # Instead, calculate water at each height:
#         # water at i = min(left_max, right_max) - height[i]

#         n = len(height)
#         sum_w = 0

#         prefix = [0] * n
#         suffix = [0] * n

#         left_max = 0
#         right_max = 0

#         # Build prefix
#         for j in range(n):
#             prefix[j] = max(left_max, height[j])
#             left_max = max(height[j], left_max)

#         # Build suffix
#         for k in range(n - 1, -1, -1):
#             suffix[k] = max(right_max, height[k])
#             right_max = max(height[k], right_max)

#         # Calculate water
#         for i in range(n):
#             water = min(prefix[i], suffix[i]) - height[i]

#             if water > 0:
#                 sum_w += water

#         return sum_w

class Solution:
    def trap(self, height: List[int]) -> int:
        # Don't try to find pairs and their areas.
        # Instead, calculate water at each height:
        # water at i = min(left_max, right_max) - height[i]

        n = len(height)
        sum_w = 0

        left_max = 0
        right_max = 0

        left = 0
        right = n-1

        while left < right :
            #as we move inward calculate left_max and right_max 
            left_max = max(height[left],left_max)
            right_max = max(height[right], right_max)

            if left_max < right_max :
                water = left_max - height[left]
                left+=1
            else:
                water = right_max - height[right]
                right-=1

            if water > 0:
                sum_w += water 
        
        return sum_w