class Solution:
    def findMin(self, nums: List[int]) -> int:
        minelem = nums[0]
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                continue
            else:
                minelem = nums[i+1]
                break

            # if nums[i] < num[i+1]:
            #     continue
            # else:
            #     minelem = nums[i]
            #     break
        return minelem