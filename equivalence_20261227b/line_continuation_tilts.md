# An alternative finite-support and rooted growth proof by radial norms

This proof uses [LCG](line_continuation_germs.md), the finite rank of \(W=KE\) over \(\mathbb C(F)\), and only plain heat iterates to force finite spectral support. In particular that step needs no intervening products, triangular inverse or finite-codimension argument. The last section uses a fixed-radius extremal-path test and the rooted counting argument of [SE1](review_sheet.md). This provides an independent route to the conclusion of [LO](line_operator.md) after the shared analytic inputs.

## 1. Separation of rapidly decreasing series

Let \(\lambda_n\) be positive for \(n\ge n_*\), eventually \(A(n+c)^2+B\) with \(A>0\). Suppose a sequence \(a_n\) of infinite support satisfies \(|a_n|\le C e^{-\epsilon n^2}\) for a fixed \(\epsilon>0\). For \(r=0,1,\ldots\) put
\[
             N_r(x)=\left(\sum_{n\ge n_*}|a_n|^2
                                 e^{2nx-2r\lambda_n}\right)^{1/2},
                                    \qquad x>0 .
\]

**Lemma LT.** For every integer \(q\ge1\), one can choose \(q+1\) nonnegative integers \(r\) and a sequence \(x\to\infty\) such that for every choice of integer shifts \(m_r\), each ratio of two distinct members of the list \(e^{m_rx}N_r(x)\) tends to zero or infinity.

