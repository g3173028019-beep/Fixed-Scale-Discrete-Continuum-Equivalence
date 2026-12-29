# The strict global jump obstruction at every order

26 December 2026. This continues [X8–X11](dimension_jump.md). It removes the possible large-order exceptions in X10. The proof for all large orders uses a bounded number of exponentials, independent of the moment order.

For the related existence and optimization results see [X13–X17](dimension_more_local.md) on recovered grids, arbitrary uniform finite subgroups, controlled nonuniformity and quantitative constructions at several times. [X18–X19](dimension_more_curved.md) give the orbit criterion and a complete four-dimensional curved example where the spectral cutoff forces antipodal jumps.

## 1. Result

Fix any \(0<m<1\). For an integer \(q\ge3\), let the stochastic matrix \(P\) on a finite space admit a unit-modulus function \(u\) with
\[
                P u^j=m^{j^2}u^j,\qquad 1\le j\le q .
 \tag{1}
\]
In the reversible comparison with a continuum first phase these identities follow from the stationary tensors through \(2q\) insertions, using only the gaps \(0,1,2\) between two simultaneous groups of \(j\) factors. No point map is needed. Write
\[
              d(x,y)=1-\operatorname{Re}(\overline{u(x)}u(y)).
\]

**Theorem X12.** At every \(q\ge3\) at least one rotation of the optimal scalar row law in X8 has infinite order. Consequently
\[
                       \max_{P_{xy}>0}d(x,y)>b_q
\]
for every finite \(P\) satisfying (1). If in addition \(P\) is reversible with strictly positive stationary law and \(\operatorname{spec}P\subseteq[-1,m]\cup\{1\}\), the maximum exceeds \(b_q\) by a computable **strictly positive amount independent of the site count**, given by X8 equation (3). There are no exceptional real \(m\in(0,1)\) at any of these orders.

Recall the definitions. The law of \(X=\cos(\sqrt{-2\log m}\,G)\) for a standard real Gaussian \(G\) is denoted by \(\mu\). Write \(q=2r-1+\delta\), \(\delta=0\) or 1. The optimal cosines are the \(r\) distinct roots \(\xi_1<\dots<\xi_r\) of the degree-\(r\) orthogonal polynomial for \((1-X)^\delta d\mu\), together with 1 when \(\delta=1\). The bound is \(b_q=1-\xi_1\). Each nontrivial cosine is split into the two signs of its angle with equal probabilities. All the resulting \(q+1\) rotations have strictly positive mass. Equation (1) forces these same first \(q\) conditional moments in every row, and equality of the jump bound forces this entire law in every row, as proved in X8.

The case \(q=2\) differs genuinely. The optimal row can be attained, with a complete band and all waits, at exactly the calibrated grid angles in the regime of [X6](dimension_time.md). The theorem concerns the jump bound relative to the observation order. The optimal row itself is attainable as a probability law on the circle for every order.

## 2. The polynomial of the optimal rotations

Put \(N=q+1\) for the number of rotations. Write their monic polynomial as \(F(z)=\sum_{k=0}^N a_k z^k\). Since the possible extra rotation is 1 and the others occur in conjugate pairs, \(a_0=(-1)^N\). As in X10, the coefficient transformation
\[
       \sum_{k=0}^N a_k m^{k^2} t^k
         =(m^N t-1)\prod_{j=1}^{N-1}(m^{2j} t-1)
 \tag{2}
\]
follows directly by averaging \(F(Z) Z^{-j}=0\) for \(1\le j\le N-1\) under the optimal row law. This supplies the \(N-1\) roots \(t=m^{-2j}\). The constant and leading coefficients supply the last root \(m^{-N}\), including its possible multiplicity.

Suppose every rotation is of finite order. Then \(S=\sum_i z_i=m+m^3+\cdots+m^{2q-1}+m^q\) is an algebraic integer by (2). Since \(q\ge3\), this is a monic polynomial in \(m\), so \(m\) is an algebraic integer. It is nonzero, and its identity embedding has absolute value less than one. Hence it has a conjugate \(x\) of modulus strictly greater than one, since its norm is a nonzero integer. Extend that embedding to a field containing all rotations. Their images are again roots of unity, still in inverse pairs with 1 fixed when present. In particular **all** coefficients of the image of \(F\) are real, even if \(x\) is not.

This conjugate \(x\) cannot be real. For \(x>1\) the image of \(S\) would exceed \(N\). For \(x<-1\) and odd \(q\) it would be below \(-N\). For \(x<-1\) and even \(q\) the arithmetic-geometric mean inequality gives
\[
       -\sum_{j=1}^q |x|^{2j-1}+|x|^q
                       \le -(q-1)|x|^q<1-q ,
\]
impossible for \(q+1\) unit numbers including 1.

