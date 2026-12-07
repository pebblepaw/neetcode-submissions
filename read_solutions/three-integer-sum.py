class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort() 
        res = []

        for i, num in enumerate(nums): 

            # 0-index
            l, r = i+1, len(nums) -1 
            if i > 0 and num == nums[i-1]: 
                continue

            while l < r: 
                
                _sum = num + nums[l] + nums[r]
                if _sum == 0: 
                    res.append([num, nums[l], nums[r]]) 
                    l+=1 
                    while l < r and nums[l] == nums[l-1]: 
                        l+=1 

                elif _sum > 0: 
                    r -= 1 
                    while l < r and nums[r+1] == nums[r]: 
                        r -= 1 
                elif _sum < 0: 
                    l += 1 
            
        return res
                
                
                