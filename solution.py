import sys
from math import gcd

_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_SMALL = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)

def is_prime(n):
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1; s = (d & -d).bit_length() - 1; d >>= s
    for a in _BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y = 2; r = 1; q = 1; g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128: lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y if x >= y else y - x) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys if x >= ys else ys - x, n)
        if g != n:
            return g
        c += 1

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n); return
    d = pollard(n)
    factor(d, out); factor(n // d, out)

_cache = {}
def sigma(n):
    v = _cache.get(n)
    if v is not None:
        return v
    fac = []
    factor(n, fac)
    fac.sort()
    result = 1; i = 0
    while i < len(fac):
        p = fac[i]; total = 1; power = 1
        while i < len(fac) and fac[i] == p:
            power *= p; total += power; i += 1
        result *= total
    _cache[n] = result
    return result

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data))
    sys.stdout.write("\n".join(str(sigma(x)) for x in nums[1:1 + nums[0]]))

if __name__ == "__main__":
    main()
