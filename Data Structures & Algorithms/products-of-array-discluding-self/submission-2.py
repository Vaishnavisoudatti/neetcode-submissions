class Solution:
    # def productExceptSelf(self, nums: List[int]) -> List[int]:
    #     res = []

    #     for i in range(len(nums)):

    #         productL = 1
    #         productR = 1

    #         # multiply all left elements
    #         for p in range(0, i):
    #             productL *= nums[p]

    #         # multiply all right elements
    #         for r in range(i + 1, len(nums)):
    #             productR *= nums[r]

    #         res.append(productL * productR)

    #     return res
     def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] *n
        # this initializes res as [1,1,1,1]

        prefix = 1
        for i in range(n):
            res[i]= prefix
            prefix*=nums[i]
        
        postfix=1
        for i in range(n-1,-1,-1):
            res[i]*=postfix
            postfix*=nums[i]
        
        return res
        