Nor is \(x\) purely imaginary. Write \(x=\pm i h\), \(h>1\). The odd-power sum is \(x(1-(-h^2)^q)/(1+h^2)\). For even \(q\) this has nonzero imaginary part and \(x^q\) is real. For odd \(q\) the modulus of the odd-power sum exceeds \(h^q\), since
\[
         1+h^{2q}-h^{q-1}(1+h^2)
                    =(h^{q-1}-1)(h^{q+1}-1)>0.
\]
Thus its imaginary part cannot be canceled by \(x^q\). In either parity the image of \(S\) would not be real. We have proved \(x^2\ne\bar x^2\).

## 3. Coefficient ratios give a bounded exponential identity

For an indeterminate \(x\) put
\[
 c_k(x)=x^{-k^2}[t^k](1+x^N t)\prod_{j=1}^{N-1}(1+x^{2j} t).
\]
The image of \(a_k\) in (2) is \((-1)^{N-k}c_k(x)\). For \(|x|>1\) one has
\[
 c_k(x)=\frac{x^k+x^{N-k}}{1+x^N}
             {N\brack k}_{x^2},\qquad
 {N\brack k}_{y}=\prod_{j=1}^k\frac{1-y^{N-k+j}}{1-y^j}.
 \tag{3}
\]
Indeed the coefficient of \(t^k\) in the product over \(1\le j\le N-1\) is \(x^{k(k+1)}{N-1\brack k}_{x^2}\). This follows by induction, separating subsets containing the last index. Multiplication by the extra factor and division by \(x^{k^2}\) give
\[
       x^k{N-1\brack k}_{x^2}+x^{N-k+1}{N-1\brack k-1}_{x^2}.
\]
Use the product formula to divide the two binomial coefficients by \({N\brack k}_{x^2}\). The respective ratios are \((1-x^{2(N-k)})/(1-x^{2N})\) and \((1-x^{2k})/(1-x^{2N})\). Simplifying gives (3), including the two endpoints by direct evaluation.

All \(c_k(x)\) are nonzero for \(|x|>1\). Put
\[
    v=x^{N+1},\qquad t_k=x^{N+1-2k},\qquad
    A(t)=t(1-vt)(x+t),\qquad D(t)=(t-v)(1+xt).
\]
The consecutive ratios in (3) simplify to
\[
     \frac{c_k(x)}{c_{k-1}(x)}
       =\frac{(1-x^{2(N+1-k)})(x+x^{N+1-2k})}
              {(1-x^{2k})(1+x^{N+2-2k})}
       =\frac{A(t_k)}{D(t_k)}
            \quad(1\le k\le N).
\]
Their reality implies
\[
        A(t_k)\overline{D(t_k)}
          -D(t_k)\overline{A(t_k)}=0.
 \tag{4}
\]
The same identity also holds at \(k=0\) because \(D(v)=0\), and at \(k=N+1\) because \(A(1/v)=0\). Thus there are \(N+2\) consecutive zeros starting at zero.

The expression on the left of (4) is a linear combination of at most **14** exponentials in \(k\). Indeed the monomials \(t_k^i\bar t_k^j\) occur only on
\[
       \{1,2,3\}\times\{0,1,2\}
             \ \cup\ \{0,1,2\}\times\{1,2,3\}.
\]
There are \(9+9-4=14\) pairs, and
\[
        t_k^i\bar t_k^j
           = v^i\bar v^j(x^{-2i}\bar x^{-2j})^k .
\]
Merge equal bases. If \(N+2\ge14\), the Vandermonde matrix at the distinct bases forces the coefficient of every resulting exponential to vanish.

The two pairs \((3,2)\) and \((2,3)\) are the only ones of total degree five. No other base has their modulus since \(|x|>1\). The two bases are distinct since \(x^2\ne\bar x^2\). The coefficient before substitution at \((3,2)\) is \(-v\bar x\ne0\), so after substitution it is still nonzero. This contradicts the Vandermonde conclusion. Therefore all \(q\ge11\) are covered.

For \(3\le q\le10\) apply the exact integer certificates of [X10](dimension_jump.md), already verified through \(q=12\) by [the resultant script](dimension_resultants.py). Thus the arguments overlap at 11 and 12. The proof at \(q=3\) is also given independently in X9. This proves the infinite-order assertion for every \(q\ge3\). A finite set of phase values cannot admit repeated multiplication by an infinite-order rotation at every vertex. Under the spectral hypothesis the positive bound of X8 applies because some simultaneous near-return of the rotations has multiplier strictly between \(m\) and 1. This proves X12. \(\square\)

The use of finite identities in the proof does not require any large-\(q\) approximation. The value of \(q\) is fixed throughout each comparison.