**Proof.** Let \(n_r(x)\) be the largest maximizing index of
\[
          H_r(x)=\max_{a_n\ne0}(\log|a_n|+nx-r\lambda_n).
\]
It tends to infinity by infinite support, is nondecreasing in \(x\), and is \(O_r(x)\) by the Gaussian upper bound and any one fixed nonzero coefficient. Also
\[
                 \log N_r(x)=H_r(x)+O_r(\log(2+x)).
\]
Indeed the first \(C'x\) terms contribute at most \(C'x\) times the largest squared term and the remaining terms have a Gaussian tail for sufficiently large \(C'\). For large \(x\), \(n_r(x)\le n_0(x)\) by eventual increase of \(\lambda_n\). Write \(n(x)=n_0(x)\).

If \(\liminf n(x)^2/x=0\), choose a sequence giving that limit. For every fixed \(r\),
\[
              0\le H_0(x)-H_r(x)\le r\lambda_{n(x)}=o(x).
\]
Different integer shifts give exponential separation. Equal shifts give separation since \(N_{r+1}(x)/N_r(x)\to0\). Indeed the normalized squared weights of \(N_r\) escape every finite set by infinite support, and \(e^{-2\lambda_n}\to0\).

If the liminf is infinite, then \(n_r(x)^2/x\to\infty\) for each fixed \(r\). For \(j=n(\delta x)\) with small fixed \(\delta>0\), its logarithmic advantage against every smaller index \(i\) at \(x\) in the \(r\)-tilted sequence is at least
\[
                   (j-i)\big((1-\delta)x-C_r(1+j)\big),
\]
by quadratic growth and maximality at \(\delta x\). Since \(j\le C\delta x\) eventually, choose \(\delta\) small enough to make this positive. Now \(H_r-H_{r+1}\ge\lambda_{n_{r+1}(x)}\) grows faster than \(x\), beating every fixed integer shift. These first two cases work with the first \(q+1\) integers.

In the remaining case choose \(X\to\infty\) with \(n(X)\le C\sqrt X\), while \(n(x)\ge c'\sqrt x\) for all large \(x\). Use the \(2q+2\) integers \(r=0,\ldots,2q+1\). For \(X/2\le x\le3X/4\) the same comparison gives, simultaneously for these \(r\),
\[
              n(x-C_0\sqrt X)\le n_r(x)\le n(x)
\]
for one large fixed \(C_0\). The integral over this interval of \(n(x)-n(x-C_0\sqrt X)\) is \(O(X)\) by monotonicity. Thus except on a subset of length \(O(X^{3/4})\) the difference is at most \(X^{1/4}\).

In addition we may require along our chosen sequence of \(x\)'s
\[
               \inf_n|\xi x-\lambda_n|\ \longrightarrow\infty
                              \quad\text{for every }\xi\in\mathbb Q_{>0}.
                                                                  \tag{T1}
\]
For each fixed \(\xi\), the points at distance at most \(X^{1/4}\) in this test occupy length \(O_\xi(X^{3/4})\), since only \(O_\xi(\sqrt X)\) terms of the quadratic sequence are relevant. Impose successively the first \(j\) positive rationals on sufficiently large intervals, along with the preceding maximizer condition. Pass to a subsequence such that \(\lambda_{n(x)}/x\to L\in(0,\infty)\). The other chosen maximizing indices differ by \(O(X^{1/4})\), giving the same limit. The inequalities
\[
          r\lambda_{n_r(x)}\le H_0-H_r\le r\lambda_{n(x)}
\]
therefore imply \(\log N_r(x)=\log N_0(x)-rLx+o(x)\) for all these integers.

If \(L\) is irrational all shifted slopes are distinct. Otherwise put \(Y_r=e^{rLx}N_r(x)\) and \(\delta_x=\inf_n|Lx-\lambda_n|\to\infty\) by (T1). The sequence \(Y_r\) is log-convex in \(r\) by Cauchy–Schwarz. In addition
\[
                        Y_{r-1}^2+Y_{r+1}^2
                              \ge e^{2\delta_x}Y_r^2
\]
at every interior index by termwise comparison. Its successive logarithmic differences are nondecreasing, and at most one of them can have magnitude below \(\delta_x/2\) for all sufficiently large \(x\). Otherwise two adjacent ones have this property, violating the displayed inequality. Among the \(2q+1\) differences there are consequently \(q\) consecutive ones all at least \(\delta_x/2\) or all at most \(-\delta_x/2\). Fix such a block and sign by a further subsequence. Take its \(q+1\) indices. Different shifted slopes give exponential separation, and equal shifted slopes give separation by the ratios of these \(Y_r\)'s. This proves the lemma. \(\square\)

## 2. Application to a single surviving germ

Suppose some \(w\in W\) has infinite support on the effective interval. By (G2) of LCG one fixed terminal row \(R_i\) detects infinitely many of its nonzero high coefficients. Use
\[
      a_n=\alpha_{in}\langle\phi_n,w\rangle,\qquad
      \lambda_n=\tau\nu_n
\]
on the high part. These satisfy the lemma by (G1)–(G2) and the positive heat factor in \(w\). For fixed \(r\ge0\), integrate the squared modulus of the normalized germ \(z^{-\beta}R_i K^r w\) on \(|z|=e^{-x}\) along one full turn, using normalized angular measure on a fixed lift. Its \(L^2\) norm is
\[
                              (1+o(1))N_r(x).                    \tag{T2}
\]
Indeed retaining only the leading terms \(a_n e^{-r\lambda_n}z^{-n}\) gives exactly that norm by orthogonality. The \(j\)-th correction in the nonlogarithmic series in (G6) has norm at most \(C^j e^{-jx}N_r(x)\) by the same orthogonality, since the geometric coefficient bound there holds for all \(j\ge0\). Sum over \(j\ge1\). The other high terms, including the logarithms, have positive exponents after normalization and are bounded by \(O(1+x)\) by the Gaussian tail and (G6). The finitely many low terms cost at most \(C_r e^{C_r x}\) after increasing the constant, while \(N_r(x)\) exceeds every fixed exponential in \(x\) eventually by infinite support. This proves (T2) even if the normalized germ is not single valued.

Apply LT with the finite field rank \(q\) of \(W\). The selected \(q+1\) vectors \(K^r w\) all belong to \(W\). A dependence over \(\mathbb C(F)\), after clearing denominators, gives
\[
                      \sum_r P_r(F)K^r w=0
\]
with at least one nonzero polynomial \(P_r\). Transfer it to the selected row by LCG. Each nonzero coefficient function \(P_r(F(z))\) is a nonzero rational function and has modulus \((c_r+o(1))e^{m_rx}\) uniformly on this turn for a positive constant \(c_r\) and integer \(m_r\). By LT and (T2), one term dominates the sum of the norms of all others along the selected sequence. This contradicts the triangle inequality. Thus every \(w\in W\), and then every member of \(E\) by injectivity of the heat multipliers, has finite spectral support.

Finite interpolation in \(K\) on the support of each individual row now gives \(E=KE\), and density shows that \(E\) contains each reached eigenfunction. Hence multiplication by \(F\) takes every eigenfunction to a finite spectral sum. For \(d=-a\) in LCG, any high column \(F\phi_n\) has maximum spectral index exactly \(n+d\). Indeed the highest negative power of a finite high spectral vector over the detecting rows is exactly its maximum index by (G2)–(G3), and multiplication by the germ of \(F\) shifts that maximum by \(d\). The low exceptions have a common finite pole bound. A negative \(d\) would contradict the reverse entry by symmetry at \(n+d\). Thus \(d>0\) and the high matrix is banded with outermost index shift \(d\).

The shifted limits (X2) of [LCX](line_continuation_cut.md) now imply \(\widehat F(l)=0\) for all \(|l|>d\). Moreover \(\widehat F(d)\ne0\), since the Laurent polynomial has order \(-d\) at zero and is even in angle. Choosing the real eigenvector signs of LCX, the outer coefficients \(\langle\phi_{n+d},F\phi_n\rangle\) approach \(\widehat F(d)\), so are uniformly bounded away from zero in absolute value at high indices.

## 3. A fixed-radius rank test

Here the scalar-input case of the extremal-path argument in [J1](../dimensions_20261227/intrinsic_jacobi.md) suffices. The shift \(d\) may exceed one, the outer entries may have signs, and the matrix is allowed finitely many exceptional columns. I give the details because a pointwise finite spectral support bound alone gives no common spatial radius.

Write \(b_n=e^{-\tau\nu_n}\), with \(b_n=B'e^{-A(n+c)^2}\) at high indices for fixed \(B',A>0\). Fix a positive integer \(k\). Consider the \(6k\)-letter words in \(K,M_F K\) having exactly \(k\) occurrences of \(M_F K\), in order of application. Then for a finite threshold \(T(k)\), any initial vector \(u\) with more than \(T(k)\) nonzero entries in the \(\phi_n\)-basis has word span of dimension at least \(k^2+1\).

To see this, choose arbitrarily high, sufficiently separated blocks of \(4dk+1\) consecutive indices meeting the support. Only \(2(k^2+1)\) blocks are needed, with prescribed finite lower and separation bounds depending on \(k\). A sufficiently large support count guarantees them by greedy deletion of the bounded initial segment and a fixed finite number of neighboring indices per choice. In each block take a maximizer \(p\) of \(|u_p|b_p^{3k}\). In at least one direction \(\sigma=\pm1\), the next \(2dk\) indices from \(p\) are still in the block. Select \(k^2+1\) blocks with the same direction. Their output indices are \(p+\sigma dk\). Choose all blocks high enough that every reversed path from such an output over the selected \(k\) marked steps stays in the high banded regime. This is possible since only finitely many low columns are exceptional and each has finite support.

For an occurrence schedule let \(r_j\) count the marked steps among the first \(j\) letters. The unique extreme path from \(p\) has coefficient
\[
       u_p C_{\sigma,k}(p)b_p^{6k}
         \exp\!\left(-2A\sigma d(p+c)S-Ad^2 V\right),\qquad
     S=\sum_{j=0}^{6k-1} r_j,\quad V=\sum_{j=0}^{6k-1}r_j^2 .
\]
Here \(C_{\sigma,k}(p)\) is the product of the extreme multiplier entries, independent of the schedule and uniformly bounded away from zero for fixed \(k\).

When \(\sigma=+1\), place the marked letters in the last \(2k\) slots. Any other contributing input is \(p+l\) with \(1\le l\le 2dk\). It pays the heat ratio \((b_{p+l}/b_p)^{4k}\) initially. Subsequent positions must be at least those of the extreme path to permit reaching the same output. The input-size ratio is at most \((b_p/b_{p+l})^{3k}\). When \(\sigma=-1\), place the marks in the first \(2k\) slots. The other inputs are \(p-l\) in the corresponding range. At each of the first \(2k\) steps their deficit relative to the extreme path lies between zero and \(l\), since it only decreases and ends at zero. The ratio of heat factors at each step is at most \(b_{p-l}/b_p\) by convexity of the quadratic attenuation, and the remaining \(4k\) slots agree. The input ratio is at most \((b_p/b_{p-l})^{3k}\). Counting the boundedly many paths for fixed \(k,d\) and using the multiplier norm, both cases give relative error tending to zero uniformly over these schedules as \(p\to\infty\).

Moving the \(k\) marks one slot at a time across a \(2k\)-slot block attains \(k^2+1\) consecutive sums \(S\). Use one schedule per sum. After removing nonzero row and column factors the matrix on the tested outputs has entries
\[
               e^{-2A\sigma d p_i j}(1+\epsilon_{ij}),
                          \qquad 0\le j\le k^2 .
\]
Take the initial lower bound large enough for \(|\epsilon_{ij}|\le1/4\). Every other determinant monomial before the relative errors is smaller than the largest by a factor at most \(e^{-2AdD_k}\), if the \(p_i\) are separated by \(D_k\). This follows by exchanging an inversion in the ordering. Choose \(D_k\) so that \((k^2+1)!(5/3)^{k^2+1}e^{-2AdD_k}<1\). The largest term still strictly dominates. This proves the claimed rank bound.

## 4. Contradiction at one center

Suppose \(|B_R(o)|\le C R\) on an unbounded sequence. Use the rooted dyadic merge lemma [SE1, Section 6](review_sheet.md) with the common vector 1. Its length-at-most-\(k\) span has dimension at least \(k+1\) by [CG](../dimensions_20261227/curvature_growth.md). Choose a fixed \(k\) large enough for \(k^2+1>48 C(6k)\). For a vertex whose \(6k\)-ball has at most \(48C(6k)\) elements, the preceding test bounds its spectral support by \(T(k)\), since all word vectors of its row fit inside the ball's row span. The constant coefficient of each row is one. Interpolating its constant spectral component by a polynomial in \(K\) of degree at most \(T(k)\) gives \(1\) within that fixed graph radius of the vertex. These are the two hypotheses of SE1, which contradicts the rooted bound. Thus every complete nontrivial smooth band with a connected reversible comparison at all positive gaps requires
\[
                         |B_R(o)|/R\longrightarrow+\infty
\]
at every center. In particular a separated bounded-jump line never suffices. The argument has kept the heat step and spacing fixed. It gives no polynomial improvement of the growth exponent in general.
