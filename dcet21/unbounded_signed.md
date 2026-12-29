# US. An exact growth infimum without multiplicity or rank detection

## 1. A scalar test

Use the reached Hilbert space \(\mathcal H\) of the [all-order comparison](../dcet2/lead_frame.md) with its unit \(1\), centered observed eigenletters \(f_1,\ldots,f_b\), multiplication operators \(A_p\) and nonnegative generator \(L\). No point separation, rank or multiplicity condition is imposed. Let \(n_*\) be the least positive dimension admitting a common comparison in that dimension on some finite list of rational rank higher than the dimension, all positive compositions in each gap. Equivalently use some infinite set of positive times with uniform jump bound. The times in this question can be chosen freely. The result gives necessary tests also on any prescribed such list.

Choose a countable connected graph \(X\) of uniform polynomial ball growth, with root \(o\). Write \(V_X(R)=\sup_x |B_X(x,R)|\) and \(\rho(X)=\limsup\log V_X(R)/\log R\). The scalar data for a test on \(X\) are as follows.

* Take real vectors \(v_x\in\mathcal H\) making a Parseval frame. Each uses at most a fixed number \(K\) of energies. Impose
\[
       |\langle v_x,1\rangle|\le C e^{-c\,d_X(o,x)}
                  \quad(x\in X),\qquad c>0.                       \tag{US1}
\]
Zeros are allowed. No sign or lower bound is imposed.
* At each \(x\) put a mark \(d(x)\) in the fixed finite set \(\{0,\pm M e_j:1\le j\le b\}\subset\mathbb R^b\), for some positive integer \(M\). There is no relation required between a mark and any one coordinate of a row. Choose \(s>0\), put \(T=e^{-sL}\), and form the vectors in \(\mathcal H^{b+1}\)
\[
      F_x=(v_x,d_1(x)v_x,\ldots,d_b(x)v_x),\qquad
      G_x=(Tv_x,A_1 Tv_x,\ldots,A_b Tv_x).
\]
Require for some \(C'<\infty\) and every finitely supported list of real test vectors \(\xi_x\in\mathcal H^{b+1}\)
\[
 \left|\sum_x\langle\xi_x,G_x\rangle\right|\ \le\
 C'\left(\sum_x|\langle\xi_x,F_x\rangle|
  +\sum_{\{x,y\}\in E(X)}
        |\langle\xi_x,F_y\rangle+\langle\xi_y,F_x\rangle|\right).
                                                                  \tag{US2}
\]
The edge sum uses unordered nonloop edges. It suffices to take finite spectral test vectors by density. All sums on the right then involve finitely many coordinates.

Let \(\zeta\) be the infimum of \(\rho(X)\) over these tests, infinite if none exists. No stochastic step, hidden cutoff, point placement, positive holding, or gap inequality occurs in (US1)–(US2). The frame may have a redundant part at any energy.

**Theorem US.** The minimum \(n_*\) is finite exactly when \(\zeta<\infty\). Let \(q\) be the algebraic independence rank of the observed gradient algebra as in [C](../dcet2/lead_cost.md). When finite,
\[
       \boxed{\max(q+1,\lceil\zeta\rceil)
                         \ \le\ n_*\ \le\ \lfloor\zeta\rfloor+1 .} \tag{US3}
\]
Every integer \(n>\zeta\) admits one common all-order comparison on a sufficiently late ray of times, with uniform jumps on each compact subinterval, at any prescribed spacing and with positive semidefinite reversible stochastic steps. Thus this infimum determines the minimum away from an integer endpoint. If \(\zeta=k\in\mathbb N\) and some test has \(V_X(R)=O(R^k/\log^b R)\) for \(b>k+1\), then \(n_*=k\). If \(\zeta=q\), then \(n_*=q+1\).

In particular if \(\zeta\) is an integer and the infimum is unattained, \(n_*=\zeta+1\). A realization at the lower value would itself give an attaining test by necessity. These results refine [F](../dcet2/lead_frame.md) by dropping its prescribed positive unit, upper spectral gap, weighted row inequalities and Euclidean placement search from the finiteness test, retaining one scalar inequality instead. No sufficiency at an arbitrarily specified early time is asserted.

