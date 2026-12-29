# Four insertions at arbitrary positive waits on a single one-dimensional lattice

This construction works for every smooth source at one prescribed positive time. The products of the observed eigenfunctions may have infinite spectral support, and that support may reach every energy. A finite list of such products starts a block tridiagonal representation of heat. Small hidden eigenvalues make that matrix compatible with a positive nearest-neighbor motion of the blocks.

## 1. Result and scope

**Theorem CF.** Fix independently a closed connected smooth Riemannian manifold \(Y\) with probability volume, \(K=e^{-\tau\Delta}\) for any \(\tau>0\), a finite complete nonconstant band \(V\) through energy \(\Lambda\), and a spacing \(a>0\). There is a single reversible positive semidefinite stochastic transition \(P\) on the whole lattice \(a\mathbb Z\), with positive probability masses, satisfying all of the following.

1. All jumps have a common finite length bound, every nearest-neighbor pair communicates, the degree is bounded, and all positive transition probabilities have a common positive lower bound.
2. The entire spectral subspace at multipliers at least \(\beta=e^{-\tau\Lambda}\) is unitarily identified with \(V\), preserving the constant and the actual restricted step. The observable values have finite image.
3. All stationary words on that band through four insertions agree at **arbitrary strictly positive integer waits**, with no upper bound on any wait. More generally one may allow zero waits in the first and last positions of a four-insertion word provided its central gap is strictly positive. All three-insertion words agree even with zero waits.

This proves a genuine bounded-degree result for generic smooth bands with cyclic squares, where arbitrary-wait comparison through four insertions already requires infinitely many sites. It leaves open the full positive-gap problem for generic sources without a growth restriction. Indeed the rank bounds of [E](generic_growth.md) and [CE](curvature_surface.md) exclude the full protocol on this very spatial class.

## 2. A baseline on lattice cells

Use cells \(j\in\mathbb Z\) with the same finite number of sites per cell, to be specified. Set
\[
    s=\beta/32,\qquad \rho=s^2,\qquad
    \pi_j=\frac{1-\rho}{1+\rho}\rho^{|j|},\qquad
    p=\frac{1-4s}{1+\rho}.
\]
At every nonzero cell move toward 0 with probability \(p\), away from 0 with probability \(p\rho\), and otherwise hold. At 0 move to each neighbor with probability \(p\rho\). This defines the reversible matrix \(B\) with masses \(\pi\). The symmetric counting-coordinate matrix \(\widehat B_{jk}=\sqrt{\pi_j/\pi_k} B_{jk}\) has off-diagonals \(ps\), interior diagonal \(4s\), and diagonal \(1-2p\rho\) at 0. It is positive by diagonal dominance and all its nonzero entries are at least \(s/2\). On functions vanishing at 0 its Rayleigh quotient is at most \(6s\). Its norm off constants is therefore at most \(6s<\beta\), since a violating vector perpendicular to constants and the constant itself would span a two-dimensional violating space containing a nonzero vector vanishing at 0.

Write \(1,\phi_1,\phi_2,\ldots\) for a real complete orthonormal eigenbasis ordered by increasing energy with repetitions, \(b_i=e^{-\tau\lambda_i}\), \(M_i=\|\phi_i\|_\infty\). Suppose the observed nonconstant indices are \(1,\ldots,m\). Put \(D=m(m+1)/2\). Let \(c_*>0\) be the minimum of the heat density on the compact square. We use \(\sum_{i\ge1}b_i M_i^2<\infty\) as established in [TN](../reconstruction_20261226/dimension_bands_sphere.md).

Choose \(0<\epsilon\le1/8\) sufficiently small that \(12\epsilon\sum_{i\ge1} b_i M_i^2<c_*/4\). Put
\[
     c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},
           \qquad \zeta=\frac{\epsilon^2(1-c)}{1+\epsilon^2}>0.
