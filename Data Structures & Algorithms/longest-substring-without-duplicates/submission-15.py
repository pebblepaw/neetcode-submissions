class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        res = 0 
        _set = set()
        l = 0
        for r in range(len(s)): 

            while s[r] in _set: 
                _set.remove(s[l])
                l+= 1
                
            res = max(res, r-l+1)
            _set.add(s[r])
        
        return res


        
        # if len(s) <2: 
        #     return len(s)

        # res = 0 

        # # add the first
        # hm = {s[0]: 1} 
        # l,r = 0, 1
        
        # while l < r and r < len(s): 

        #     while l < r and s[r] in hm.keys(): 
        #         hm.pop(s[l])
        #         l += 1

        #     res = max(res, r-l+1)

        #     hm[s[r]] = 1 # add it 
        #     r += 1 

        # return res
        