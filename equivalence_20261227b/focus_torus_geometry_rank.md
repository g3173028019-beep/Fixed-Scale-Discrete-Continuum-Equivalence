# Separation rank between heat time and the transverse algebra

At the critical dimension the [matrix current bound](focus_torus_geometry.md) forces mixing of time and transverse coefficients **inside a single row**, even for rational module coordinates. There is no restriction on how many central variables occur in a transverse coefficient. The estimate uses the \(d\) different phase letters and a finite projection inequality.

## 1. Fraction coordinates

Use the pointed enlargement over \(\mathbb F\) in [KF Section 7](../dimensions_20261227/kernel_freedom.md) at roots with increasing monomial independence. All balls of fixed integer radius have a common finite size bound by packing. Work at bounded graph distances in this enlargement, with the bound allowed to depend on the vertex. The ordered real subfield of the complex ultrapower \(\mathbb F\) supplies the usual positive squared moduli, and every stationary mass is strictly positive there. We use only finite sums and linear algebra over this field.

Let \(\mathcal D\) be the fraction division ring of the full twisted Laurent algebra of KF, \(\mathcal D_0\) the fraction division ring of its subalgebra with generators \(X_i^{\pm1},T_{e_i}^{\pm1}\). Choose **any** left \(\mathcal D\)-linear functional on the localized span taking the root to 1. Such a functional exists since the root has no nonzero annihilator. Denote its values by \(a_y\). Then
\[
          U a_y=\sum_z P(y,z)a_z,\qquad
          T_\nu U a_y=\sum_z P(y,z)D_\nu(z)a_z,
                     \qquad a_x=1 .                           \tag{R1}
\]
The actual \(D_\nu\) are the phase labels in the row identities. Finite linear combinations and all the scalar coefficients in these identities pass to the localization.

Conjugation by \(U\) preserves \(\mathcal D_0\). Indeed \(U\) commutes with \(X\), and \(T_\nu U=e^{-Q(\nu)}X^\nu U T_\nu\). Thus \(\mathcal D\) embeds in either skew Laurent series division ring in \(U\) over \(\mathcal D_0\), at zero or at infinity. For completeness, take series bounded below in time for zero and bounded above for infinity. With coefficients written on the right, multiplication of terms is
\[
 (U^b C)(U^j D)=U^{b+j}(U^{-j} C U^j)D .
\]
Every coefficient of a product is a finite sum. Factoring the extreme monomial of a nonzero series leaves a constant 1 plus strictly higher terms at zero or strictly lower terms at infinity, invertible by the geometric series. The original Laurent algebra embeds by the monomial basis. Its fractions therefore embed as well, since all nonzero denominators become invertible.

In either expansion write
\[
     a_y=\sum_{b\in\mathbb Z}U^b C_{y,b},\qquad
                   C_{y,b}\in\mathcal D_0 .
\]
For the rectangular family of [TG Section 3](focus_torus_geometry.md), let \(L=(2d+6)R+1\), \(I=[L-R,L]\cap\mathbb Z\), \(J=I+[-R,R]_{\mathbb Z}\), and \(J^+=J\cup(J+1)\). Put
\[
  r_y=\dim_{\mathbb F}\operatorname{span}
                   \{C_{y,b}:b\in J^+\}.
\]
This is the minimum number of separated terms needed to write this truncation as \(\sum_{i=1}^{r_y} f_i(U)B_i\) with scalar Laurent polynomials \(f_i\) and arbitrary transverse fractions \(B_i\). The order of the factors is part of this definition.

**Theorem TGR.** With \(m=3d+1\), the same rooted family satisfies
\[
       \sum_{y\in B_{L+R+1}(x)} r_y^{\,2+2/d}\ge c R^{m+1}.     \tag{R2}
\]
In particular if the placement dimension equals \(m\), some site there satisfies
\[
                        r_y\ge c'R^{d/(2d+2)}.                  \tag{R3}
\]
For the square four-torus the exponent in (R3) is \(2/5\). The conclusion holds for each choice of the functional and for either expansion. The constants are independent of all scalar coefficient sizes. The statement is about every pointed critical comparison obtained as above, without a hypothesis on the supports of its formal coefficients.

