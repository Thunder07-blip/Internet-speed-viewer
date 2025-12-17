def format_speed(bytes_per_sec, unit="KB/s"):
    if unit == "MB/s":
        return bytes_per_sec / (1024 * 1024)
    return bytes_per_sec / 1024
