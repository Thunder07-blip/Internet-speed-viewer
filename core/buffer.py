from collections import deque

class CircularBuffer:
    def __init__(self, max_size=300):
        self.buffer = deque(maxlen=max_size)

    def add(self, value):
        self.buffer.append(value)

    def get_all(self):
        return list(self.buffer)