\]
Here \(0<c<1\) by the mean value theorem. For a larger finite complete cutoff through index \(N\ge m\) put \(L_N=\operatorname{span}\{1,\phi_1,\ldots,\phi_N\}\) and
\[
           h_{uv}=(I-\Pi_{L_N})(\phi_u\phi_v)
                         \quad(1\le u\le v\le m).
\]
Choose \(N\) so large that
\[
 \sum_{i>N} b_i M_i^2<c_*/4,\qquad
 2D b_{N+1}/s<c_*/4,\qquad
 \frac{2D^2}{\sqrt{\pi_0}\zeta}\max_{u,v}\|h_{uv}\|_2\le\frac12 .
                                                                    \tag{1}
\]
All three are possible since only finitely many observed products occur. This parameter order does not require any bound on the supremum norms of normalized residuals.

## 3. Exact high spectral action in bounded blocks

In \(L_N^\perp\) let \(E_j\) be the span of \(K^\ell h_{uv}\) for \(0\le\ell\le j\). Set \(E_{-1}=0,\ H_j=E_j\ominus E_{j-1}\) for \(j\ge0\). Each \(H_j\) has dimension at most \(D\), since only \(D\) additional vectors enter. Their closed sum \(H\) reduces \(K\) by construction and symmetry. Also
\[
                          K H_j\subseteq H_{j-1}\oplus H_j\oplus H_{j+1}.
\]
Indeed \(K E_j\subseteq E_{j+1}\) and \(K E_{j-2}\subseteq E_{j-1}\). Missing blocks are zero. Choose an orthonormal basis \(\psi_{j,\alpha}\) in each block. In these coordinates the restriction of \(K\) has a block tridiagonal symmetric matrix \(J\) of norm at most \(b_{N+1}\) and \(J\ge0\). Pad by zero to \(D\) coordinates in each cell, and extend by zero to the negative cells. This defines \(J\) on \(\ell^2(\mathbb Z;\mathbb R^D)\). Write
\[
                    h_{uv}=\sum_{\alpha=1}^D
                                  h_{uv,\alpha}\psi_{0,\alpha},
\]
using zero coefficients in unused slots. No high basis function will be evaluated at a site.

## 4. A finite conditional law with a small prescribed third tensor

Start in each cell with the same finite positive cubature law for a point \(y\in Y\) integrating all products of at most three of the \(N\) selected low functions. Such a law exists by the finite-dimensional convex hull argument, with zero masses discarded. Independently take a symmetric sign \(Z\), independent centered variables \(V_i\) for \(1\le i\le N\) with
\[
       \mathbb P(V_i=0)=1/2,\qquad
       \mathbb P(V_i=\sqrt2)=\mathbb P(V_i=-\sqrt2)=1/4 ,
\]
and \(D\) independent symmetric signs \(C_\alpha\), also independent of the previous variables. Use the values
\[
       A_i=\frac{\phi_i(y)+
                \epsilon(\sqrt c\,Z\phi_i(y)+\sqrt{1-c}\,V_i)}
                              {\sqrt{1+\epsilon^2}} .
\]
For \(u\le v\le m\), the \(D\) random variables \(T_{uv}=V_uV_v-\delta_{uv}\) are orthonormal, centered and bounded by 2. For a diagonal entry this uses \(\mathbb E V_u^4=2\). They are orthogonal to every \(V_i\) by symmetry.

Keep the starting law for \(j\ne0\). In cell 0 multiply its probabilities by the density
\[
                1+\sum_{u\le v\le m,\alpha}
                       \frac{h_{uv,\alpha}}{\sqrt{\pi_0}\zeta}
                                       T_{uv}C_\alpha.           \tag{2}
\]
The mean of this density is 1 and by (1) it lies between \(1/2\) and \(3/2\). Denote these conditional laws by \(\nu_j\). All outcomes are present in every cell with a common positive lower probability.

