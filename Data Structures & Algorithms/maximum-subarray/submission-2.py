class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        res = nums[0]
        cur_sum = 0

        for num in nums: 
            if cur_sum < 0: 
                cur_sum = 0 #ignore everything that comes befroe
            cur_sum += num
            res = max(res, cur_sum)

            # if everything is negative, then we're also adding
            # each term, so it'd efffecitvely be the
            # smallest (highest) negative term

        return res