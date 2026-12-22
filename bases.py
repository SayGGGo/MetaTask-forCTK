class Dict:
    def __init__(self):
        self._pairs = [] # пары
        self._table = [[], [], [], []] # список пар
    
    def __len__(self):
        return len(self._pairs)
    
    def _bucket(self, key):
        index = hash(key) % len(self._table)
        return self._table[index]
    
    def _find(self, key):
        for pair in self._bucket(key):
            if pair[0] == key:
                return pair
        return None
    
    def __getitem__(self, key):
        pair = self._find(key)
        if pair is None:
            raise KeyError(key)
        return pair[1]
    
    def __setitem__(self, key, value):
        pair = self._find(key)
        if pair is not None:
            pair[1] = value
            return
        
        if len(self) == len(self._table):
            self._resize(2 * len(self._table))
        
        pair = [key, value]
        self._pairs.append(pair)
        self._bucket(key).append(pair)

    def __contains__(self, key):
        return self._find(key) is not None
    
    def _resize(self, new_capacity):
        self._table = []
        for i in range(new_capacity):
            self._table.append([])
        for pair in self._pairs:
            self._bucket(pair[0]).append(pair)
    
    def __repr__(self):
        items = [f"{key}: {value}" for key, value in self.items()]
        return "{" + ", ".join(items) + "}"
    
    def __iter__(self):
        for pair in self._pairs:
            yield pair[0]
    
    def items(self):
        for key, value in self._pairs:
            yield key, value