In each cell \(1,A_1,\ldots,A_N,C_1,\ldots,C_D\) are orthonormal. Indeed averaging out the \(C_\alpha\)'s leaves the complete low law unchanged, a single \(V_i\) is orthogonal to each \(T_{uv}\), and all third moments of the starting \(C\)'s vanish. The threefold low expectations agree exactly with the continuum values by the identity
\[
         \mathbb E_{\nu_j} A_i A_l A_t
          =\frac{1+3c\epsilon^2}{(1+\epsilon^2)^{3/2}}
                              \int_Y\phi_i\phi_l\phi_t
          =\int_Y\phi_i\phi_l\phi_t .
\]
Terms with two \(V\)'s vanish by centering of the remaining continuum function. In the tilted third moments, orthogonality of the \(T\)'s leaves precisely the term with two \(V\)'s, giving
\[
       \mathbb E_{\nu_j} A_u A_v C_\alpha
               =\mathbf1_{\{j=0\}}\, h_{uv,\alpha}/\sqrt{\pi_0}
                          \qquad(1\le u\le v\le m).             \tag{3}
\]
Finally \(|A_i-\phi_i(y)|\le4\epsilon M_i\), \(|A_i|\le2M_i\) since \(M_i\ge1\) and \(|V_i|\le\sqrt2\). These inequalities are pointwise on the finite outcome set.

## 5. The stochastic transition

