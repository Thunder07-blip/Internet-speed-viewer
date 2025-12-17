import psutil
import time

class NetworkSampler:
    def __init__(self):
        self.prev = psutil.net_io_counters()
        self.prev_time = time.time()

    def sample(self):
        now = psutil.net_io_counters()
        now_time = time.time()

        elapsed = now_time - self.prev_time
        down = (now.bytes_recv - self.prev.bytes_recv) / elapsed
        up = (now.bytes_sent - self.prev.bytes_sent) / elapsed

        self.prev = now
        self.prev_time = now_time

        return down, up  # bytes/sec
