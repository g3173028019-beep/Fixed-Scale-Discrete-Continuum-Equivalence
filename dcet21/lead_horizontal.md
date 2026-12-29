# A horizontal rigidity theorem without any rank assumption

## 1. Statement

Use the smooth positive-gap comparison and the recovered data of [V](lead_valence.md). Write \(d=\dim M\), \(\mathcal A=\operatorname{alg}_{1,\Gamma}(F)\), where \(F\) is the tuple of centered observed eigenfunctions. Set
\[
 E_x=\operatorname{span}\{\nabla u(x):u\in\mathcal A\},\qquad
                   e=\max_{x\in M}\dim E_x .
\]
The band is nonconstant. Thus \(1\le e\le d\). Allow arbitrary spectral multiplicities, singular fibers and any variation in rank. There is no hypothesis of full reach or positivity on the reached space.

**Theorem H.** Suppose there are Parseval frames in the reached energy spaces, one frame for each energy, such that for each \(f\in\mathcal A\) multiplication by \(f\) sends each of these frame vectors to a sum of at most \(K_f\) energies uniformly. Then:

1. For every \(x\) and every \(v\in E_x\), the function \(f(\exp_x(tv))\) on the whole real line is a trigonometric sum of at most \(K_f\) real frequencies. The initial point need not be regular.
2. The algebraic independence rank \(q(F)\) of \(\mathcal A\) equals \(e\). Every tuple of \(e\) gradient-algebra functions independent somewhere gives local transverse coordinates off a null closed set. All gradient-algebra functions are Nash functions in these coordinates on small local sheets.
3. The span of the elements of \(\mathcal A\) obtainable at cost \(\le k\) has dimension \(\asymp (1+k)^e\), where the original letters have cost one, multiplication and \(\Gamma\) add the two costs, and linear combinations take the maximum. The cost of the unit is zero.

In particular all these assertions are necessary under the high-rank regimes of V. The frame hypothesis is also supplied by a uniformly bounded number of outgoing energy blocks, or their bounded-valence orthogonal refinements. The proof does not assume that the first-order part of the Laplacian descends to the transverse coordinates. Smooth manifold and operator inputs are the same as in [DR](../dcet2/duality_record.md).

## 2. Getting an arbitrary order saving

Fix \(f\), put \(K=K_f\ge1\), and set \(D_j=\operatorname{ad}_L^j M_f\). Put \(N=K+1\) and choose a positive integer \(l>d/2\). Form a power of a row-ordered determinant
\[
   P_N=\left(\sum_{\sigma\in S_{\{0,\ldots,N-1\}}}\operatorname{sgn}(\sigma)
             \prod_{i=0}^{N-1}D_{i+\sigma(i)}\right)^l .
\]
Its order is at most \(p=lN(N-1)\). For a frame vector \(w\) in energy \(\lambda\) let \(h=(1+\lambda)^{-1/2}\) and \(C_j=h^j D_j\). On this vector the matrix \((C_{i+j})_{i,j<N}\) has a common space of scalar column relations of dimension at least \(N-K\), because
\[
 C_{i+j}w=\sum_{\mu} (h(\mu-\lambda))^{i+j}\Pi_\mu(fw).
\]
Rotate columns by a real orthogonal matrix so the final \(N-K\) columns kill \(w\) entry by entry. The row-ordered determinant changes by its scalar determinant only. Indeed it is multilinear and repeated columns cancel in fixed row order, even for noncommuting entries. Rotation coefficients are bounded independently of all eigenvalues.

In each term of the rotated determinant at least \(l\) factors, one in each copy, annihilate \(w\). They yield one order saving **each**. Here is the bookkeeping in detail. A bounded linear combination of terms \(h^s Q_s\), with \(Q_s\) a differential operator of order \(\le s-b\) from a fixed finite list, has saving \(b\). It acts on \(w\) with norm at most \(C h^b\|w\|\) by elliptic regularity. Products add savings and commutators add one more, since the operators are scalar differential operators and the top symbols commute. The lists remain finite at each fixed \(N\). The coefficients of the combinations are numbers, allowed to depend on \(w\), and are held fixed in all compositions.

