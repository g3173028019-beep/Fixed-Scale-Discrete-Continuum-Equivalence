"""Check the finite folded placement and the scalar rational transport identity."""
from collections import Counter
import sympy as sp

def triangle(i,n):
    z=i%(2*n)
    return min(z,2*n-z)
def positions(v,N,H,n):
    if v<=H:
        return [(k*n+triangle(H-v,n) if k<N else N*n+H-v, (H-v)//n)
                for k in range(1,N+1)]
    m=N*(N-1)//2
    i,h=divmod(v-H,n+1)
    if i==m:
        return [(k*n,i) for k in range(1,N+1)]
    # Adjacent rotation order for eliminating successive columns, bottom up.
    p=[q for col in range(1,N) for q in range(N-1,col-1,-1)][i]
    g=min(h,n+1-h)
    return [(k*n+(-g if k==p+1 else g),i) for k in range(1,N+1)]
def diagnostic(N,H,n,w,n2):
    m=N*(N-1)//2
    assert w*(4+m+H/n)<=2*n2
    l=H+m*(n+1)
    P=[positions(v,N,H,n) for v in range(l+1)]
    cells=Counter()
    jumps=0
    for v,rows in enumerate(P):
        for u in range(v+1):
            for k,(x,y) in enumerate(rows):
                addr=(x,triangle(u,n2),u//w+y)
                cells[addr]+=1+(u<v)
                if v<l:
                    xp,yp=P[v+1][k]
                    assert max(abs(xp-x),abs(yp-y))<=1
                if u<v:
                    assert abs(triangle(u+1,n2)-triangle(u,n2))<=1
                    assert abs((u+1)//w-u//w)<=1
                jumps+=int(v<l)+int(u<v)
    for i in range(m):
        mid=H+i*(n+1)+n//2
        assert any(a==b==c==d for a,b,c,d in zip(P[mid],P[mid][1:],P[mid+1],P[mid+1][1:]))
    assert sum(cells.values())==N*(l+1)**2
    assert max(cells.values())<=28
    return len(cells),max(cells.values()),jumps
for data in [(2,54,8,3,30),(3,144,12,5,64),(5,42,10,6,56),(6,87,8,4,64)]:
    print('N,H,n,w,n2',data,'cells,max slots,edge comparisons',diagnostic(*data))
# Rational numerators in the weighted transport, after reordering modulo boundary rank.
x,h,t,b=sp.symbols('x h t b',positive=True)
g=(x**2/(x**2+h**2))**2
r=h**2*x**2/(x**2+h**2)**2
f=(x*b)**2/((x*b)**2+t**2)
e=(h*b)**2/((h*b)**2+t**2)
assert sp.cancel(g*(1-f)*e-r*f*(1-e))==0
print('Weighted transport numerator identity verified.')
