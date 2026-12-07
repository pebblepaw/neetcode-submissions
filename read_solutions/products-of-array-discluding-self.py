class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # o (n) time -> run thru it once, instead of n^2 
        # without using division operator

        # iterate thru it? 

        # if i multiply everything together each time, that's n^2

        # O(n)

        res = [1]*len(nums)

        # print('res is',res)

        temp = 1 # else it squares ! 

        # for each no. multiply it by everything that comes before it (single pass n)

        # from the 2nd no. (index 1)
        for i in range(len(nums)): 

            # first value should just be first value 
            res[i] = temp # for the 1 index, assigns 1 x the first term

            temp *= nums[i] # * the second term 


        temp = 1 
        
        # print('res is',res)

        # for the 2nd last number 

        for i in range(len(nums)-1,-1,-1): 
           
            res[i] *= temp # multiply it by 1 * the last term 

            temp *= nums[i] # temp *= second last term

        return res

