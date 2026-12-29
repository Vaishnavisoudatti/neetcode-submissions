
# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         if not nums:
#             return 0
        
#         sortedList = sorted(nums)
#         longest =1
#         current =1
        
#         for i in range(1,len(sortedList)):

#             if sortedList[i] == sortedList[i-1]:
#                 continue
            
#             if sortedList[i] == sortedList[i-1]+1:
#                 current+=1
#             else:
#                 longest = max(longest,current)
#                 current=1

#         longest = max(longest,current)

#         return longest
            

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest=0

        for num in numSet:
            #start from 1st elem
            if num-1 not in numSet:

                current = num
                streak = 1

                while current+1 in numSet:
                    current+=1
                    streak+=1
                
                longest = max(streak,longest)
        return longest

