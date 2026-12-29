class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []

        for i in range(len(nums)):

            productL = 1
            productR = 1

            # multiply all left elements
            for l in range(0, i):
                productL *= nums[l]

            # multiply all right elements
            for r in range(i + 1, len(nums)):
                productR *= nums[r]

            res.append(productL * productR)

        return res