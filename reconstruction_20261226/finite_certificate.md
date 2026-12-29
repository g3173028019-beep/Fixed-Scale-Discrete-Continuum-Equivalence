# A finite comparison with an arbitrary reversible competitor

## 1. A theorem for two independently given structures

Fix a unital real finite-dimensional observation space \(V\) on a probability space, and a self-adjoint Markov transition \(K\) preserving \(V\). Bounded observations suffice. The two intended inputs are a given finite reversible chain \(P\) and a given closed-manifold heat step \(K=e^{-\tau\Delta}\) at the same specified time unit. We also allow other reversible probability models. No spectral discreteness of the second input is needed for the theorem. If a complete band is required, independently select the entire spectral space in a stated interval on each side, including its multiplicities. The result assumes this selection has been made. It does not infer a gap in an unobserved orthogonal complement.

Preserve the constant, \(L^2\) inner product and exact transition action on the retained band. In addition, compare the stationary tensors
\[
    C_j(f_1,\ldots,f_j;n_1,\ldots,n_{j-1})
     =\langle f_1,K^{n_1}M_{f_2}K^{n_2}\cdots M_{f_{j-1}}K^{n_{j-1}} f_j\rangle
\]
for every \(2\le j\le m\) and all \(n_i\ge0\). An equivalence uses one common orthogonal identification of the real observation spaces, fixing 1. A priori it is unknown. A single transformation must work on every argument and in every tensor. The cases \(m=4,5\) will have especially small certificates.

On the finite side calculate \(R_0=\mathbb R1\), \(R_1=V\) and for \(j\ge2\)
\[
 F_j=\operatorname{span}\{fu:f\in V,\ u\in R_{j-1}\},\qquad
 R_j=\operatorname{span}_{n\ge0}P^n F_j,\qquad
 E_j=R_j\ominus R_{j-1}.
\]
These spaces are nested, and each \(R_j,E_j\) reduces \(P\). Indeed \(1\in V\), and the operator is self-adjoint. Write \(s_j\) for the number of distinct eigenvalues of \(P|_{E_j}\), setting \(s_j=0\) for a zero space. A finite chain computes them by successive span and rank operations, without reference to the other model. The value zero as an eigenvalue counts when present.

**Theorem D1.** For \(m=2r\) or \(2r+1\), \(r\ge1\), put \(s=\max_{2\le j\le r}s_j\), with empty maximum zero. After checking the band data, the infinite equivalence above holds if and only if it holds for the finite tensor list
\[
  j\le m,\qquad 0\le n_i\le 2s .
\]
This is a one-sided stopping rule. A large or infinite competing state space does not increase the waiting horizon. In particular \(s\le N-\dim V\) on an \(N\)-site chain. The finite list uses all arguments only in the sense of multilinear tensors, so a finite basis suffices. The choice \(m=4\) covers delayed pair products as well as the two static moments. Order five additionally fixes multiplication compressed to the second reached subspace.

**Proof.** On a general space take closures in these definitions. The matching identifies \(R_1\) and its actual transition. We inductively match \(R_j\), its transition and all the maps \(u\mapsto fu\) from the preceding stage. Use a spanning family of half words for \(R_{j-1}\) with every gap, including the final propagating power, at most \(s\). At level 1 the family consists of the probes with no propagation, which is sufficient by invariance.

Multiply each half word by another probe to obtain unpropagated vectors \(a,b\) for \(F_j\). The entries \(\langle a,P^n b\rangle\) for \(0\le n\le2s\) are correlations of total length at most \(2j\), reversing one half and using \(n\) as the central gap. All inner gaps are at most \(s\). Their projections onto the preceding \(R_{j-1}\) are known from cross terms of length at most \(2j-1\). In particular the projection coefficients and their propagated pairings agree by induction. Subtract those pairings. With \(a^\perp,b^\perp\) the residuals we know all
\[
 B_n(a,b)=\langle a^\perp,P^n b^\perp\rangle,\qquad 0\le n\le 2s .
\]
On the second side use its already identified preceding subspace. The projected functions and residuals are bounded because the old space is spanned by finitely many bounded half words. These residuals together with their translates generate the new orthogonal summand on each side.

