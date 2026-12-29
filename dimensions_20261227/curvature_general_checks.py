"""Finite exact checks of the new spatial, degree-two, and holonomy formulas."""

from fractions import Fraction as F
from itertools import product
from bisect import bisect_left


def net_mergers():
    R = 8192
    good = [x for x in range(-R, R+1) if (x**2+19*x+3) % 71 < 9]
    scales = (64, 512, 4096)
    net = good
    vertices = range(-2*R, 2*R+1)
    ancestors = list(vertices)
    counts = []
    for scale in scales:
        centers = []
        for x in net:
            if not centers or x - centers[-1] >= scale//2:
                centers.append(x)
        net = centers
        def nearest(x):
            j = bisect_left(net,x)
            return min(net[max(0,j-1):j+1], key=lambda y: abs(y-x))
        assert all(abs(nearest(x)-x)<scale for x in good)
        ancestors = [nearest(x) for x in ancestors]
        for z in net:
            assert all(ancestors[y+2*R] == z for y in range(z-scale//16,z+scale//16+1))
        counts.append(len(net))
    for r in range(1, 6):
        lhs = sum(s**r*(n-p) for s,n,p in zip(scales,counts,counts[1:]+[1]))
        rhs = (1-F(1,8**r))*sum(s**r*n for s,n in zip(scales,counts))-scales[-1]**r
        assert lhs >= rhs
    print("CA: nested centers", counts, "with all inner balls and telescoping checked")


def eigenmap():
    tests = 0
    for c in map(F, ("-1/2", "0", "1/2", "1", "2", "4")):
        for m in range(1, 7):
            s = 2*m+c
            for i in range(21):
                w = F(i, 20)
                u, l = (1-w+(c+w)/s)/2, (1-w-(c+w)/s)/2
                if min(u,l) < 0:
                    continue
                moment = (s+1)**2*u+(s-1)**2*l
                assert moment == (s**2-1)*(u+l)+2*(1+c)
                if moment >= (1+c)*(s*s+1+c-c*c):
                    continue
                assert u > l
                # exp(h) = 4. Recover the same s from different admissible weights.
                A, z = F(4), F(2)**int(2*s)
                mu = [l*z**j+u*z**(-j)+w*A**j for j in range(5)]
                d = [mu[j+1]-A*mu[j] for j in range(4)]
                S = ((d[2]+d[0])*d[1]+(d[3]+d[1])*d[2])/(d[1]**2+d[2]**2)
                w0 = (mu[2]-S*mu[1]+1)/(A**2-S*A+1)
                R = (1-w0)*S+2*w0*A-2*mu[1]
                assert w0 == w and S == z+1/z
                assert (c+w0)**2*(S**2-4)/R**2 == s*s
                assert (c+w0)*(S**2-4)/R == s*(z-1/z)
                tests += 1
    print("CQ:", tests, "admissible weighted return loops, including c <= 0")


def cyclic_holonomy():
    count = 0
    for q in range(2, 8):
        for letters in product((-1,0,1), repeat=6):
            if sum(letters)%q:
                continue
            shifts = []
            prefix = 0
            for x in letters:
                target = -((x-prefix)%q)
                step = target-prefix
                assert (step+x)%q == 0
                assert step in (0, -1, 1, 1-q, q-1)
                shifts += [0]*(q-1)+[step]
                prefix = target
            assert prefix == 0
            def trace(moves):
                ans, y = [], 0
                for e in moves:
                    ans.append(y)
                    y += e
                assert y == 0
                return ans
            S = sum(trace(shifts))
            assert S % q == 0
            c = -q if S > 0 else q
            correction = [c,-c]*(abs(S)//q)
            assert len(correction) <= 2*(q-1)*len(letters)
            correction += [0]*(2*(q-1)*len(letters)-len(correction))
            raw = trace(correction+shifts)
            assert sum(raw) == 0
            for p in (-31,-3,0,1,17):
                assert sum((p+s)**2 for s in raw) == len(raw)*p*p+sum(s*s for s in raw)
            count += 1
    print("CH:", count, "closed twisted words, corrected endpoint and heat exponents")


if __name__ == "__main__":
    net_mergers()
    eigenmap()
    cyclic_holonomy()