## 2. Necessity and the meaning of the scalar inequality

In symmetric counting coordinates an actual comparison has a reached isometry \(J\) with rows \(v_x\), step \(S=S^\top\) and bounded diagonal letter matrices \(D_p\) satisfying
\[
            SJ=JT,\qquad S D_p J=JT A_p .                         \tag{US4}
\]
The support graph uses all listed times. It has uniform polynomial growth of order at most \(n\) by packing. The spectral bound on the rows follows from the exponential interpolation in F. The graph is connected since every stationary step has simple eigenvalue one. Put \(u=J1\). The lazy step \((I+S)/2\) has norm at most \(\theta<1\) off \(u\) by the complete cutoff, and \(u_x=\sqrt{\pi_x}>0\). Comparing its \(l\)-th power at a pair of distance \(>l\) with \(uu^\top\) gives \(u_x u_o\le\theta^l\), hence (US1).

For arbitrary bounded diagonal entries first choose \(M\) so that all tuples lie in the convex hull of the stated finite alphabet. Split each vertex into at most \(2b+1\) copies according to its convex weights. With \(V\) the isometry using square roots of these weights, take \(VJ,VSV^*\) and the diagonal alphabet matrices \(D'_p\). The identities (US4) persist because \(V^*D'_p V=D_p\). Connect the copies over each vertex and across each old edge. This changes the growth bound by a fixed factor and preserves (US1), with an adjusted constant.

