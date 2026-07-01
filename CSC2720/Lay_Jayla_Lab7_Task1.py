class MyCustomMap:
    def __init__(self, N):
        self.size = N
        self.keys = [None] * self.size  # Stores keys
        self.values = [None] * self.size  # Stores corresponding values

    def hash(self, key):
        # TODO: Implement this method as described in the slides
        if isinstance(key, int):
            return key
        elif isinstance(key, float):
            frac = int((key - int(key)))*100
            return frac
        elif isinstance(key, str):
            hash_code = 0
            p = 31
            for i, c in enumerate(key):
                hash_code += ord(c) * (p ** i)
            return hash_code
        else:
            raise Exception('This given key is not supported!')

    def put(self, key, value):
        # TODO: Implement this method as described in the slides
        num_key = self.hash(key)
        index = num_key % 13
        step = 1 + num_key % 11
        i = 0
        while self.keys[index] is not None:
            i += 1
            index = (index + step) % self.size
            if i >= self.size:
                raise Exception("Hash map is full!")
        self.keys[index] = key
        self.values[index] = value

    def get(self, key):
        # TODO: Implement this method as described in the slides
        index = self.hash(key) % self.size
        if self.keys[index] is not None and self.keys[index] == key:
            return self.values[index]
        else:
            return None

    def __setitem__(self, key, value):
        # TODO: Implement this method.
        self.put(key, value)

    def __getitem__(self, key):
        # TODO: Implement this method.
        return self.get(key)


# Example usage
map = MyCustomMap(11)
map.put(10, 'a')
map.put(22, 'b')
map.put(31, 'c')
map[9] = 'd'
map[15] = 'e'

print(map.get(31))
print(map[15])
print(map.get(44))