Take the rightmost designated annihilating factor \(A\) and the complete suffix \(B\) after it. On \(w\), \(AB\) equals \([A,B]\). This replacement gives one additional saving and leaves all designated factors to its left unchanged. If the suffix is empty the term is zero. Repeat from right to left, treating each commutator as one suffix. This proves
\[
   \|P_N w\|\le C_N (1+\lambda)^{(p-l)/2}\|w\|.
\]
Summing squares over the Parseval frames and using the ambient Weyl upper bound gives
\[
 \|P_N\mathbf1_{[0,R^2]}(L)\Pi_\mathcal H\|_{\rm HS}
                      \le C_N R^{p+d/2-l}.                    \tag{H1}
\]
The bound on the original determinant with only one extra column would lose too much on a proper subspace of small spectral density. Taking a power amplifies the order saving without enlarging the tested Hankel minor.

## 3. Testing with one wave

For real \(u\in\mathcal A\), the smooth functions \(w_R=e^{iRu}\) belong to the complexified reached space by polynomial approximation. Their norm is one. If the degree-\(p\) symbol of \(P_N\) were nonzero at \((x,du(x))\) for even one point, differentiation on a small neighborhood would give
\(\|P_N w_R\|\ge c R^p\). With the spectral projection \(Q_R\) through \(AR^2\),
\[
 \|P_N(I-Q_R)w_R\|\le
       C(AR^2)^{-1}\|(1+L)^{p/2+1}w_R\|\le C'A^{-1}R^p .
\]
Choose \(A\) large and fixed. Then (H1) bounds the remaining part by \(o(R^p)\), a contradiction. Every covector dual to \(E_x\) in the metric sense is \(du(x)\) for some such \(u\). This proves the vanishing of the principal symbol there.


## 4. Propagating the test through a singular patch

We need the same vanishing at the full geodesic orbit, not just at its initial covector. Here is a proof that does not assume a smooth global quotient. With \(\hbar=R^{-1}\), put
\[
          w_R(t)=\exp(-it\hbar L/2)e^{iRu}.
\]
It belongs to the reached space and has exactly the same spectral norms as \(w_R(0)\). The estimate of Section 3 with arbitrary fixed \(A\) gives
\[
                     \|\hbar^p P_N w_R(t)\|=o(1).
\]
Indeed the low-energy part is \(o(1)\) for each fixed \(A\), the rest has limsup at most \(C/A\), and \(A\) is free.

