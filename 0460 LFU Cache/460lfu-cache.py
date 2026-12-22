from collections import defaultdict, OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.minFreq = 0
        self.keyMap = {}                      # key -> (value, freq)
        self.freqMap = defaultdict(OrderedDict)  # freq -> OrderedDict(key -> None)

    def _update(self, key):
        value, freq = self.keyMap[key]

        del self.freqMap[freq][key]

        if not self.freqMap[freq]:
            del self.freqMap[freq]
            if self.minFreq == freq:
                self.minFreq += 1

        self.freqMap[freq + 1][key] = None
        self.keyMap[key] = (value, freq + 1)

    def get(self, key: int) -> int:
        if key not in self.keyMap:
            return -1

        value, _ = self.keyMap[key]
        self._update(key)
        return value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.keyMap:
            _, freq = self.keyMap[key]
            self.keyMap[key] = (value, freq)
            self._update(key)
            return

        if len(self.keyMap) == self.capacity:
            oldKey, _ = self.freqMap[self.minFreq].popitem(last=False)
            del self.keyMap[oldKey]

            if not self.freqMap[self.minFreq]:
                del self.freqMap[self.minFreq]

        self.keyMap[key] = (value, 1)
        self.freqMap[1][key] = None
        self.minFreq = 1