Conversely on a proposed graph (US2) is precisely the assertion that (US4) holds with some bounded symmetric real matrix \(S\) supported on its loops and edges, and \(D_p\) the prescribed marks. Indeed the linear map from the list \(\xi\) to the scalar sequence on loops and edges inside the absolute values on the right maps into \(\ell^1\). The functional on its image given by the left sum before absolute value is well-defined of norm at most \(C'\). By Hahn–Banach extend it to \(\ell^1\) and represent by a bounded sequence, giving the symmetric entries of \(S\). The degree bound makes \(S\) a bounded operator. Testing the identity one site at a time gives (US4). The reverse implication follows immediately by summation. No entry signs or complementary eigenvalues have been constrained. This proves necessity and \(n_*\ge\lceil\zeta\rceil\). The inequality \(n_*\ge q+1\) is C.

## 3. Replicating the signed equations at subcritical growth

Take a successful test. Reroot at any vertex with nonzero unit coordinate, which exists by Parseval, with (US1) unchanged up to constants. Suppose \(V_X(R)\le C R^n/\log^b(2+R)\) for \(R\ge1,\ b>n+1\). In particular this holds for any \(n>\rho(X)\). For \(x\in X\) put \(h(x)=1+d_X(o,x)\) and use cells of the aligned dyadic partition of \(Y=\mathbb Z^n\) of side \(2^{\lfloor\log_2 h(x)\rfloor}\). For \(o\) these are singletons. Make a graph of pairs \(z=(x,C)\) with \(C\) a cell for \(x\). Join neighboring types \(x,x'\) whenever their cells intersect.

By [PA](../dcet2/placement_anchored.md) these pairs have integer locations \(y(z)\in Y\), with bounded occupancy at each location, bounded displacement along edges, and
\[
                       |y(z)-a|_\infty\le C_1 h(x)
                         \quad\text{for all }a\in C.              \tag{US5}
\]
Indeed use the moving-center seed of [S, Section 3](../dcet2/lead_spectral.md), interpolating dyadic cell centers toward the parent over each scale of heights. Within any radius-\(R\) ball at height at least \(4R\) only comparable cells occur, nested within one common dyadic ancestor, giving \(O(V_X(R))\) pairs. At heights between \(R\) and \(2R\) only \(V_X(2R)\) types are available. Each has only boundedly many cells over any spatial \(R\)-cube under the seed by the bound \(O(h)\) on initial displacement. These facts give PA. Move the root pairs back to their own singleton locations, a bounded shift.

Take a product probability \(\mu(a)\propto \exp(-\varepsilon\|a\|_1)\) on \(Y\), with small fixed \(\varepsilon>0\). Define the isometry
\[
            (Ia)_{x,C}=\sqrt{\mu(C)}a_x,\qquad
      J'=IJ,\quad S'=P(S\otimes I_Y)P,\quad D'_p(x,C)=d_p(x).
\]
Here \(P\) projects \(\ell^2(X)\otimes L^2(Y,\mu)\) to functions constant on each indicated cell at its type. The displayed matrices use the normalized indicators as counting coordinates, so \(I\) is tensoring with the constant function. The tensor product symbol \(I_Y\) denotes the identity. Since \(D'_p IJ=I D_pJ\) and \(S'I=IS\), (US4) persists with primes. The support of \(S'\) lies on the pair graph and loops, by intersection of cells. Each row of \(J'\) still has at most \(K\) energies.

For the vector \(u'=J'1\) let
\[
             b_y^2=\sum_{z:y(z)=y}|u'_z|^2 .
\]
There are constants \(0<c_2\le C_2<\infty\) with
\[
                       c_2\mu(y)\le b_y^2\le C_2\mu(y).           \tag{US6}
\]
The root pair gives the lower bound. For the upper bound, each summand is at most
\[
           C \mu(y)(1+h)^n \exp(\varepsilon n C_1 h-2c(h-1))
\]
by (US1), (US5) and the cardinality of a cell. Take \(\varepsilon n C_1<c\) and use bounded occupancy. In particular unit masses aggregated over any bounded neighborhood of a location are comparable to the mass at that location. This bound concerns the new mass assigned to the location. Individual rows may still have zero unit component.


## 4. Creating the missing gap

Conjugate \(S',D'_p\) and rotate \(J'\) by one real orthogonal matrix within each location, sending its unit vector fragment to the vector with every component equal to \(b_y/\sqrt{m_y}\), where \(m_y\) is the local occupancy. Write the resulting isometry as \(Q\), the matrices as \(\widetilde S,\widetilde D_p\), and \(\alpha=Q1\). Each \(m_y\) is between one and a fixed constant. Thus \(\alpha_z>0\), the number of energies per row remains uniformly bounded, and by (US6) ratios of components \(\alpha_z/\alpha_{z'}\) are bounded uniformly for every fixed location displacement. Equation (US4) still holds, with \(Q,\widetilde S,\widetilde D_p\). In particular
\[
                            Q^*\widetilde D_p Q=A_p
\]
by taking the adjoint of the first equation and using injectivity of \(T\) on the second. No invariance of the range of \(Q\) under \(\widetilde D_p\) is required.

There is a symmetric positive semidefinite finite-displacement matrix \(B\) with \(B\alpha=\alpha\) and \(\|B|_{\alpha^\perp}\|<1\). On \(Y\) use the product of one-dimensional reversible nearest-neighbor motions with geometric law \(\mu\), made lazy as needed. For completeness, in one dimension write \(a=e^{-\varepsilon}\) and choose the probability \(p=1/4\) of a move toward zero from a nonzero site, \(pa\) to each child, and the remaining holding probability. For \(0<\vartheta<1\) and a function \(f\),
\[
      |f(j)-f(0)|^2
         \le (1-a^\vartheta)^{-1}
             \sum_{i=1}^j a^{-\vartheta(j-i)}|f(i)-f(i-1)|^2
                   \qquad(j>0)
\]
by weighted Cauchy–Schwarz. Summing with weights proportional to \(a^j\), and using the reflected estimate, gives the Poincaré inequality for this law. The one-dimensional motion has holding at least \(1/2\), thus nonnegative spectrum. The product has a gap by the orthogonal constant and centered splittings on the factors. By (US6), changing its stationary law to \(b_y^2\) retains a gap by multiplying all off-diagonal conductances by one fixed sufficiently small constant and filling row deficits by loops. The variance is the infimum over constants of a weighted squared norm, so comparable weights suffice. In symmetric counting coordinates this gives a matrix fixing \(b\). Lift with the isometry sending a location basis vector to its uniform normalized vector on the \(m_y\) slots. Set the action to zero off the lifted subspace. This gives \(B\).

Use the signed [local interpolation of F, Section 3](../dcet2/lead_frame.md), equivalently [DI1](../equivalence_20261227b/degree_times_interval.md), on \(\widetilde S,Q,T\). It provides symmetric finite-displacement matrices \(Z_f\) with
\[
      Z_f Q=Q f(T),\qquad
      \|Z_f\|\le C\|f\|_{C^{2M}([0,1])},
\]
for a fixed integer \(M\) depending on the uniform row support and degree bounds. These assertions require no gap or contraction on the hidden space. Indeed the signed proof uses scalar interpolation only on the row energy multipliers, all in \((0,1]\), and a fixed finite sum of products of bounded matrices and diagonal coefficients. The number of products, their degrees and the divided-difference orders are uniformly bounded. Define \(C_f=\widetilde S Z_f\widetilde S\). Then
\[
               C_f Q=Q T^2 f(T),\qquad
           C_f\widetilde D_p Q=Q T^2 f(T)A_p .                    \tag{US7}
\]
Let \(\Pi\) project onto the constant line of \(\mathcal H\). Choose a smooth \(f\) with \(T^2 f(T)=\Pi\) by isolation of 1. Put \(C_*=C_f\), so \(C_*\alpha=\alpha\). For an integer \(l\ge3\) take \(f_l(x)=\chi(x)x^{l-2}\), with \(\chi\) smooth, one on the nonconstant heat spectrum and zero near 1. Then \(T^2 f_l(T)=T^l(I-\Pi)\) and \(\|C_{f_l}\|\to0\) by the derivative bound, since the cutoff is supported strictly below 1. Fix \(l\) so that the latter norm is at most \(1/4\), and \(N\) with \(\|C_*\|^2\|B|_{\alpha^\perp}\|^N<1/4\). The symmetric matrix
\[
                         S_*= C_* B^N C_*+ C_{f_l}
\]
has finite displacement. Equation (US7) gives
\[
        S_* Q=Q T^l,\qquad S_*\widetilde D_pQ=Q T^l A_p,\qquad
                         \|S_*|_{\alpha^\perp}\|<1/2 .
\]
The identity for the first summand holds because the two right sides from its rightmost \(C_*\) already take values in \(\mathbb R\alpha\). Every absolute matrix in the signed bounds of F now acts on \(\alpha\) with a fixed pointwise upper multiple, by bounded entries, finite displacement, (US6) and bounded occupancy. A fixed dilation and separate residue slots at each location give a separated placement in the same dimension. We have proved all hypotheses of F at time \(ls\). Applying it proves sufficiency in every \(n\) obeying the stated volume bound on a successful test.

Taking the infimum gives (US3) and all endpoint claims. The work of Sections 3–4 is needed because the graph of the scalar test can have no distinguished gap, can have signed or zero unit coordinates, and can carry a hidden spectrum far outside the unit interval. The gap is imposed **after** the local equations, without a new Euclidean coordinate.

## 5. A conditional rooted endpoint test

If the unit is contained in the row span of a fixed-radius neighborhood of every vertex of a successful test, the proof of [S4](../dcet2/lead_spectral.md) gives \(\sum_j D_0(2^j)/V_X(2^j)<\infty\), up to a fixed rescaling of radii, where \(D_0\) is the dimension of actual projected products starting at the unit. For (US4), the row action follows by adjunction and the diagonal marks, with positive powers interpolating on individual rows. In applying this assertion to the model produced in Section 4 one must use its new support volumes, since the replication changes the geometry. For an original comparison unit recovery is automatic. In particular, irrespective of whether a minimizing test itself has this property, divergence of \(\sum_j 2^{-jk} D_0(2^j)\) at an integer \(k=\zeta\) forces \(n_*=k+1\).