For a compactly supported smooth test symbol \(b\) on the cotangent bundle, the elementary oscillatory-state formula and fixed-time Egorov give
\[
  \lim_{R\to\infty}
    \langle w_R(t),\operatorname{Op}_{\hbar}(b) w_R(t)\rangle
                  =\int_M b(G^t(x,du(x)))\,d\mu(x) .             \tag{H2}
\]
Here \(G^t\) is Hamiltonian flow for \(|\xi|_g^2/2\). We use the [fixed-time calculus, equations (4.4)–(4.7)](https://www.math.u-bordeaux.fr/~pthieull/Recherche/KamFaible/Publications/Anantharaman2010_03.pdf#page=16). To see the inputs directly, conjugation by the initial phase shifts the momentum by \(du\) to leading order, by Taylor expansion in the oscillatory kernel. Equivalently integrate by stationary phase at the diagonal and \(\xi=du\). For propagation, differentiating a conjugated observable with symbol transported backwards along the smooth Hamiltonian flow cancels its order-zero term by the commutator formula. The remainder is \(O(\hbar)\) in operator norm for bounded times, since these symbols stay in a common compact phase region. Integration proves (H2).

Insert \(\hbar^p P_N\) on the right of the test operator. The norm estimate makes the matrix element vanish in the limit. Composition gives the same limit as (H2) with symbol \(b\,\sigma_p(P_N)\) in the convention \(-i\partial\mapsto\xi\), by the product rule on a compact momentum region. Take \(b\) to be the conjugate symbol times a cutoff equal to one on the propagated initial graph. Full support gives pointwise vanishing at every \(G^t(x,du(x))\). This reasoning uses a family of tests on the recovered operators at a fixed model. The microscopic spacing and the list of observations never vary.

The symbol is, up to a nonzero factor, the \(l\)-th power of the leading Hankel determinant of size \(K+1\) of the derivatives of \(f\) along the current geodesic. Hence this determinant vanishes along every complete geodesic starting in \(E_x\). The recurrence argument of [DR §3](../dcet2/duality_record.md) gives a trigonometric sum of at most \(K\) terms. For the identically zero function take the empty sum. This proves assertion 1.

## 5. The exact transverse rank

Fix a regular point \(x\) with \(\dim E_x=e\). Choose \(u_1,\ldots,u_e\) with independent gradients there. On a small coordinate patch with \(u\) as its first \(e\) coordinates, all functions of \(\mathcal A\) are independent of the remaining coordinates, by the maximal rank bound and connected local slices. In particular they are determined locally by their values on \(\exp_x(E_x)\), since \(d(u\circ\exp_x)\) restricted to \(E_x\) at zero is invertible.

Apply the phase argument of [V §3](lead_valence.md) to any \(e+1\) members of \(\mathcal A\), varying the initial velocity only in \(E_x\). The derivatives at zero are polynomials on that linear space. The joint smooth image of the whole manifold has zero \((e+1)\)-dimensional volume by Sard's theorem since the rank is at most \(e\) everywhere. Hence the map obtained by freeing the generic phases has Jacobian rank at most \(e\). For clarity, on an open velocity patch all maximal Hankel minors are nonzero, the frequencies are simple algebraic branches of the recurrence polynomial, and their amplitudes come from the Vandermonde system. An identically absent component already gives the relation. For the others, the common integer relations among frequencies hold generically by analytic continuation and Baire. Replacing their time exponentials by arbitrary points of the corresponding phase torus gives algebraic functions on a rational parametrization. Their image lies in the smooth joint image by density and compactness. The Jacobian criterion in characteristic zero gives a nonzero polynomial relation over the constants, as detailed in DR §4. The initial derivatives of the polynomial combination are polynomials of the velocity, so vanishing on an open set extends to all of \(E_x\). The relation holds for all times by analyticity of each restricted sum.

It follows that the relation holds locally on a nonempty open patch of \(M\), by the transverse coordinates just chosen. Its left side is in \(\mathcal A\) and hence a finite spectral sum by the frame hypothesis. Unique continuation, as in V §2, extends it to all of \(M\). The independent \(u_i\) give the converse. Their gradient Gram determinant is itself in \(\mathcal A\), so it is nonzero almost everywhere. This proves assertion 2.

For the cost bound choose one regular transverse patch. Its coordinates \(u_i\), transverse cometric entries \(A_{ij}=\Gamma(u_i,u_j)\), and the original letters lie in a common finite extension of \(\mathbb R(u)\) by assertion 2. Use a coefficient filtration as in V §4 in \(e\) variables. It can also be chosen with \(E_s E_t\subseteq E_{s+t+C}\) by including the multiplication table of the fixed field basis when clearing denominators. Both multiplication and the operation
\(\Gamma(f,h)=A_{ij}\partial_i f\,\partial_j h\)
therefore send \(E_s,E_t\) into \(E_{s+t+C'}\). A binary expression with \(k\) nonconstant leaves uses at most \(k-1\) such operations after removing constants by bilinearity. Hence the resulting dimension is \(O((1+k)^e)\) locally, and globally by unique continuation. The independent coordinate monomials give the matching lower bound. This proves assertion 3.
