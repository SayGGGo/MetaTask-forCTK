import ctypes


class Dict:
    def __init__(self):
        self._length = 0
        self._capacity = 1
        self._keys = self._make_array(self._capacity)
        self._values = self._make_array(self._capacity)
    
    def __len__(self):
        return self._length
    
    def __getitem__(self, key):
        index = self._find_index(key)
        if index == -1:
            raise KeyError(key)
        return self._values[index]
    
    def __setitem__(self, key, value):
        index = self._find_index(key)
        
        if index != -1:
            self._values[index] = value
            return
        
        if self._length == self._capacity:
            self._resize(2 * self._capacity)
        
        self._keys[self._length] = key
        self._values[self._length] = value
        self._length += 1
    
    def __contains__(self, key):
        return self._find_index(key) != -1
    
    def _find_index(self, key):
        for i in range(self._length):
            if self._keys[i] == key:
                return i
        return -1
    
    def _resize(self, new_capacity):
        new_keys = self._make_array(new_capacity)
        new_values = self._make_array(new_capacity)
        
        for i in range(self._length):
            new_keys[i] = self._keys[i]
            new_values[i] = self._values[i]
        
        self._keys = new_keys
        self._values = new_values
        self._capacity = new_capacity
    
    @staticmethod
    def _make_array(capacity):
        return (capacity * ctypes.py_object)()
    
    def __repr__(self):
        items = [
            f"{self._keys[i]}: {self._values[i]}"
            for i in range(self._length)
        ]
        return "{" + ", ".join(items) + "}"
    
    def __iter__(self):
        for i in range(self._length):
            yield self._keys[i]
    
    def items(self):
        for i in range(self._length):
            yield self._keys[i], self._values[i]
