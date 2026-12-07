class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
   
        if len(s) <2: 
            return len(s)

        res = 0 

        # add the first
        hm = {s[0]: 1} 
        l,r = 0, 1
        
        while l < r and r < len(s): 
            # print('l: ',l ,s[l],'r: ',r, s[r])

            while l < r and s[r] in hm.keys(): 
                hm.pop(s[l])
                l += 1
                # print('step','l: ',l ,s[l],'r: ',r, s[r],'hmkeys', hm.keys())

            
            res = max(res, r-l+1)
            # print('res: ',res)

            hm[s[r]] = 1 # add it 
            # print('added, hmkeys', hm.keys())
            r += 1 

        return res
        