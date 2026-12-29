class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result+= str(len(s)) +"#" +s
        return result

    def decode(self, s: str) -> List[str]:
        # "3#c#t3#dog"
        res = []
        i=0
        while i< len(s):
            j= i
            while s[j] !="#":
                j+=1
            
            word_len = int(s[i:j])
            word=s[j+1: j+1+word_len]
            res.append(word)

            i = j+1+word_len
        return res


            



            