# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         freq = {}
#         for n in nums:
#             freq[n] = freq.get(n,0) + 1
#         result = []

#         revSorted = sorted(freq.items(), key=lambda x:x[1], reverse = True)

#         for i in range(k):  
#             result.append(revSorted[i][0])
        
#         return result
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        # get frequency count
        for n in nums:
            freq[n] = freq.get(n,0)+1
        # create bucket = listing - grouping based on frequency
        bucket_list = [[] for _ in range(len(nums)+1)]

        # now bucketlist shd hold frequency as index and ter value
        for num,count in freq.items():
            bucket_list[count].append(num)
        
        result =[]
        # now loop trouh bucket_list - get high freq to low 
        for i in range(len(bucket_list)-1, 0, -1):
            for num in bucket_list[i]:
                result.append(num)
                if len(result) == k:
                    return result
        
        
        