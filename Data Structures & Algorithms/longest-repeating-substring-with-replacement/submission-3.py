class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window 
        left = 0
        right = 0
        res = 0
        freq = {}
        max_freq = 0

        while right < len(s):
            freq[s[right]] = freq.get(s[right],0) + 1
            max_freq = max(max_freq, freq[s[right]])
            while right- left+1 - max_freq  > k:
                freq[s[left]] -= 1
                left+=1

            length = right - left + 1
            if length - max_freq <= k:
                res = max(res,length)
            right+=1
        
        return res



        # trivial approach : calculate all the substrings and check thr response and return max response
        # res= 0
        # for i in range(len(s)):
        #     freq= {}
        #     max_freq = 0

        #     for j in range(i, len(s)):
        #         freq[s[j]] = freq.get(s[j], 0) +1
        #         max_freq = max(max_freq, freq[s[j]])
        #         # #when window_len - max_freq < k : decrement the freq and increment 
        #         length = j-i+1
        #         if length - max_freq <=k:
        #             res = max(res,length)
        
        # return res



        # freq = {}

        # left = 0
        # right = 0
        # maxlen = 0 
        # replacements = 0

        # for char in s:
        #     freq[char] = freq.get(char,0) + 1

        # mostcommonc = max(freq, key = freq.get)

        # while right < len(s):

        #     if s[right] != mostcommonc:
        #         replacements +=1
            
        #     if replacements > k:
         #       if s[left] 


        
                    # here i think increment and chcecek again if right ==mostcommon then continue else again replace - this we can do i think  

                





        # for char in s:
        #     freq[char] = freq.get(char,0)+1
        
        # mostcommon = max(freq, key= freq.get)

        # for c in s:
        #     if c != mostcommon and freq[c] == k:
        #         freq[mostcommon] = freq.get(mostcommon,0) + freq.get(c,0)
        #         break
        #     elif c !=mostcommon and freq[c] >=k:
        #         freq[mostcommon] = freq.get(mostcommon,0)+1
        #         freq[c] =- k

        # final = max(freq,key= freq.get)
        # val = freq[final]

        # return val

# i want to loop the char untyil K times and replace any elems which are inbetween mostcommmon char 