The site masses are \(\pi_j\nu_j(z)\) for outcomes \(z\) in cell \(j\). For a function \(G\) write \(G_0(j)=\mathbb E_{\nu_j}G\), \(G_i(j)=\mathbb E_{\nu_j} A_i G\), and \(G^{\rm h}_{j,\alpha}=\sqrt{\pi_j}\mathbb E_{\nu_j} C_\alpha G\). Define
\[
 (PG)(j,z)=(B G_0)(j)+\sum_{i=1}^{N} b_i A_i(z)(B G_i)(j)
                +\pi_j^{-1/2}\sum_\alpha C_\alpha(z)(J G^{\rm h})_{j,\alpha}.
                                                                    \tag{4}
\]
This is the orthogonal sum of \(B\), the operators \(b_i B\), \(J\), and zero. It is positive semidefinite, self-adjoint, and fixes the unit. For an entry to \((k,z')\) with \(B_{jk}>0\), divide by \(B_{jk}\nu_k(z')\). The quotient is
\[
          1+\sum_{i=1}^N b_i A_i(z) A_i(z')
             +\frac{C(z)^{\mathsf T}J_{jk} C(z')}{\widehat B_{jk}} .
\]
The first sum with the constant differs from the true heat density at the cubature points by less than \(c_*/2\), by (1) and the low product error \(12\epsilon M_i^2\). The last term has magnitude at most \(2D b_{N+1}/s<c_*/4\). Thus the quotient is at least \(c_*/4\). When \(B_{jk}=0\), the block \(J_{jk}\) is zero as well. This proves stochasticity and the uniform probability floor. The entire spectrum above or at \(\beta\) consists of the unit and the \(m\) designated functions \(A_i\). Indeed the complements to constants in each \(B\) channel are bounded by \(6s<\beta\), the omitted low modes lie strictly below threshold, and the high block has norm at most \(b_{N+1}<\beta\).

If there are \(M\) conditional outcomes per cell, number them \(0,\ldots,M-1\) and use the point \(a(Mj+z)\). This is all of \(a\mathbb Z\). Every nearest neighbor communicates, and the maximum jump is at most \((2M-1)a\). Consecutive mass ratios are bounded in both directions. The construction fixes \(M\) and all probabilities for the specified continuum band and time.

## 6. Verification of the exact order

There is an isometry \(U:L_N\oplus H\to L^2(\pi\nu)\) taking \(1\mapsto1\), \(\phi_i\mapsto A_i\) for \(i\le N\), and \(\psi_{j,\alpha}\mapsto \mathbf1_{\{\mathrm{cell}=j\}}\pi_j^{-1/2}C_\alpha\) on actual block indices. Formula (4) gives \(PU=UK\). The third tensors and (3) imply for every pair \(u,v\in V\)
\[
                (Uu)(Uv)-U(uv)\ \in\ \ker P .                   \tag{5}
\]
In fact the mean and all \(A_i\)-coefficients of the first term are the corresponding continuum coefficients, constant over cells. The normalized high coefficients are exactly those of \(h_{uv}\) in block zero, extended bilinearly from (3). The unused orthogonal components are killed by (4). Product with the unit is automatic.

For four arguments \(a_1,\ldots,a_4\) and gaps \(n_1,n_2,n_3\), pair the first two and the last two by reversibility. The two discrete vectors are \((U K^{n_1}a_1)(U a_2)\) and \((U a_3)(U K^{n_3}a_4)\), with \(P^{n_2}\) between them. Both products in (5) have inputs in \(V\). When \(n_2\ge1\) their kernel errors disappear. Intertwining and isometry give the exact continuum tensor. For three arguments use the low third tensor with the outer two propagated arguments. This establishes all asserted cases, including coincident outer times. \(\square\)

For a fifth observed factor, the middle insertion can act between arbitrary vectors generated by the two outer pairs. It would test the compression of multiplication on \(H\), which (2)–(5) do not prescribe. On a source with a cyclic square this tests the whole reached Hilbert space. This is the precise additional difficulty at order five.

## 7. A longer-horizon consequence and a six-insertion boundary

Write \(R_j\) for the half-word spaces of [Theorem B](../reconstruction_20261226/time_moments.md). If \(r\ge2\) and \(R_{r-1}\) is finite dimensional, a single model on a line as above realizes all strictly positive-gap words through \(2r\) insertions, even if \(R_r\) is infinite dimensional. Indeed \(R_{r-1}\) is heat invariant and lies in some larger finite complete band \(V'\). Apply CF to \(V'\). In building a half word of length at most \(r\) on the original band, the input at each multiplication lies in \(V'\). Formula (5) therefore applies at each multiplication, and the next positive propagation removes the error. Pair the halves across a positive gap. The larger complete-band comparison retains completeness at the original threshold as well.

There is a converse phenomenon when the translates of the pair products are dense. Suppose the closed span of \(K^a(uv)\) with \(a\ge1\) and \(u,v\in V\) is all of \(L^2(Y)\), as occurs for the scalar cyclic-square setting of [Theorem P](../reconstruction_20261226/generic_probe.md). A reversible model with bounded observed functions and one unital band identification matching every strictly positive-gap word through **six** insertions already matches them at all lengths. To see this, identify each twice-inserted propagated state with its discrete counterpart by the four-insertion Gram matrix. Pairs with coincident times are unnecessary. For an internal gap of one, the continuum pair is \(K^a(u K v)\), and \(K\) maps \(V\) onto \(V\). Thus the pair states are dense and give the isometry \(U\). Including the unit gives \(U1=1\). The equality \(PU=UK\) follows by shifting the outer gap. For a pair state \(h\) and observable \(f\), the five-insertion words give the projection of \(P M_{Uf}U h\) onto the image of \(U\) as \(U K M_f h\). The six-insertion words give equality of the squared norms, leaving no perpendicular part. The identities extend by continuity. Iterating proves the full equivalence. In particular these sources with exponential growth as in E or CE admit all four-insertion words on a line but no six-insertion comparison on a subexponential graph. This argument does not classify order five.

For a five-insertion existence result at sufficiently long fixed time, see [CV](curvature_five.md). The [finite diagnostic for CF](curvature_four_checks.py) uses an artificial orthogonal spectral system with a nonzero tail and a negative off-diagonal high entry. It checks 656 pair correlations and the parameter bounds exactly, and tests both conditional laws numerically on 3,456 outcomes. The proof for smooth sources is analytic.
