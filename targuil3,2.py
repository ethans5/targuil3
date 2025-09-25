import time, sys
from collections import deque
from math import isqrt
#q1
def deep_size(obj, seen=None):
    if seen is None: seen = set()
    oid = id(obj)
    if oid in seen:
        return 0
    seen.add(oid)
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(deep_size(k, seen) + deep_size(v, seen) for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset, deque)):
        size += sum(deep_size(x, seen) for x in obj)
    return size
def build_no_lazy_list():
    t0 = time.perf_counter()
    list1 = list(range(0, 10001))
    dt = time.perf_counter() - t0
    mem = deep_size(list1)
    return list1, mem, dt
def build_range_full():
    t0 = time.perf_counter()
    arr = range(0, 10001)
    dt = time.perf_counter() - t0
    mem = sys.getsizeof(arr)
    return arr, dt, mem
def first_5000_same(arr):
    to=time.perf_counter()
    sub=arr[:5000]
    dt=time.perf_counter()-to
    mem=deep_size(sub)

    return sub, dt, mem
def first_5000_lazy(arr):
    to=time.perf_counter()
    sub=arr[:5000]
    dt=time.perf_counter()-to
    mem=deep_size(sub)
    return sub, dt, mem

full_list, mem_full, dt_full = build_no_lazy_list()
full_r, t_full_r, m_full_r = build_range_full()
sublist, t_sublist, m_sublist = first_5000_same(full_list)
sublist_r, t_sublist_r, m_sublist_r = first_5000_lazy(full_r)

print(f"[non-lazy] temps={dt_full:.6f}s, mem≈{mem_full} octets")
print(f"[ lazy  ] temps={t_full_r:.6f}s, mem≈{m_full_r} octets")
print(f"[sublist] temps={t_sublist:.6f}s, mem≈{m_sublist} octets")
print(f"[sublist_r] temps={t_sublist_r:.6f}s, mem≈{m_sublist_r} octets")
print(f"{type(full_list) == type(sublist)} ({type(full_list).__name__})")
print(f"{type(full_r) == type(sublist_r)} ({type(full_r).__name__})")

#q2

def gen_primes():
    primes = []
    q = 2
    while True:
        is_prime = True
        limit = isqrt(q)
        for p in primes:
            if p > limit:
                break
            if q % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(q)
            yield q
        q += 1

#q3
def taylor_exp(x):
    term = 1
    total=term
    n = 0
    while True:
        yield total
        n += 1
        term *= x / n
        total += term

gexp = taylor_exp(2)
print("\nSommes partielles pour e^2 :")
for _ in range(8):
    print(next(gexp))

