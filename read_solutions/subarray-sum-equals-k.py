class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # sum up to k 

        # must be continguous 

        # move thru it, first character


        # move thru it one time

        res = 0 

        cur_sum = 0 

        from collections import defaultdict

        hm = defaultdict(int) # will return 0 

        hm[0] = 1 # to get a sum of 0, just don't take anyth 

        for i in range(len(nums)): 
            cur_sum += nums[i]

            diff = cur_sum - k
            
            if diff in hm.keys():
            
                res+=hm[diff]
            
            hm[cur_sum] += 1 
            # print('nums', nums[i],'res',res, 'hm', hm)

        return res