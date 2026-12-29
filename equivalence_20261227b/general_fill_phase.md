# Full lattice occupancy and nearest moves as tests on a single phase extension

This complements [the direct changes of an existing model](general_fill.md). Here the extension can be chosen anew. We give an exact necessary-and-sufficient test at the old minimum dimension. It uses the same single unitary and the same finite palette as [the phase article](phase.tex), with added scalar conditions on the kernel of selected components.

## 1. Statement

Use the assumptions of the phase article, including an isolated simple stationary eigenvalue, the entire measured cutoff and the common identification of the retained real functions. For a target dimension \(n\ge1\) use the article's explicit injective character \(\chi:\mathbb Z^n\to\mathbb T\), where \(\mathbb T\) is the complex unit circle. For clarity it has entries
\[
       a_1=2,\quad a_j=2\prod_{l<j}(1+a_l^2),\qquad
       \chi(e_j)=\xi_j=(a_j+\mathrm i)/(a_j-\mathrm i).
\]
The positive odd norms \(1+a_j^2\) are pairwise coprime, and within a pair the numerator and denominator are coprime Gaussian integers. Hence the character is injective by unique factorization.

For \(J\ge1\) use the palette
\[
        F_{n,J}=\{\chi(v):v\in\mathbb Z^n,\ \|v\|_\infty\le J\}.
\]
In the admissible cyclic extension of [Theorem 2](phase.tex) require that the adjacent ratio law be supported there. Equivalently impose \(\prod_{\zeta\in F_{n,J}}(\alpha-\zeta I)P=0\), with \(\alpha(A)=Z^{-1}AZ\), and the joint neutral-word conditions of Theorem 3 of that article in its scalar representation. For each root use the matrix
\[
          P_\zeta=
          \left(\prod_{\eta\in F_{n,J}\setminus\{\zeta\}}
                  \frac{\alpha-\eta I}{\zeta-\eta}\right)P .
 \tag{FL1}
\]
Unused roots give the zero matrix. Require the additional tests
\[
      \ker P_\zeta=0\qquad
       \big(\zeta\in\{1,\xi_1,\xi_1^{-1},\ldots,\xi_n,\xi_n^{-1}\}\big).
 \tag{FL2}
\]

**Theorem FL.** Existence of such an extension is equivalent to realization on the **whole** lattice \(a\mathbb Z^n\), with all loops and nearest-neighbor pairs positive and the jump of each coordinate at most \(aJ\). All other agreement, mass, spectral and reversibility conditions are exactly those of the original criterion. Positivity in quadratic form is optional on both sides. The first test in (FL2) is omitted if loops are not required. One can similarly require any additional finite list of common displacements in the palette. To prescribe a common stencil, impose the kernel test for every allowed displacement and set every forbidden component equal to zero. Here the signed coordinate moves are retained. If a standalone stencil replaces them, it must be inversion symmetric and generate the entire lattice for the same connectedness conclusion.

**Proof.** The phase theorem gives actual countably many positive atoms with distinct phases, one connected support graph and an entrywise nonnegative transition matrix in the positive gauge. In these coordinates \(P_\zeta\) keeps precisely the entries from \(x\) to \(\zeta x\), with \(x\) now denoting a phase. It has at most one entry per row and at most one per column. Therefore its kernel vanishes exactly when every column has a nonzero entry. This inference needs no uniform positive lower bound. Taking \(\zeta\) and \(\zeta^{-1}\) together ensures every row also has the corresponding move, since \(P_\zeta^*=P_{\zeta^{-1}}\).

Fix a starting phase \(x_0\). By connectedness and the palette, every phase belongs to \(x_0\chi(\mathbb Z^n)\). Conversely any finite string of signed coordinate increments can be followed from \(x_0\) because each is present at every atom by (FL2). Thus the phase set is the **entire** coset. Distinct phases and character injectivity identify it bijectively with \(\mathbb Z^n\), and the corresponding probabilities have exactly the prescribed range and moves. Multiplication by \(a\) gives the required spacing. Conversely use the same character on any full-lattice realization to construct the admissible extension. The specified positive moves have no missing columns, giving (FL2). This proves FL. \(\square\)

Requiring the ratios merely to occur somewhere, or to generate a subgroup of free abelian rank \(n\), is insufficient for the coset argument. Both orientations of a one-sided shift can matter. The end of a half-line explains why the test of just one direction cannot replace both.

## 2. Scalar polynomial form

