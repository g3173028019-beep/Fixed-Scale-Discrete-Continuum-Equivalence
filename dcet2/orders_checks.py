"""Finite diagnostics for O6 (bit timing) and O8 (shift and prefix formulas).

Only Python's standard library is used. The finite checks do not establish
the uniform graph estimates or the independence of infinite families.
"""

from itertools import product
from math import log2


def event_schedule(length):
    """A concrete padded O6 schedule, using two bits per base letter."""
    births, deaths = {}, {}

    def record(events, tick, bits):
        events.setdefault(tick, []).extend(bits)

    def process(start, size):
        if size == 16:
            output = []
            for t in range(1, size + 1):
                bits = [(start, size, t, i) for i in range(2)]
                record(births, start + t, bits)
                output.extend(bits)
            return output
        child = int(size ** 0.5)
        assert child * child == size
        val = int(0.6 * log2(child))
        memory = []
        for j in range(child):
            offset = start + j * child
            local_ticks = [t for t in range(1, child + 1)
                           if t & -t == 2 ** val]
            # For these very small intervals the first and last eligible
            # ticks suffice, and groups can contain many bits.
            early, late = local_ticks[0], local_ticks[-1]
            assert early < late
            label = [(start, size, j, i) for i in range(int(log2(size)))]
            record(births, offset + early, label)
            record(deaths, offset + late, memory)
            memory = label + process(offset, child)
        return memory

    terminal = set(process(0, length))
    starts, stops, live = {}, {}, set()
    max_live = 0
    for t in range(1, length + 1):
        for bit in deaths.get(t, []):
            assert bit in live and bit not in stops
            live.remove(bit)
            stops[bit] = t
        for bit in births.get(t, []):
            assert bit not in starts
            starts[bit] = t
            live.add(bit)
        max_live = max(max_live, len(live))
    assert live == terminal
    assert all(starts[b] < stops.get(b, length + 1) for b in starts)
    return max_live, len(terminal)


def word_pattern_test():
    for d, k in product(range(1, 6), range(1, 10)):
        h = d * k
        n = 5 * h + 1
        used = set()
        for j in range(1, h + 1):
            weights = (h+j, 2*h+j, 3*h+2*j)
            assert weights[0] + weights[1] == weights[2]
            for s in weights:
                assert n-s >= 1 and s not in used
                used.add(s)
        reachable = {0}
        for odd in range(1, 4*k, 2):
            reachable = {s + a*odd for s in reachable for a in (-1, 0, 1)}
        assert reachable == set(range(-4*k*k, 4*k*k + 1))
        assert k * (2*k + 1) <= 4*k*k + 1

    for m in range(1, 14):
        counts = {}
        for bits in product(range(2), repeat=m):
            p = 0
            visits = [0] * (m + 1)
            for b in bits:
                visits[p] += 1
                p += b
            moment = sum(k * c for k, c in enumerate(visits))
            strings = counts.setdefault((p, moment), set())
            assert tuple(visits) not in strings
            strings.add(tuple(visits))
        assert max(map(len, counts.values())) * (m+1)**3 >= 2**m


def rough_digits_test():
    from math import ceil, sqrt

    for gamma in (0, 0.5, 0.9):
        sigma = (1 + gamma) / 2
        B, total, digits, cost = 2**ceil(36/(1-gamma)), 0, [], []
        for j in range(11):
            gap = ceil(B * 2**(sigma*j))
            weight = total + gap
            digits.append(weight)
            total += weight
            m = ceil(sqrt(weight))
            assert weight <= 4*m*m
            cost.append(4*m * (1+4*m)**gamma)
            assert total <= (B+1)*2**j / (1-2**(sigma-1))
        choices = []
        for word in product((0, 1), repeat=len(digits)):
            choices.append((sum(a*b for a,b in zip(digits,word)),word))
        choices.sort()
        maximum = 0
        for (s,left),(t,right) in zip(choices,choices[1:]):
            changed = [i for i,(a,b) in enumerate(zip(left,right)) if a != b]
            j = max(changed)
            assert t-s >= ceil(B*2**(sigma*j))
            maximum = max(maximum, sum(cost[i] for i in changed)/(t-s))
        assert maximum < 1/16
        print(f"O11 gamma={gamma} encoded={len(choices)} largest adjacent cost/gap={maximum:.5g}")


if __name__ == "__main__":
    rough_digits_test()
    for length in (16, 256, 65536):
        peak, boundary = event_schedule(length)
        print(f"O6 length {length} peak bits {peak} terminal bits {boundary}")
    word_pattern_test()
    print("O8 tested d=1..5, k=1..9 and all binary words of lengths 1..13")
