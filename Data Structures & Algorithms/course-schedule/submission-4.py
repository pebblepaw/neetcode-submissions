class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # dfs 
        # if there is a loop 

        # for each course 

        from collections import defaultdict
        
        _courses = set()
        _map = defaultdict(list)
        for course, pre in prerequisites: 
            _map[course].append(pre)
            _courses.add(course)

        
        visited = set() # stack 

        def dfs(course): 

            if course in visited: 
                # cycle detected
                return False
            if not _map[course]: #empty
                return True # cleared to go, it can be cleared
            
            visited.add(course)

            for pre in _map[course]: 
                # for each pre-req, dfs in 
                if not dfs(pre): # if False, i.e. cycle
                    return False
                
                # dfs(is True, cycle completed, i.e. achieveable
            _map[course] = [] 
            visited.remove(course)

            return True

        for course in _courses: 
            if not dfs(course): 
                return False
        return True
            
            