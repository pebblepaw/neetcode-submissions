class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        _stack = [] 

        for i,t in enumerate(temperatures): 
            
            while _stack and t > _stack[-1][0]: # the temp
                # then remove
                
                res[_stack[-1][1]] = i - _stack[-1][1]
                _stack.pop()
            
            _stack.append((t,i))
        
        return res 
            
            