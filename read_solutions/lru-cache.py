class LRUCache:

    def __init__(self, capacity: int):
        from collections import OrderedDict

        self.capactiy = capacity
        self._dict = OrderedDict()

    def get(self, key: int) -> int:

        if key in self._dict.keys(): 
            self._dict.move_to_end(key)
            return self._dict[key]
        return -1 
        
    def put(self, key: int, value: int) -> None:
        if key in self._dict.keys(): 
            self._dict[key] = value
            self._dict.move_to_end(key)
        else: 
            if len(self._dict) >= self.capactiy:
                self._dict.popitem(last=False)
            self._dict[key] = value 
        
