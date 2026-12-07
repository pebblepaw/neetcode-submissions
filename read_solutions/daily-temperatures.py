class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0]*len(temperatures)
        _stack = []

        for i,t in enumerate(temperatures): 

            # monotonic (non-increasing) stack 
            while _stack and t > _stack[-1][0]:
                # update into res, index 2, index 0
                res[_stack[-1][1]] = i - _stack[-1][1]
                # pop stack 
                _stack.pop() # pop right
            
            _stack.append((t, i)) # temp and index

        return res
            
            