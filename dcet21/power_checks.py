"""Finite checks of PRL. No asymptotic or existence claim relies on this script."""
import itertools
import random
from collections import Counter, defaultdict

rng = random.Random(1727)


def matching(layers, n):
    """Extract a perfect matching of a regular bipartite multigraph."""
    inc = defaultdict(list)
    for a, b in layers:
        inc[a].append(b)
    match = {}

    def increase(a, covered):
        for b in inc[a]:
            if b in covered:
                continue
            covered.add(b)
            if b not in match or increase(match[b], covered):
                match[b] = a
                return True
        return False

    for a in range(n):
        assert increase(a, set())
    return [(a, b) for b, a in match.items()]


def route(n, k, dest):
    """Layers of positions occupied by tokens indexed by their initial site."""
    if k == 1:
        out = [{x: x for x in dest}]
        tokens = [(i,) for i in range(n)]
        for t in range(2*n):
            for j in range(t % 2, n-1, 2):
                if dest[tokens[j]] > dest[tokens[j+1]]:
                    tokens[j], tokens[j+1] = tokens[j+1], tokens[j]
            out.append({v: (j,) for j, v in enumerate(tokens)})
        assert out[-1] == dest
        return out

    edges = defaultdict(list)
    for x, y in dest.items():
        edges[x[-1], y[-1]].append(x)
    col = {}
    for c in itertools.product(range(n), repeat=k-1):
        for a, b in matching(edges, n):
            key = a, b
            col[edges[key].pop()] = c
            if not edges[key]:
                del edges[key]
    assert not edges

    def stack(partition, source, target, join, width):
        groups = defaultdict(dict)
        for v in dest:
            groups[partition(v)][source(v)] = target(v)
        arms = {key: route(n, width, block) for key, block in groups.items()}
        return [{v: join(arms[partition(v)][t][source(v)], partition(v))
                 for v in dest} for t in range(len(next(iter(arms.values()))))]

    u = stack(lambda v: v[-1], lambda v: v[:-1], lambda v: col[v],
              lambda v, a: (*v, a), k-1)
    v = stack(lambda v: col[v], lambda v: (v[-1],), lambda v: (dest[v][-1],),
              lambda w, a: a+w, 1)
    w = stack(lambda v: dest[v][-1], lambda v: col[v], lambda v: dest[v][:-1],
              lambda v, a: (*v, a), k-1)
    assert u[-1] == v[0] and v[-1] == w[0] and w[-1] == dest
    return u + v[1:] + w[1:]


def verify(n, k, dest):
    layers = route(n, k, dest)
    assert len(layers) == 1 + 2*n*((1 << k)-1)
    for t, layer in enumerate(layers):
        assert set(layer.values()) == set(dest)
        if t:
            assert all(sum(abs(x-y) for x, y in zip(layers[t-1][v], layer[v])) <= 1
                       for v in dest)
    return layers


def diagnostic():
    cases = 0
    for n in range(1, 8):
        src = [(i,) for i in range(n)]
        for endpoints in itertools.permutations(src):
            verify(n, 1, dict(zip(src, endpoints)))
            cases += 1
    print("Odd-even permutations checked", cases)
    for k, n in [(2, 3), (2, 7), (3, 4), (4, 3)]:
        src = list(itertools.product(range(n), repeat=k))
        dst = src.copy()
        for trial in range(15):
            rng.shuffle(dst)
            verify(n, k, dict(zip(src, dst)))
        print("Perfect-matching routings checked", k, n, trial+1)
    for k, n in [(1, 16), (2, 16), (3, 8)]:
        src = list(itertools.product(range(n), repeat=k))
        dst = src.copy()
        rng.shuffle(dst)
        dest = dict(zip(src, dst))
        data = verify(n, k, dest)
        count = Counter()
        max_jump = 0
        for p in src:
            L = rng.randrange(n, 2*n)
            seq = [(*p, h) for h in range(n//4+1)]
            for h in range(1, n//4+1):
                step = h*(len(data)-1)//(n//4)
                seq.append((*data[step][p], h+n//4))
            seq.extend((*dest[p], h) for h in reversed(range(n//2)))
            repeat = L-n
            seq = [pt for t, pt in enumerate(seq)
                   for _ in range(1+int(0 < t <= repeat))]
            assert len(seq) == L+1
            assert seq[0] == (*p, 0) and seq[-1] == (*dest[p], 0)
            count.update(seq[1:-1])
            max_jump = max(max_jump, max(max(abs(x-y) for x, y in zip(u,v))
                           for u,v in zip(seq, seq[1:])))
        assert max(count.values()) <= 6
        assert max_jump <= 8*((1 << k)-1)
        print("Subdivision n, box side, occupation, jump", k+1, n,
              max(count.values()), max_jump)


if __name__ == '__main__':
    diagnostic()
