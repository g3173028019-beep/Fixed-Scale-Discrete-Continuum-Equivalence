"""Finite tests of the sparse compression and conditional tensors of CV."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

import numpy as np


def path(length,theta):
    x = [0]*(length+1)
    x[length] = F(1)  # final value represents x_l/sqrt(l)
    x[length-1] = 1-length*theta
    for k in range(length-1,0,-1):
        x[k-1] = (2-theta)*x[k]-x[k+1]
    d = theta+(x[1]-x[0])/x[0]
    assert min(x) >= 1-2*length**2*theta and max(x) <= 1
    assert 0 <= d <= 1 and (1+d-theta)*x[0] == x[1]
    assert 1-x[-2] == length*theta
    assert all(2*x[k]-x[k-1]-x[k+1] == theta*x[k] for k in range(1,length))
    return d, x


def rotations(O,length):
    n = len(O)
    H = O.copy()
    factors = []
    for j in range(n):
        for i in range(n-1,j,-1):
            u,v = H[i-1,j],H[i,j]
            norm = np.hypot(u,v)
            if norm:
                G = np.eye(n)
                G[i-1:i+1,i-1:i+1] = np.array([[u,v],[-v,u]])/norm
                H = G@H
                factors.append(G)
    output = [np.diag(np.sign(H.diagonal()))]+[g.T for g in reversed(factors)]
    result = np.eye(n)
    for g in output:
        result = g@result
    assert np.max(abs(result-O)) < 2.e-14
    return output+[np.eye(n)]*(length-len(output))


def compression(n):
    length = (n+1)**2
    theta = [F(i+1,8*n*length**2) for i in range(n)]
    Q = np.zeros(((length+1)*n,n))
    S = np.zeros((len(Q),len(Q)))
    for i,u in enumerate(theta):
        d, v = path(length,u)
        x = np.asarray(v,dtype=float)
        x[-1] *= length**.5
        Q[i::n,i] = x/np.linalg.norm(x)
        B = np.diag([float(1+d)]+[2.]*(length-1)+[1./length])
        for j in range(length):
            B[j,j+1] = B[j+1,j] = -1. if j+1<length else -1/length**.5
        S[i::n,i::n] = B
    f = np.diag(Q[-n:])
    assert min(f) >= 2**-.5
    h = np.arange(n*n,dtype=float).reshape(n,n)
    A = np.sin(h+1) + np.sin(h.T+1)
    diagonal, vecs = np.linalg.eigh(A / np.outer(f,f))
    gates = rotations(vecs.T,length)
    cumulative = np.eye(n)
    for k, gate in enumerate(gates,1):
        cumulative = gate@cumulative
        rows = slice(k*n,(k+1)*n)
        cols = slice((k-1)*n,k*n)
        Q[rows] = cumulative @ Q[rows]
        S[rows,cols] = -gate/(length**.5 if k==length else 1.)
        S[cols,rows] = S[rows,cols].T
    err = max(np.max(abs(Q.T@Q-np.eye(n))),
              np.max(abs(S@Q-Q*np.asarray(theta,dtype=float))),
              np.max(abs(Q[-n:].T@np.diag(diagonal)@Q[-n:]-A)))
    assert err < 1.e-12
    eigs = np.linalg.eigvalsh(S)
    assert min(eigs) >= -1.e-13 and max(eigs) <= 6
    assert max(np.count_nonzero(S,axis=1)) <= 5
    return err


def third_tensor(n):
    unit = np.eye(n)
    directions = list(unit)
    for i,j in combinations(range(n),2):
        directions += [unit[i]+unit[j],unit[i]-unit[j]]
    for i,j,k in combinations(range(n),3):
        directions.append(unit[i]+unit[j]+unit[k])
    directions = np.asarray(directions)
    directions /= np.linalg.norm(directions,axis=1)[:,None]
    rows = list(combinations_with_replacement(range(n),3))
    matrix = np.array([directions[:,i]*directions[:,j]*directions[:,k] for i,j,k in rows])
    desired = np.cos(np.arange(len(rows))+3.)*.11
    weights = np.linalg.solve(matrix,desired)
    delta = .25/len(rows)
    law = []
    for w,v in zip(weights,directions):
        # Solve z-1/z=w/delta on its positive branch without cancellation.
        a = abs(w)/delta
        z = (a+np.hypot(a,2))/2
        if w<0:
            z = 1/z
        law.extend([(delta/(1+z*z),v*z),(delta*z*z/(1+z*z),-v/z)])
    vals,vecs = np.linalg.eigh((np.eye(n)-delta*directions.T@directions)/.75)
    for val,u in zip(vals,vecs.T):
        law.extend([(.75/(2*n),sign*(n*val)**.5*u) for sign in (-1,1)])
    p = np.asarray([p for p,_ in law])
    x = np.asarray([x for _,x in law])
    m3 = np.array([p@(x[:,i]*x[:,j]*x[:,k]) for i,j,k in rows])
    err = max(abs(p.sum()-1),np.max(abs(p@x)),
              np.max(abs(x.T@(p[:,None]*x)-np.eye(n))),np.max(abs(m3-desired)))
    assert min(p)>0 and err<1.e-12
    return err


if __name__=="__main__":
    for length in (1,2,4,9,16,25,64):
        for den in (8,9,17,100):
            path(length,F(1,den*length**2))
    print("CV exact: 28 rational path eigenvector and endpoint checks")
    print("CV numerical: sparse reducing lift max error", max(compression(n) for n in range(1,7)))
    print("CV numerical: conditional third tensors max error", max(third_tensor(n) for n in range(2,8)))
