class HashTable:
    def __init__(self, size = 10):
        self.size = size
        self.count = 0
        self.table = [[] for i in range(size)]
    def __str__(self):
        return str(self.table)
    def hash_function(self, key):
        a = 0
        for c in str(key):
            a = a * 31 + ord(c)
        return a % self.size
    def insert(self, key, value):
        index = self.hash_function(key)
        chain = self.table[index]
        if len(self.table[index]) > 0:
            for i, pair in enumerate(chain):
                if pair[0] == key:
                    chain[i] = (key, value)
                    return
        chain.append((key, value))
        self.count += 1
    def delete(self, key):
        index = self.hash_function(key)
        chain = self.table[index]
        for i, pair in enumerate(chain):
            if pair[0] == key:
                del chain[i]
                self.count -= 1
                return True
        return False
    def find(self, key):
        index = self.hash_function(key)
        chain = self.table[index]
        for item in chain:
            if item[0] == key:
                return item[1]
        return None
    def load_fac(self):
        return self.count / self.size
    def values(self):
        list_val = []
        for i in self.table:
            for key, value in i:
                list_val.append(value)
        return list_val
