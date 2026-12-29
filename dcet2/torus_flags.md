# Orthogonal flag vectors in a critical torus placement

This note isolates the spatial vectors picked out by an ordered Laurent presentation. They can be nonlocal even if the original rows are spatially indexed. There are two conclusions.

* On a positive fraction of labels, every dual triangular basis has large **rank** in each of any prescribed number of mutually separated regions. For a whole basis, even a low-rank correction to boundedly many moving packets per column cannot account for the effect.
* For a single packet the result is stronger. **No** positive fraction of the orthogonal flag directions can be localized exactly, even after a correction of vanishing relative rank. For exponentially small tails there is a quantitative criterion on the \(R^3\) logarithmic scale, the same power appearing in [NC](../equivalence_20261227b/next_currents.md).

The statements apply at the possible critical dimension \(m=3d+1\). For \(d=4\), replacing a formal state basis by an orthogonal recurrence with one localized direction per leading label cannot give a placement in 13 coordinates. The results impose no unconditional new integer lower bound.

## 1. Triangular families

Use the notation, physical cube, order and propagation assumptions of [TC](torus.md). In counting coordinates write the row matrix as a map
\[
                  H:\mathbb C^S\longrightarrow \mathbb C[\Gamma],
                  \qquad H e_y=a_y,
\]
where \(S\) is the set of physical sites in the cube of radius \(R\). Finite-dimensional calculations work also in the complex ultrapower field. For a subset \(A\) let \(H_A\) be the restriction to physical columns in \(A\). For a pivot \(g\in L(A)\), take the unit vector \(u_g^A\) in the orthogonal difference
\[
 \{u:\operatorname{supp} H_Au\subset(-\infty,g]\}
        \ominus \{u:\operatorname{supp} H_Au\subset(-\infty,g)\}.
\]
These sets are linear subspaces, the second including the kernel. Their dimensions differ by one. Choose the phase so that \(\alpha_g^A=[g]H_Au_g^A>0\). Extend physical vectors by zero. For \(A=S\) omit the superscript. The vectors are orthonormal as \(g\) ranges over the respective pivots.

A dual triangular family on \(S\) consists of vectors \(v_h\in\mathbb C^S\) such that \(\langle v_h,z\rangle=0\) whenever \(Hz\) is zero or has greatest label less than \(h\), and
\[
                   \langle v_h,z\rangle=d_h [h]Hz
               \quad\text{if }\operatorname{lead}(Hz)=h
\]
with \(d_h\ne0\). Use inner products linear in the second argument. Both \(H^*e_h\) and \(u_h\) are examples, with \(d_h=1\) and \(1/\alpha_h\) respectively. Equivalently one may take \(v_h=H^*\ell_h\) for a functional represented by \(\ell_h\) annihilating all lower labels and not annihilating \(h\). This follows by factoring the functional through the quotient by the lower subspace and extending it on the finite union of supports.

For every \(A\subset S\) and any subset \(D\subset L(A)\), the pairing matrix between the \(v_h\) and the \(u_g^A\) with \(h,g\in D\) is triangular in increasing order with diagonal \(d_g\alpha_g^A\). In particular
\[
 \operatorname{rank}\big(\mathbf1_A[v_g]_{g\in D}\big)=|D|,\qquad
              \|\mathbf1_A u_g\|\ \ge\ \alpha_g^A/\alpha_g.        \tag{TF1}
\]
These are exact statements, without a lower bound on any pivot amplitude.

## 2. A high-rank test against an arbitrary number of packets

**Theorem TF1.** For every fixed \(k\ge2\), on a sufficiently large cube centered at a nonzero row there are \(k\) balls \(B_j\) separated by \(c_k R\) and a list \(D\) of at least \(c_k R^m\) labels such that every dual triangular matrix \(V=[v_g]\) satisfies
\[
                     \operatorname{rank}\mathbf1_{B_j}V_D=|D|
                          \qquad(1\le j\le k).                     \tag{TF2}
\]
If the columns of a matrix \(W\) in these same positions are each supported in at most \(k-1\) sets of diameter less than \(c_kR\) apiece, then
\[
                    \operatorname{rank}(V_D-W_D)\ge |D|/k.        \tag{TF3}
\]
The sets can depend on the column. In particular this tests the actual monomial coefficient functionals \(H^*e_g\) and also the orthogonal flag basis \(u_g\).