In the scalar word formulation of the phase article use the positive state functional \(\varphi\) and put
\[
                         D_\zeta=I-P_\zeta^*P_\zeta.
\]
Every \(P_\zeta\) has norm at most one. Indeed it is the norm limit on the finite conjugation span of the Cesàro averages of \(\zeta^{-j}\alpha^j(P)\), each of norm at most one. Thus \(0\le D_\zeta\le I\). For every word \(W\), impose
\[
                  \inf_{k\ge1}
                  \varphi\big(W^*D_\zeta^{\,k}W\big)=0 .
 \tag{FL3}
\]
The powers converge strongly to the projection onto \(\ker P_\zeta\) by spectral calculus. Totality of the word vectors proves equivalence with (FL2). For every selected \(\zeta,W\) and positive integer \(l\) choose a common integer \(k(\zeta,W,l)\) making the scalar at most \(1/l\). With these choices, the old cutoff schedule and the integer norm bounds fixed, the additional constraints are closed polynomial conditions on finitely many word moments apiece. The finite-intersection argument in [Corollary 4](phase.tex) applies unchanged. One may add the redundant contraction inequality for each \(P_\zeta\) at finite prefixes.

The variant with a common positive floor on the selected transitions can instead use a single integer \(M\) and the inequalities
\[
                 P_\zeta^*P_\zeta\ge M^{-1} I
\]
on all the required components. In the stationary counting basis a nonzero squared modulus is \(P_{xy}^{\rm prob}P_{yx}^{\rm prob}\). A common probability floor implies this lower bound for a sufficiently large \(M\). Conversely each probability is at most one, so a positive product lower bound gives such a bound on both probabilities. This is an equivalence for existence of some positive floor.

For several steps use one character and the joint palette and neutral products of the phase theorem. For a nearest move required in every step impose (FL2) separately at each step. For a nearest move required only in the union, replace \(P_\zeta\) in the kernel test by the corresponding component of a convex average in which every step has positive weight. For a finite list the average has precisely the support of the union. For countably many steps one may use the norm-convergent positive convex series, imposing the resulting scalar equalities by bounds on the tails. This is a statement about a common bounded jump radius. It does not assume a semigroup on hidden channels.

## 3. What the comparison of minima proves

Let \(n_*\) be the least positive separated dimension, allowing any finite jump bound. Let \(n_{\rm full}\) add the full-lattice and nearest-neighbor requirements. For finite \(n_*\), equality of the two minima holds exactly when the phase tests above succeed at \(n=n_*\) for some \(J\). In that case the extension found by these tests may have different masses, different values of the probes, and different transitions from any particular separated model. The direct sufficient criteria [GF and GFM](general_fill.md) instead keep the original measured isometry up to duplication. Both prove equality in the four-torus example of that note.

The additional injectivity tests are genuine restrictions on an individual extension. For instance take a reversible lazy geometric walk \(H\) on \(\mathbb N_0\) with inward probability \(p=1/4\) off zero, outward probability \(p/4\) everywhere, and remaining probability on holding. The stationary law is proportional to \(4^{-j}\). Its spectrum off constants lies in \([0,15/16]\): holding of at least \(1/2\) gives positivity, and on functions zero at the root the parent pullback has norm \(1/2\), so the Dirichlet form is at least \(p(1-1/2)^2\|f\|^2\). Subtract the root value from an arbitrary mean-zero \(f\) to get the same lower bound, since the energy is unchanged and the norm does not decrease.

Tensor it with the uniform two-sign walk having sign multiplier \(b=31/32\). This gives a complete cutoff \([b,1]\) consisting of the unit and sign. Place the sign pair at level \(j\) at the integers \(2j,2j+1\), with the character \(\chi\) at these coordinates. Its ratios generate rank one and include both signed unit increments, but the missing predecessor of zero violates (FL2). Nevertheless the data themselves admit a full-lattice model at the same \(n=1\). Use the two-sided line walk with the same inward probability and outward probability \(p/4\) per child, geometric masses proportional to \(4^{-|j|}\), and the same sign transition. The same energy argument works since the function subtracted at zero vanishes there. Every neighboring pair of the interleaved integer lattice communicates, and the sign words agree because only the sign process enters them. This elementary example is an abstract comparison. It separates the failure of one extension from the failure of all extensions.

The general implication \(n_*<\infty\Rightarrow n_{\rm full}=n_*\) for all smooth records has not been proved here. Neither a changed support of a single model nor the additional scalar conditions alone establish a strict inequality of the two data-level minima.
