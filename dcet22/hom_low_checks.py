"""Projection budgets of H9 and small complex irreducible dimensions."""
from itertools import combinations_with_replacement
from fractions import Fraction
from math import prod, comb

types = {
    'z': (1,1), 'A1':(1,3), 'A2':(2,8), 'B2':(2,10), 'G2':(2,14),
    'A3':(3,15), 'B3':(3,21), 'C3':(3,21), 'A4':(4,24), 'D4':(4,28),
    'B4':(4,36), 'C4':(4,36), 'A5':(5,35), 'D5':(5,45)
}

expected={
    'G2': {'A2','A1+A1'},
    'A3': {'A2','B2','z+A2','A1+A1','z+A1+A1','A1+A1+A1'},
    'B3': {'G2','A3','z+G2','A1+B2'},
    'C3': {'G2','A3','z+G2','A1+B2'},
    'A4': {'A3','z+G2','z+A3','A1+G2','A2+A2','z+z+G2','A1+A1+B2'},
    'D4': {'B3','C3','B2+B2','A1+A1+G2'},
    'B4': {'D4','G2+G2'}, 'C4': {'D4','G2+G2'}, 'A5':set(),
    'D5': {'B4','C4'}
}
for g,(rank,dim) in types.items():
    if dim<14:
        continue
    candidates={}
    for r in range(1,5):
        for h in combinations_with_replacement([x for x in types if types[x][1]<dim],r):
            rk=sum(types[x][0] for x in h)
            deficit=dim-sum(types[x][1] for x in h)
            if deficit>9 or deficit<2*rk or rk>rank or dim>deficit*(deficit+1)//2:
                continue
            candidates['+'.join(h)]=deficit
    assert set(candidates)==expected[g],(g,candidates)
    print(g,sorted(candidates.items()))

def weyl_dim(g,weight):
    """Compact simple types with row coordinates in an orthogonal weight basis."""
    n=int(g[1:])
    t=g[0]
    if t=='G':
        a,b=weight
        return ((1+a)*(1+b)*(a+b+2)*(a+2*b+3)*(a+3*b+4)*(2*a+3*b+5))//120
    def rows(v):
        if t=='A':
            return [sum(v[i:]) for i in range(n+1)]
        if t=='B':
            return [sum(v[i:n-1])+Fraction(v[-1],2) for i in range(n)]
        if t=='C':
            return [sum(v[i:]) for i in range(n)]
        if t=='D':
            return [sum(v[i:n-2])+Fraction(v[-1]+v[-2],2) for i in range(n-1)]+[Fraction(v[-1]-v[-2],2)]
        raise ValueError(t)
    def numerator(u):
        terms=[a-b for i,a in enumerate(u) for b in u[i+1:]]
        if t!='A':
            terms.extend(a+b for i,a in enumerate(u) for b in u[i+1:])
        if t in 'BC':
            terms.extend(u)
        return prod(terms)
    a=numerator(rows([x+1 for x in weight]))
    b=numerator(rows([1]*n))
    value=Fraction(a,b)
    assert value.denominator==1
    return int(value)

caps={
    'A1':(1,[2]),'A2':(7,[3,3]),'A3':(7,[4,6,4]),
    'B2':(7,[5,4]),'C3':(8,[6,14,14]),'C4':(10,[8,27,48,42]),
    'B3':(8,[7,21,8]),'B4':(10,[9,36,84,16]),'D4':(9,[8,28,8,8]),
    'G2':(10,[7,14])
}
for g,(cap,expected_fundamental) in caps.items():
    r=int(g[1:])
    f=[weyl_dim(g,[int(i==j) for j in range(r)]) for i in range(r)]
    assert f==expected_fundamental,(g,f)
    two=[weyl_dim(g,[int(i==l)+int(j==l) for l in range(r)]) for i,j in combinations_with_replacement(range(r),2)]
    if g!='A2':
        assert min(two)>cap,(g,two)
    else:
        assert sorted(two)==[6,6,8]
    print(g,'fundamentals',f,'smallest degree-two weight',min(two))

# The four columns in the G2 vs A1+A1 tangent test after the first two pivots.
positive={(1,0),(0,1),(1,1),(2,1),(3,1),(3,2)}
pivots={(0,1),(2,1)}
missing=positive-pivots
support={(1,0),(3,2),(-1,0),(-3,-2)}
images=[{(i-a,j-b) for i,j in support}.intersection(missing) for a,b in sorted(pivots)]
assert images==[{(3,1)},{(1,1)}]
assert (support.intersection(missing)|images[0]|images[1])==missing
print('G2 tangent missing roots',sorted(missing),'negative columns',images)


# H10. Additional candidate projections with deficit exactly ten.
types.update({'B5':(5,55),'C5':(5,55),'A6':(6,48),'F4':(4,52)})
want10={
    'G2':{'z+A1'},
    'A3':{'z+z+A1'},
    'B3':{'z+B2','A1+A2'},
    'C3':{'z+B2','A1+A2'},
    'A4':{'G2','z+A1+B2','A1+A1+A2'},
    'D4':{'A1+A3','A2+B2','z+A1+G2'},
    'A5':{'z+A4','B2+A3','z+A1+B3','z+A1+C3','z+B2+G2','A1+A2+G2'},
    'D5':{'A5','G2+B3','G2+C3'},
    'B5':{'D5'},
    'C5':{'D5'}
}
for g,(rank,dim) in types.items():
    if dim<14: continue
    candidates=set()
    for r in range(1,6):
        for h in combinations_with_replacement([x for x in types if types[x][1]<=dim-10],r):
            rk=sum(types[k][0] for k in h)
            if rk>min(rank,5): continue
            if sum(types[k][1] for k in h)!=dim-10: continue
            candidates.add('+'.join(h))
    assert candidates==want10.get(g,set()),(g,candidates)
    print('Deficit ten',g,sorted(candidates))
for g in ['A5','D5']:
    n=5
    weights=[weyl_dim(g,[int(i==j) for j in range(n)]) for i in range(n)]
    assert weights==([6,15,20,15,6] if g=='A5' else [10,45,120,16,16])
    assert min(weyl_dim(g,[int(i==l)+int(j==l) for l in range(n)])
               for i,j in combinations_with_replacement(range(n),2))>10
    print(g,weights)
