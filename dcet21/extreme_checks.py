"""Exact bracket from AE on the circular shear."""

for u, gap in [(9526580, 24), (9526581, 26)]:
    x, y = u*u, 10**14
    A, B = gap, 1
    for j in (4, 3, 2, 1):
        A, B = (j*j+1)*y*A-x*B, y*A
        assert A > 0 and B > 0
    N, D = A*y-2*x*B, y*B
    assert 10**8*N > 8*D if gap == 24 else 10**7*N < -3*D

    print(u, gap, "exact ratio", N, D)