Let \(p_j(z)=\prod_{\xi\in\operatorname{spec}(P|_{E_j})}(z-\xi)\), an empty product being 1. The squared norms \(\|p_j(P)a^\perp\|^2\) are determined by the \(B_n\) through degree \(2s_j\). They vanish for the finite model, so must vanish on the other side as well. Both sets of residuals obey the same monic recurrence at all further powers. For \(s_j=0\) the residuals themselves vanish. Otherwise the residual vectors at powers \(0,\ldots,s_j-1\) span the translated spaces, and their Gram matrices agree. This gives an isometric identification of \(E_j\) including the shift by the recurrence. Together with the old space it identifies every generated product and the entire new transition. Actual words with outermost power at most \(\max(0,s_j-1)\), together with the older words, span this space, as required for induction.

At the last level every even word now agrees by splitting it into two halves and using the identified transitions. For length \(2r+1\), pair two bounded-gap spanning halves with one probe in the middle. All these matrix elements are in the checked list and determine the compression of multiplication by each probe to \(R_r\). Expressing arbitrary longer-gap halves in that space proves agreement for the full odd tensor. Necessity is immediate. \(\square\)

### Extracting the correspondence

To compare two independent inputs, let \(b=\dim V\) and first compare dimensions and spectra on the retained spaces, marking 1. In orthonormal frames reduce the allowed identifications to the compact group of orthogonal block transformations on common eigenspaces fixing the constant. Minimize the sum of squared Euclidean tensor differences for the finite list of D1 over this group. The minimum exists. It is zero exactly when an identification exists, and every minimizer then yields a valid intertwiner. If a solution exists the solution set is a torsor for the stabilizer of the list. Thus nonuniqueness of the equivalence is itself an intrinsic symmetry condition. With algebraic entries this is a finite real algebraic feasibility test. Exact decision for arbitrary uncomputable real input is not asserted.

