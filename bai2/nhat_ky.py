"""Nhat ky chuyen di GrabBike va mo phong mang dong."""
import sys


def simulate_append(n, capacity=1):
    size = 0
    copies = 0
    for _ in range(n):
        if size == capacity:
            copies += size
            capacity *= 2
        size += 1
    return capacity, copies


def build_log(events):
    log = []
    for event in events:
        log.append(event)
    return log


def log_bytes(log):
    return sys.getsizeof(log) + sum(sys.getsizeof(record) for record in log)


if __name__ == '__main__':
    # Giu nguyen thong bao console theo de bai (dung Unicode escape).
    for n in (1, 5, 10, 1000):
        print(f"{n} l\u1ea7n append:", "(capacity, s\u1ed1 tham chi\u1ebfu \u0111\u00e3 ch\u00e9p) =", simulate_append(n))
    log = build_log([f"GB{2000 + k}" for k in range(5)])
    print("Nh\u1eadt k\u00fd 5 chuy\u1ebfn:", log)
    record = "GB2001 | Nguy\u1ec5n V\u0103n An | Qu\u1eadn 1 -> Qu\u1eadn 7 | " + "ghi ch\u00fa " * 50
    print("Byte c\u1ee7a nh\u1eadt k\u00fd 1 b\u1ea3n ghi d\u00e0i l\u1edbn h\u01a1n 400:", log_bytes([record]) > 400)
    print("Nh\u1eadt k\u00fd 100.000 chuy\u1ebfn:", len(build_log([f"GB{k}" for k in range(100000)])), "d\u00f2ng")
