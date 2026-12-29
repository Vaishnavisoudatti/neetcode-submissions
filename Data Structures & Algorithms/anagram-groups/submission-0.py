class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #apply sorting and hasmap counter 
        res = defaultdict(list)
        for s in strs:
            sortedS = "".join(sorted(s))
            res[sortedS].append(s)
        return list(res.values())
    