Use [TC](torus.md) and (TF1). For each column choose a ball it misses. One common missed ball \(B_j\) works on a subset \(D'\subset D\) with \(|D'|\ge |D|/k\). Restriction to that ball and these columns gives (TF3).

There is a quantitative version when \(V=[u_g]\). Suppose
\[
                          V_D=W_D+Z_D+E_D,\qquad r=\operatorname{rank}Z_D
\]
and \(W\) has the stated supports. For the above \(j,D'\), put \(q=|D'|\). The transfer
\[
                   T=[u_g^{B_j}]_{D'}^*[u_g]_{D'}
\]
has rank \(q\), norm at most one and, when \(r<q\), satisfies
\[
 \begin{split}
       s_{r+1}(T)&\le \|E_{D'}\|,\\
       \sum_{g\in D'}\log(\alpha_g/\alpha_g^{B_j})
                 &\ge(q-r)\log(1/\|E_{D'}\|).                    \tag{TF4}
 \end{split}
\]
Indeed the \(W\) term in this pairing vanishes. The first estimate is the rank approximation bound for singular values. The product of the singular values equals the modulus of the triangular determinant, proving the second inequality. If the individual residual column norms are at most \(\eta\), then \(\|E_{D'}\|\le\sqrt q\,\eta\). Each difference of logarithms is nonnegative by (TF1). With zero residual rank the individual ratios \(\alpha_g^{B_j}/\alpha_g\) for \(g\in D'\) are at most \(\eta\).

This gives a local conditioning consequence in every chosen finite coefficient norm with orthonormal monomials. Put \(B=B_j\), \(p=|L(B)|\) and \(\widehat H_B=\mathbf1_{L(B)}H_B\). Its positive singular values \(s_1,\ldots,s_p\) satisfy
\[
                 \sum_{a=1}^p\log(\|H\|/s_a)
                         \ge(q-r)\log(1/\|E_{D'}\|).             \tag{TF5}
\]
The map into the pivot coordinates is injective on the original image, by the definition of a pivot. In the orthonormal flag basis its square nonsingular part is triangular with diagonal \(\alpha_g^B\). Use the determinant and \(\alpha_g\le\|H\|\) to obtain (TF5). Thus supercubic logarithmic accuracy of a packet decomposition with \(r=o(R^m)\) forces supercubic mean logarithmic loss relative to the outer chart on one of these local pivot matrices. The inequality concerns a specified spatial restriction and a specified projection of the coefficient map. The singular values of the unrestricted reached isometry do not have this interpretation.

## 3. Transport of primal and dual columns

Assume now that the local letter equations are written
\[
                       H B_\nu e_y=L_\nu H e_y                    \tag{TF6}
\]
on every column far enough from the boundary for the one-step equation, with \(B_\nu\) of physical propagation at most \(J\) and \(L_\nu\) the nonzero weighted left letter shift. For any word \(w\) of length \(N\) and group product \(s\),
\[
          H B_w z=L_w H z
\]
whenever the \(JN\)-neighborhood of the physical support of \(z\) stays inside the cube. This follows by repeated use of (TF6), independently of the coefficient magnitudes.

If \(p_g\) is a physical vector with \(\operatorname{lead}(Hp_g)=g\), then for any sublist \(D\) for which this propagation is available, the matrix
\[
                   [v_{sg}]_{g\in D}^* B_w[p_g]_{g\in D}          \tag{TF7}
\]
is triangular of full rank. Left translation preserves the order and each diagonal factor is nonzero. The same rank conclusion, with a loss of at most \(r\), holds if \([p_g]=P_0+Z\) with \(\operatorname{rank} Z\le r\) and propagation available on \(P_0\) alone. To see this, use \(v_{sg}=H^*\ell_{sg}\). The difference between the matrix in (TF7) and the exactly triangular matrix \([\ell_{sg}]^*L_w H[p_g]\) has rank at most \(r\) since it factors through \(Z\). The zero word needs no interior condition.

**Theorem TF2.** In critical geometry, suppose \(D_R\) are subsets of the global pivot lists. Use any primal and dual families \(P=[p_g]\), \(V=[v_g]\) for these labels as above. Suppose
\[
                    P=P_0+Z_P,\qquad V=V_0+Z_V,\qquad
                \operatorname{rank}Z_P+\operatorname{rank}Z_V=o(R^m).
\]
The columns of \(P_0\) and \(V_0\) are each supported in physical sets of diameter \(o(R)\), uniformly over the list. They can use unrelated centers. Then
\[
                                 |D_R|=o(R^m).                   \tag{TF8}
\]
In particular, for \(P=V=[u_g]\) no fixed positive fraction of the orthogonal flag basis admits a spatially local description even modulo a correction of rank \(o(R^m)\). The theorem requires no spectral lower bound and no condition number control.

**Proof.** Suppose a fixed positive normalized fraction remains. Both primal and dual columns are independent, by triangularity. Thus all but \(o(R^m)\) of each list have nonzero approximating columns. Choose a physical support center for each, denoted \(x_g,y_g\), respectively, in units of \(R\). Each fixed ball of radius \(r>0\) in scaled coordinates contains centers of at most
\[
                          C(r+o(1))^m R^m+o(R^m)                  \tag{TF9}
\]
columns, by independence, packing of the sites in its small enlargement, and the rank hypothesis. The same argument using boundary strips lets us assume both center lists are in a fixed strictly interior cube, retaining a positive normalized fraction.

For every fixed \(\eta>0\), at most \(o(R^m)\) of these indices have \(|x_g-y_g|>\eta\). Partition each center space into finitely many cells of diameter \(<\eta/5\). For an offending pair of cells, restricting to its indices gives zero pairing between \(P_0,V_0\) for large \(R\), while \(V^*P\) on the same indices is triangular of full rank. Its rank is therefore at most the sum of the two error ranks. Sum over the fixed cell pairs. We may pass to a subsequence and discard \(o(R^m)\) indices so that the two centers differ uniformly by \(o(1)\).

For a forward word of length \(N\le\delta R\), with \(\delta>0\) small compared to the retained boundary margin, the same argument gives
\[
 \#\{g:g,sg\in D_R,\ |x_g-x_{sg}|>JN/R+\eta\}=o(R^m)              \tag{TF10}
\]
uniformly over such words. Indeed on each offending pair of physical cells the pairing of the two local approximants across \(B_w\) vanishes by propagation. The true physical matrix then has rank at most the sum of the two error ranks. By (TF7) that rank is at least the number of tested indices minus \(\operatorname{rank}Z_P\), since propagation is available on \(P_0\).

For tightness of the labels, discard also indices outside the pivots of a slightly smaller physical cube. By (TC1) deleting a thin strip costs at most its site count in pivot labels. Use the covering in [TC, Section 2](torus.md) to retain a positive fraction within one group ball of radius \(O(R)\) and recenter by a common lattice right translation. The order comparisons were made before this relabeling. Give the pairs of rescaled labels and physical centers mass \(R^{-m}\) each. A subsequence converges weakly to a nonzero compactly supported measure \(\mu\) on \(G\times\mathbb R^m\). The label marginal is bounded by Haar measure by distinctness and lattice Riemann sums. The physical marginal is bounded by a constant times Lebesgue measure by (TF9).

For every pair \((g,x),(h,y)\) in \(\operatorname{supp}\mu\) with \(g\prec h\) and \(b(hg^{-1})<\delta\),
\[
                                 |y-x|\le J b(hg^{-1}).           \tag{TF11}
\]
If a pair violates this, there are open neighborhoods of positive measure where the failure has a fixed margin and the cone and time inequalities remain strict. For large \(R\) these produce \(\gtrsim R^{2m}\) ordered pairs of lattice points. Group them by their relative integer displacement \(s\), unchanged by the right recentering. There are \(O(R^m)\) possibilities by the bounded scaled region. Take one forward word of the prescribed time for each displacement, available by (CE5) after shrinking the neighborhoods to keep the scaled times bounded away from zero. Formula (TF10) gives \(o(R^{2m})\) offending pairs, a contradiction.

For completeness, project the compact support to \(G\). It has positive Haar measure. Take a compact subset of positive marginal mass where this projection has uniform high density at all sufficiently small radii, possible by differentiation and absolute continuity. Any two close labels there have a common nearby future in the projection. Applying (TF11) through that future bounds the distance between **any** two physical lifts by a constant times their label distance. For two lifts of the same label, use future points at arbitrarily small scales to get equality of the lifts. Thus on this subset the lift is a Lipschitz function. Its image has zero Euclidean volume by [TC, Section 3](torus.md), contradicting the physical marginal bound. This proves TF2. \(\square\)

## 4. Exponentially small tails and the cubic scale

Use the actual torus twist
\[
 A_g=U^b X^w T_v,\quad U(p)=e^{-Q(p)},\quad X^w(p)=e^{2D_Q(p,w)},
 \quad (T_v f)(p)=f(p-v).
\]
Take \(L_\nu=T_\nu U\) in (TF6), absorbing any fixed nonzero letter scalars in \(B_\nu\). Assume \(\|B_\nu\|\le G_0\) uniformly. In counting coordinates this holds for the actual torus with a bounded phase alphabet and a reversible stochastic step, since the step is a contraction. For labels with
\[
                         |b|+|v|\le C R,\qquad |w|\le C R^2
\]
the multiplier in \(L_\nu A_g\) is
\[
                \exp\big(-(b+1)Q(\nu)-2D_Q(\nu,w)\big).
\]
For a word \(w_0\) of length \(N\le R\) the successive labels stay in a possibly larger fixed box of the same form by the group law. Consequently the scalar \(\lambda_{w_0}(g)\) of the full shift satisfies
\[
                     e^{-C_1 NR^2}\le|\lambda_{w_0}(g)|
                                       \le e^{C_1 NR^2}.          \tag{TF12}
\]
The chart is measured after centering its monomial box, if necessary by a common right monomial multiplication before forming the flags. The linear-radius charts in [FD](../equivalence_20261227b/focus_torus_algebra_denominator.md) have this box size in critical geometry.

**Theorem TF3.** Take a fixed strictly interior cube of a fixed positive relative side and let \(A\) denote its sites. On any growing family of lists \(D_R\subset L(A)\) in the displayed label box, suppose that for constants \(a>b\ge0\) and numbers \(t_R>0\),
\[
       \alpha_g^A\ge t_R,\qquad \alpha_g\le e^{bR^3}t_R
                                     \quad(g\in D_R).            \tag{TF13}
\]
Suppose also that each of \(u_g^A,u_g\) has norm at most \(e^{-a R^3}\) outside one set of diameter \(o(R)\), allowed to differ for every vector. Then \(|D_R|=o(R^m)\). A bounded number of windows (TF13) with different \(t_R\) is allowed by taking a finite union.

**Proof.** For \(g,h=sg\) in the list, \(s\) realized by any word \(w_0\) of length \(N\le\delta R\) with \(\delta\) small relative to the margin of \(A\), one has
\[
        |\langle u_h,B_{w_0}u_g^A\rangle|
             =|\lambda_{w_0}(g)|\,\alpha_g^A/\alpha_h
             \ \ge\ \exp[-(b+C_1\delta)R^3].
\]
Propagation here holds exactly on the entire interior input vector since it is supported in \(A\). If the two centers are farther apart than \(JN+o(R)\) in unscaled coordinates, the localized parts have zero pairing and the absolute value is at most \(2\max(1,G_0)^N e^{-aR^3}\). Choose \(\delta>0\) with \(b+C_1\delta<a\). The two estimates are incompatible for large \(R\), including for the zero word. Thus the two centers at a common label agree to \(o(R)\), and (TF10) holds without discarded pairs. Physical packing of the centers follows from orthonormality of each list, since a spatial neighborhood of the corresponding sites captures at least \(1-e^{-2aR^3}\) of each squared norm. The measure argument of TF2 now proves TF3. \(\square\)

In particular suppose the two vectors have the specified tails on a positive fraction of labels, and the log amplitudes \(\log\alpha_g^A\) lie in a common interval of width \(O(R^3)\). For every fixed \(0<\epsilon<a\), all but \(o(R^m)\) of those labels must satisfy
\[
                         \log(\alpha_g/\alpha_g^A)
                                            >(a-\epsilon)R^3 .
\]
Otherwise split the interior interval into boundedly many intervals of width at most \(\epsilon R^3/2\) and use TF3 with \(b=a-\epsilon/2\). The interval may move with \(R\). Thus an orthogonal basis can have this type of localization only at substantial loss when passing from the smaller to the larger physical chart, or with a still broader spread of the interior amplitudes. The use of the actual signed letter scalars and of two nested flags is important at nonzero tail size.

These results distinguish the scale of [NC](../equivalence_20261227b/next_currents.md) from a lower bound on individual spatial tails. A bound on the singular spectrum of a chart does not by itself control the ratios of nested triangular amplitudes in (TF13). None of the arguments identifies sites with continuum points or imposes a second observation time.