## 2. Proof

Write \(M_y=\#\{b\in J:C_{y,b}\ne0\}\). The matrix current gives
\[
                \sum_{y\in B_{L+R}(x)} M_y^2\ge c R^{m+1}.
                                                               \tag{R4}
\]
Indeed (R1) identifies the coefficient at \(b\) of the left heat action with \(C_{y,b-1}=\sum_z P(y,z) C_{z,b}\). For each \(b\in I\), all the monomials \(U^bX^wT_v\) in the common transverse list of TG belong to the span of \(a_y\) on \(B_L(x)\) by the forward word calculation and \(a_x=1\). At time \(b\) this gives \(q\ge cR^{3d}\) independent elements \(X^w T_v\) in the coefficient span on the ball. Project \(\mathcal D_0\) linearly onto \(\mathbb F^q\), taking these elements to its coordinate basis. Use the resulting projected \(C_{y,b+k}\) as the rows \(F_{b,k}(y)\) in TG Section 2. The initial Gram matrix has full rank \(q\) at every \(b\in I\). The \(R\) disjoint cuts, the determination of \(b,k\) by the two edge times and the degree bound prove (R4). The positive definite Gram argument uses only that a finite sum of nonnegative squared moduli is positive if at least one is nonzero.

For \(\mathcal D_0\) order the monomials by the lexicographic order of \((v,w)\in\mathbb Z^{2d}\) and let \(\eta\) denote greatest exponent. This is additive on multiplication, since the transverse algebra is twisted by nonzero scalars and the transverse label group is abelian. Extend \(\eta\) to nonzero fractions by subtracting denominator values, as in [PV](focus_pivots.md). For any finite-dimensional subspace \(V\) of \(\mathcal D_0\) the number of distinct values of its nonzero elements is at most \(\dim_{\mathbb F}V\). In fact, multiplying by a common right denominator makes a finite basis polynomial, and elements with distinct largest exponents are independent. No term count of those polynomials is needed.

Fix \(y\) and \(b\in J\) with \(C_{y,b}\ne0\), and write \(\eta(C_{y,b})=(v_b,w_b)\). Comparing coefficients at \(b+1\) in the phase equations gives
\[
   e^{-(b+1)Q(\nu)} X^{(b+1)\nu}T_\nu C_{y,b}
                  =\sum_z P(y,z)D_\nu(z) C_{z,b+1}.            \tag{R5}
\]
In particular all left-hand sides, including the idle letter, belong to the span of coefficients of neighboring vertices at times in \(J+1\). Its dimension is at most \(D_y=\sum_{z:P(y,z)>0}r_z\). Hence the union of their leading exponent sets has at most \(D_y\) elements, also accounting for cancellations on the right.

For \(\nu=0,e_1,\ldots,e_d\) these exponents are
\[
                (v_b+\nu,\ w_b+(b+1)\nu).
\]
Translate each list by \((-\nu,-\nu)\). Each of the following \(d+1\) projections of the finite set
\[
                  E=\{(v_b,w_b,b):b\in J,\ C_{y,b}\ne0\}
\]
has size at most \(D_y\),
\[
           (v,w,b)\longmapsto(v,w),\qquad
           (v,w,b)\longmapsto(v,w+b e_i),\quad 1\le i\le d .
\]
For fixed \(v\), the \(d+1\) kernels in the \((w,b)\) space are the independent lines spanned by \((0,1)\) and \((-e_i,1)\). After a linear change of coordinates these are the ordinary projections forgetting one coordinate, up to isomorphism of each target.

For clarity, if a finite set \(E_v\) has projection sizes \(p_{v,i}\) in these coordinates, then
\[
            |E_v|\le\prod_{i=0}^d p_{v,i}^{1/d}.
\]
This follows by taking a uniform random point on \(E_v\). Expand the entropy of every projection by the chain rule in the same coordinate order. Each coordinate occurs \(d\) times with at most the full set of previous variables conditioned on, so the sum of the projected entropies is at least \(d\log |E_v|\). Each is at most the logarithm of its support size. Empty fibers need no estimate. Summing the resulting bound over \(v\) and using Hölder with \(d+1\) equal exponents gives
\[
 M_y=|E|\le
    \prod_{i=0}^d\left(\sum_v p_{v,i}^{(d+1)/d}\right)^{1/(d+1)}
       \le \prod_{i=0}^d\left(\sum_v p_{v,i}\right)^{1/d}
       \le D_y^{1+1/d}.                                       \tag{R6}
\]
Now square (R6), sum, and use the fixed degree bound on both ends of the edges. Equation (R4) proves (R2). Packing proves (R3). \(\square\)

## 3. Scope

The same proof works for any commuting scalar factors in the phase equations that multiply the left sides of (R5) by nonzero constants depending on \(b,\nu\). It does require the transverse shear \(w\mapsto w+(b+1)\nu\). A pure time recurrence alone gives (R4), with no separation-rank implication. In particular arbitrarily long or rational series of heat times with a bounded number of **right** transverse factors are insufficient at dimension 13, even if every such factor has unrestricted central support. The argument uses no Euclidean obstruction to an embedding of the coefficient graph.

At dimension \(m+1\), the right side of (R2) has the same exponent as the available spatial volume. The estimate then does not force large separation rank. At dimension \(m\), arbitrary skew fractions can have linearly growing separation rank. For instance \((1-U X_1)^{-1}\) has the coefficients \(X_1^b\) at \(b\ge0\) in its zero expansion. Thus neither the algebra of fractions alone nor the preceding bound excludes every critical placement.

## 4. Removing a common transverse factor separately at every time

The rank increase cannot be attributed solely to a common moving right factor of the neighboring rows. At each center \(y\) allow arbitrary nonzero \(B_{y,b}\in\mathcal D_0\), separately for every \(b\in J\) with \(C_{y,b}\ne0\). Define the local minimum
\[
 \widehat r_y=\min_{(B_{y,b})}
     \dim_{\mathbb F}\operatorname{span}\{
          C_{z,b+1}B_{y,b}: P(y,z)>0,\ b\in J,\ C_{y,b}\ne0\}.
\]
The choices at different centers need not agree, even on overlapping neighborhoods. Then
\[
                 M_y^{d/(d+1)}\le\widehat r_y\le D_y .
\]
The upper bound uses the identity factors. For the lower bound multiply (R5) on the right by \(B_{y,b}\) before taking leading exponents. In the proof of (R6) replace \((v_b,w_b)\) by \(\eta(C_{y,b}B_{y,b})\). All \(d+1\) projections still occur because the same right factor has been used for every phase at that time. Thus (R2) and (R3) also hold with \(\widehat r_y\) on the smaller ball \(B_{L+R}(x)\).

For one particular normalization one gets a larger lower bound. Set \(B_{y,b}=C_{y,b}^{-1}\) on the occupied times. The local span now contains the \(2dM_y\) independent monomials
\[
           X^{(b+1)\nu}T_\nu,\qquad
        C_{y,b}\ne0,\quad b\in J,\quad \nu\in\{\pm e_i:1\le i\le d\},
\]
by (R5). If \(M_y>0\) it also contains 1. In dimension \(m\) some adjacent pair \(y,z\) therefore has
\[
   \dim_{\mathbb F}\operatorname{span}
      \{ C_{z,b+1} C_{y,b}^{-1}:b\in J,\ C_{y,b}\ne0\}
                                  \ge c\sqrt R .
\]
This follows by first using (R4) to choose \(y\), then splitting its neighbor span over at most \(\Delta\) sites. The rank bound is unchanged by multiplying all the \(a_y\) on the right by a single nonzero element of \(\mathcal D_0\), since this cancels in the displayed ratios.