A coordinate-free alternative contracts all copies of the tensors, treating the band operator and marked unit as additional tensors. Agreement of all complete pair contractions is necessary and sufficient. Indeed compact orbits in a Euclidean tensor space are separated by invariant polynomials: approximate a continuous separating function on their union by ordinary polynomials and average over the orthogonal group. Orthogonal invariant polynomials are spanned by contractions, by the first fundamental theorem, compare [Schrijver, orthogonal-group section](https://arxiv.org/pdf/math/0604240#page=7). The real version also follows from complexification of the tensor invariance, since rotations in coordinate planes and a reflection generate the group. A finite sublist suffices by applying the Hilbert basis theorem to the ideal of all differences of corresponding contractions on the two copies of the finite tensor space. This argument gives no small degree bound. D1 gives an explicit bound on the gaps, independent of how the compact equivalence test is implemented.

There is no need to stipulate an eigenbasis, signs, site chart or character dictionary. Recovering equality of the measured tensors does not itself require recovering points. In the favorable geometric settings of the companion notes, the same computation supplies the data from which to prove a statement about a whole smooth realization.

## 2. Shorter tests, and why the last wait matters

**Corollary D2.** In the odd case \(m=2r+1\) of D1 the maximum gap can be reduced from \(2s\) to \(s\). In the even case, with \(r\ge2\), one can use
\[
               \max\{s_2,\ldots,s_{r-1},2s_r\}
\]
instead of \(2s\). Empty lists are omitted.

**Proof.** In the induction a central gap through \(2s_j\) can be written as two gaps each at most \(s_j\) separated by the constant 1. This requires one spare insertion beyond the \(2j\) used for the Gram matrix. Every earlier span needs gaps of at most \(s_i-1\) or zero. The final odd middle-probe test uses no large central gap. This proves the two assertions. \(\square\)

**Theorem D3 (sharpness at orders four and five).** For every \(s\ge1\) there is a finite strictly positive reversible chain with \(s_2=s\) and a closed connected smooth four-dimensional heat competitor with the same whole first band, static fourth and fifth forms, and restricted transition. All tensors through four insertions with individual gaps at most \(2s-1\) agree. All tensors through five insertions with individual gaps at most \(s-1\) also agree. The four-insertion test fails at central gap \(2s\), and the five-insertion test fails with maximum gap \(s\). The smooth metric can be kept fixed for all the examples. The step may be chosen separately for each \(s\).

**Proof.** Use the warped four-torus of [Proposition C](time_moments.md), with \(0<c\le1/4\) fixed, and normalize \(f=\cos x/\|\cos x\|_2\). The complete band through 1 is \(1,f\), with heat multipliers 1 and \(u=e^{-\tau}\). The transformation \(x\mapsto x+\pi\) preserves volume and the Laplacian, making all odd stationary correlations of \(f\) zero. The even residual \(b=f^2-1\) is perpendicular to this band and has positive squared norm \(v\). Its normalized spectral measure \(\nu_\tau\) for \(K\) is a probability with infinite support in the sense of infinitely many positive atoms in \((0,e^{-(1+c)\tau}]\), possibly accumulating at zero.

Take the monic degree-\(s\) orthogonal polynomial \(p_s\) for this measure. Its nodes \(\xi_i\) are simple roots strictly in \((0,e^{-(1+c)\tau})\) with positive Gauss weights \(\omega_i\). For clarity, if it had fewer than \(s\) interior sign changes then multiplying by the linear factors at those changes would give a polynomial of one sign and nonzero integral, contradicting orthogonality. Interpolatory integration at the roots is exact through degree \(2s-1\) by division by \(p_s\). Squared cardinal polynomials give strict positivity. With \(\nu_s=\sum_i\omega_i\delta_{\xi_i}\),
\[
 \int z^{2s}\,d(\nu_\tau-\nu_s)(z)=\int p_s(z)^2\,d\nu_\tau(z)>0 .
\]

The finite label set needs no special quadrature on the manifold. Put \(m_4=\int f^4>1\). Use a symmetric random variable \(f_X\) taking values \(\pm\sqrt{m_4}\) each with mass \(1/(2m_4)\), and 0 with mass \(1-1/m_4\). Split the zero atom into \(s\) equal sites. The probability space now has \(s+2\) sites with an involution interchanging the signed pair. Its odd subspace is the line of \(f_X\); it has the required moments through degree five. The centered even subspace has dimension \(s\), containing \(b_X=f_X^2-1\) of squared norm \(v\). Choose a real orthonormal basis \(e_i\) of that subspace in which \(b_X=\sqrt v\sum_i\sqrt{\omega_i}e_i\), possible by an orthogonal change of basis.

Define the self-adjoint matrix spectrally on these sites by
\[
      P=|1\rangle\langle1|+u|f_X\rangle\langle f_X|
                    +\sum_i \xi_i|e_i\rangle\langle e_i| .
\]
The notation uses the weighted inner product. It is stochastic and strictly positive entrywise if \(u<\min_x w_x\). Indeed the nonconstant operator norm is \(u\), so its absolute kernel relative to the mass at the destination is at most \(u/\sqrt{w_x w_y}<1\), by evaluating on weighted point indicators. Choose such a fixed \(\tau\) before computing the Gauss rule, since the site masses were independent of \(\tau\). Its complete retained band is exactly \(1,f_X\), and every residual multiplier is visible.

For four occurrences of \(f\) the stationary value is
\[
 u^{n_1+n_3}\left(1+v\int z^{n_2}\,d\nu_\tau(z)\right).
\]
The finite formula replaces \(\nu_\tau\) by \(\nu_s\). For at most five insertions all odd terms vanish by symmetry, and terms with at most two nonconstant factors agree for every gap. When one extra factor is 1, at most two adjacent waits are added between two nonconstant factors. This proves both agreements and the strict failures at \(2s\) and \((s,s)\). The only remaining possible band identification changes the sign of the unit nonconstant vector, which cannot remove the even discrepancy. \(\square\)

This is a calibrated sharpness construction. Its transition was deliberately synthesized from the target moments. D1 itself compares independently given models and does not require making or assuming this choice. The example also shows why equality at an arbitrarily large preassigned finite set of waiting times cannot be promoted to all waits without a complexity bound.

## 3. A direct four-factor decision using the observed block matrices

For \(m=4\), subtracting the contribution of the retained space from the tensor of pair-product correlations gives a matrix sequence \(B_n\) in any real basis of pair products. In the finite model, its reduced multiplier set consists of those distinct \(\xi\) for which the projected product Gram coefficient is nonzero. The scalar sequence \(\operatorname{tr}B_n\) has the same support, by positivity of each coefficient. Determine the monic polynomial \(p=\prod_\xi(z-\xi)=\sum_{i=0}^s p_i z^i\) from that model. Once the low tensors and the first \(s\) residual matrices agree, the single scalar test
\[
                         \sum_{i,j=0}^s p_i p_j \operatorname{tr} B^{\rm other}_{i+j}=0
\]
is sufficient and necessary for all remaining waits. The expression is a sum of squared norms in the competing model. Thus verifying the last step requires one combination of delay observations, not the full list of high-order matrices. This is closely related to positivity in the flat extension method for moments, compare [Laurent and Mourrain, Section 1.2](https://arxiv.org/pdf/0812.2563#page=2). The half-word derivation and the sharp smooth example above are direct arguments.

For a finite model with \(s=0\) there are no residual pair products. A connected continuum with a nonconstant retained real function cannot have the same data: closure under pair products would put all powers of that function into the same finite-dimensional band. Its range is an interval. A nonzero polynomial cannot vanish throughout that interval.

## 4. Stability without separating the hidden levels

The exact test also gives a robust statement for four insertions, even when the competitor has spectrum very close to 1. The key issue is proximity of the **reference** levels to the two endpoints of the contraction interval. No minimum spacing between different reference levels is required.

**Theorem D4.** Fix common real coordinates for the residual product Gram matrices. Suppose \(B_n\) is the finite reference sequence and \(C_n\) is the competitor sequence, both of the form \(J^*T^nJ\) for a bounded map \(J\) from the finite product coordinate space and a self-adjoint contraction \(T\). The two realizations may have different \(J,T\). Suppose \(B_n\) has \(s\) distinct visible multipliers \(\xi_i\in(-1,1)\), and
\[
               \max_{0\le n\le 2s}\|B_n-C_n\|\le\epsilon .
\]
Then
\[
 \boxed{\displaystyle
 \sup_{n\ge0}\|B_n-C_n\|\ \le\
     \left(1+2\prod_{i=1}^s
        \left(\frac{1+|\xi_i|}{1-|\xi_i|}\right)^2\right)\epsilon .}       \tag{D4}
\]
Here all matrix norms are operator norms in the chosen coordinates. For a positive semidefinite reference with all residual multipliers below a fixed \(\beta<1\), this gives a uniform bound depending only on \(s,\beta\). The comparison is for a given identification. One can minimize the finite discrepancy over band identifications first and then use that same choice at every longer wait. Equivalence of whole spaces or stable recovery of individual spectral weights is a different issue.

**Proof.** Write \(p(z)=\prod_i(z-\xi_i)\), \(A=\|p\|_{\rm coeff,1}\), \(D=\prod_i(1-|\xi_i|)^{-2}\). For \(n\ge2s\) divide the monomial
\[
               z^n=p(z)^2 Q_n(z)+H_n(z),\qquad \deg H_n<2s .
\]
The coefficients of the quotient in descending order are the first \(n-2s+1\) Taylor coefficients of \(\prod_i(1-\xi_i w)^{-2}\) at \(w=0\). This follows by reversing the polynomial division. Their absolute sum is at most \(D\), by multiplying the geometric derivative series with absolute coefficients. In particular \(\|H_n\|_{\rm coeff,1}\le1+A^2D\) and \(|Q_n(z)|\le D\) on \([-1,1]\).

The reference compressed value of \(p^2\) is zero. The corresponding competitor value is positive semidefinite with norm at most \(A^2\epsilon\) by the first \(2s+1\) measurements. Functional calculus gives \(-D p(T)^2\le p(T)^2 Q_n(T)\le D p(T)^2\). Compression bounds the discrepancy in this term by \(D A^2\epsilon\). The remainder costs at most \((1+A^2D)\epsilon\) by its coefficient norm. Since \(A\le\prod_i(1+|\xi_i|)\), this proves (D4). When \(s=0\) the reference vanishes identically and the competitor is bounded by \(\|C_0\|\). \(\square\)

**Sharp dependence on distance to 1 for this matrix-moment theorem.** Fix \(s\ge1\), choose \(0<h<1/(2s+1)\), and set \(z_i=1-(i+1)h\), \(0\le i\le2s\). Give the even nodes and the odd nodes their separate probability weights \(2^{1-2s}\binom{2s}{i}\). The odd-node reference has \(s\) nodes. Their scalar power moments agree through \(2s-1\), and at \(2s\) the difference is \(2^{1-2s}(2s)!h^{2s}\) by finite differences. At \(n=\lfloor 1/h\rfloor\) the difference tends as \(h\) decreases to \(2^{1-2s}e^{-1}(1-e^{-1})^{2s}>0\). Thus no bound with a uniformly smaller exponent than \(2s\) on reciprocal endpoint distance works for general positive matrix-moment comparisons. This tests conditioning of different fixed finite data sets. It is not a continuum limit defining equivalence. These scalar measures are diagonal contraction examples. We make no claim that the conditioning lower bound is sharp under extra restrictions such as a prescribed graph or a specific smooth geometry.

**At an endpoint.** For example the two single multipliers \(-1,-1+h\) give discrepancies of order \(h\) on any fixed finite window but supremum one over all waits. A bipartite hidden mode at \(-1\) is possible without operator positivity. The exact finite comparison in D1 remains valid there. The uniform perturbation theorem deliberately excludes these reference endpoints.
