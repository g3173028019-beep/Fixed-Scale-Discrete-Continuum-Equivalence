# Every real growth exponent above the visible dimension

27 December 2026. The main conclusion includes microscopic bands that separate **every** site. A prescribed correspondence of sites with continuum points is absent from the comparison. The construction starts with a target only to prove existence. The opposite, necessary inequality in [F1](finite_growth.md) starts with measured tensors.

## 1. Statement and the exact dimension test in a finite-protocol class

Fix a closed connected smooth Riemannian \(d\)-manifold \(M\), \(d\ge2\), with normalized volume, a complete finite Laplace band through \(\Lambda>0\), and an observation protocol of any of these kinds.

1. A fixed finite list of static tensors on any smooth \(M\).
2. Any fixed finite list of repeated stationary tensors, with fixed nonnegative integer waits, on a real-analytic \(M\) with real-analytic metric. More generally the uniform smooth-space criterion in [UA, Section 2](../reconstruction_20261226/atomic_audit_protocols.md) suffices.
3. All nonnegative waits through bounded order with finite reached spectral support as in [U, Section 6](../reconstruction_20261226/bounded_degree.md). This includes every fixed order for tori and spheres.

In every case compare the unit, the inner product, the entire cutoff, its heat action and the stated tensors on all band arguments under one unknown linear identification.

**Theorem F3.** For any real \(n\ge d\), and each sufficiently small **positive** heat time \(\tau\), there is an exact finite reversible realization with the following simultaneous properties. Constants are independent of the chosen \(\tau\).

* The step \(P\) is positive definite, connected, with uniformly positive holding, bounded degree and all positive transition entries bounded below. Its entire subspace at multipliers \(\ge e^{-\tau\Lambda}\) is exactly the transported band.
* Write \(H=\tau^{-1/2}\). In the support graph with elementary edge length one the diameter is comparable to \(H\). Every ball about every site satisfies
  \[
       c r^n\le |B(x,r)|\le C r^n,\qquad 1\le r\le\operatorname{diam} X .
  \tag{F5}
  \]
  There are \(\asymp H^n\) sites with individual masses \(\asymp H^{-n}\). The covering numbers at \(1\le s\le r\le\operatorname{diam} X\) are \(\asymp(r/s)^n\) by the disjoint-ball and covering bounds.
* If the continuum band separates points, the realization can be chosen so that its band separates all microscopic sites. The sites have distinct evaluations on \(M\), with **every nonloop jump** of continuum length between \(c/H\) and \(C/H\). If the band embeds \(M\) smoothly, its evaluation displacements on those jumps obey the same two bounds. Under point separation alone the linear span reached by unrestricted positive-gap words is the entire microscopic space. Alternatively, one may use exactly repeated evaluations and then all pulled-back base words of **any** order and waits agree between the microscopic lift and its finite base.

Distances in the graph may of course be multiplied by \(a>0\). Replacing \(g\) by \((aH)^2g\), the cutoff by \(\Lambda/(aH)^2\), and the time by \(a^2\), gives precisely the same operators and tensors. Finiteness, positive spacing and exactness hold at the chosen size. The growth exponent is a ball-count convention, not a coordinate count or a topological dimension.

**Corollary F4.** Suppose in addition that the protocol includes either of the finite rank tests in [F1](finite_growth.md) with \(q=d\). Within the above classes, existence at every sufficiently large prescribed \(H\), with uniform two-sided growth constants as in (F5) and diameter comparable to \(H\), holds **if and only if \(n\ge d\)**. In the separating case this remains true when demanding separation on the microscopic side. For necessity even an upper power bound on balls through the observation scale suffices by F1. With the diameter assumption alone the global site bound also proves necessity. For \(d=4\) these tests allow precisely all real \(n\ge4\), or all integers \(n\ge4\) if an integer growth exponent is requested. The result does not identify \(d\) from \(n\) alone. It is relative to a specified, sufficiently visible continuum band and the indicated protocols.

## 2. The input finite graph

Use \(u=\tau/2,\ \ell=\sqrt u\). For protocol 3 enlarge the auxiliary band and cutoff once to include all necessary reached eigenspaces, with a finite list of static products for integration. This transports the required half words for arbitrary waits by spectral invariance and integrates the pairings, with a middle factor for odd lengths. Work below with this enlarged cutoff if used. Restricting the final result to the original cutoff recovers exactly its original band.

Use [UC](../reconstruction_20261226/atomic_audit_clouds.md), including the near-edge bounds on the reversible half step and its [positive-definite refinement](../reconstruction_20261226/atomic_audit_obstruction.md) in Section 4. On a maximal \(\epsilon\ell\)-separated net \(Y=\{y_i\}\) of \(M\), with \(\epsilon>0\) sufficiently small and fixed, we obtain masses \(w_i\asymp\ell^d\) and a positive definite reversible stochastic **full step** \(Q\). Its positive pairs include all pairs with
\[
                       \operatorname{dist}(y_i,y_k)\le L\ell
\]
and have distance at most \(2L\ell\), including loops. Every positive entry is \(\ge p_*>0\) by the uniform lower bound on each positive half-step entry and squaring. Here \(L\) is the fixed large constant in the proof of UC and \(\epsilon\) can be made arbitrarily small afterwards. The complete band of \(Q\) above and including \(e^{-\tau\Lambda}\) and its action there are correct, and \(Q\) realizes the protocol. The support distance is comparable to geodesic distance divided by \(\ell\), by rounding subdivisions of a geodesic to the net. Base balls have counts \(\asymp\min(r,\ell^{-1})^d\) for \(r\ge1\) by packing and covering.

For later use there is a finite space \(U\) of inputs to the full step, containing 1 and the band, with
\[
                   Q\Phi=\Psi,\qquad
      \Phi_i=(f(y_i))_{f\in\mathcal B},\qquad
      \Psi_i=((e^{-\tau\Delta}f)(y_i))_{f\in\mathcal B}
 \tag{F6}
\]
for a basis \(\mathcal B\) of \(U\). A finite space \(W\) is integrated exactly, including all products from \(U+e^{-\tau\Delta}U\) and terminal integrands of the requested words. In protocol 1 or 3 take \(U\) to be the auxiliary spectral band. For protocol 2 take the band and inputs to individual **full** steps in the finite words, and use \(W\) as in UA. Each such input belongs to UA's half-step input space, and the corresponding half-step output is itself an input to the second half step. Thus inputs and full-step outputs all belong to UA's space \(X_u\). On every manifold ball of radius \(L\ell/100\), the restriction of \(\Phi\) has column rank \(\dim U\). Indeed the uniform local gradient estimate (U1) for this input space bounds the gradient on a ball of that radius by \(C\ell^{-1}\) times the supremum on the concentric half-radius ball. Rounding a maximizer in the inner ball to the net loses at most \(C\epsilon\) of that supremum. A nonzero function cannot vanish on the inner ball by the uniform jet bound. Similarly evaluations on the entire net have full rank on \(W\), by the uniform \(C^1\) bound on its \(L^2\) unit sphere. These facts allow an arbitrarily small perturbation later, without any quantitative conditioning claim.

## 3. Additional binary coordinates at separated radii

The exponent \(n=d\) is already achieved by the base. Write \(\alpha=n-d>0\) and set
\[
        b_j=\lfloor \alpha j\rfloor-\lfloor\alpha(j-1)\rfloor ,
              \qquad j=1,\ldots,J.
\]
Thus at most \(\lceil\alpha\rceil\) bits are assigned to each level. Choose once a maximal \(h\)-separated set of centers on \(M\), for fixed \(0<h<\operatorname{inj}(M)/4\). The scalar \(v(y)\) is distance to the nearest center. It is 1-Lipschitz. Each closed center Voronoi cell contains the concentric ball of radius \(h/2\), is contained in the radius-\(h\) ball and is star-shaped along radial geodesics. The last property follows from the triangle inequality by moving toward the chosen center. Null boundaries can be assigned either way in integration. In the polar coordinates of each cell, radial segments end at some length between \(h/2\) and \(h\), and volume density is comparable to \(\rho^{d-1}d\rho\,d\omega\) with \(\rho=v\).

Fix \(w>10(L+1)\). Choose a small constant \(\delta<h/8\), to be further reduced in the gap proof. Take \(J\) maximal with \(s_J=2^Jw\ell\le\delta\), using sufficiently small positive \(\ell\). Define sets of sites
\[
   S_j=\{i:\ |v(y_i)-(k+1/2)s_j|\le w\ell/3
                         \text{ for some integer }k\ge0\},\qquad s_j=2^jw\ell .
\]
The sets are disjoint. Their strip centers in units of \(w\ell\) are the positive integers of exact 2-adic valuation \(j-1\). Starting at any site, a point at the central height of a strip of level \(j\) can be reached within distance \(s_j\) along the radial segment in its cell. Below the first central height go outward to it, otherwise go inward to the latest such height. Rounding to the net keeps the site in \(S_j\). Its base graph distance is \(O(s_j/\ell)\).

Let \(G\) be the binary vector group with these bit blocks. On \(Y\times G\) use masses \(w_i/|G|\). Define \(D\) to average the \(j\)-th block at sites in \(S_j\), fixing the other bits, and to act identically elsewhere. It is an orthogonal projection and a stochastic operator. Write \(Q_0\) for the diagonal matrix of the \(Q_{ii}\). Set
\[
             \widetilde P=Q_0\otimes I+
                    D((Q-Q_0)\otimes I)D .
 \tag{F7}
\]
Only nonloop base moves can change a bit. The degree and positive entries are uniformly controlled because at most \(2\lceil\alpha\rceil\) bits at the two ends can be resampled. Every same-label base edge persists, and at a site in \(S_j\) a trip to any neighbor and back permits changing the entire block. Thus the lift is connected. All its nonloop jumps have base displacements between \(\epsilon\ell\) and \(2L\ell\). Pullback from the base preserves all multiplications, averages and actions, hence every stationary word on pulled-back observables. Positivity as an operator and the complete cutoff require an additional proof.

## 4. No unobserved slow mode

**Pinned estimate.** If \(f\) on \(Y\) vanishes on \(S_j\), then
\[
          \|f\|_w^2\le C(s_j/\ell)^2\langle f,(I-Q)f\rangle_w .
 \tag{F8}
\]
Here \(C\) is independent of \(\ell,j,\delta\). To see this extend \(f\) by nearest site to a function \(F\) on \(M\). Its squared norm is comparable to \(\|f\|_w^2\) by the net and weight bounds. Define \(A(y)\) as the maximum squared difference \(|f_i-f_k|^2\) over pairs of sites in the radius-\(L\ell/3\) ball around \(y\). The minimum positive transition and \(w_i\asymp\ell^d\) imply
\[
                \int A\,d\mu\le C\langle f,(I-Q)f\rangle_w
\]
by bounding the maximum by the sum and observing that each pair contributes on volume at most \(C\ell^d\).

Along a radial segment fix a radius \(\rho\), and let \(\rho_*\) be the central height reached by the preceding rule. At \(\rho_*\) the extension is zero. Every intermediate radius \(\sigma\) is at least \(\rho/3\), and \(|\rho-\sigma|\le s_j\). If the segment length is less than \(L\ell/8\) then \(F(\rho)=0\) by the strip width. Otherwise divide into equal subsegments of lengths between \(L\ell/16\) and \(L\ell/8\). For \(\epsilon<L/16\) the squared difference of \(F\) at each pair of endpoints is bounded by \(A\) **throughout** its subsegment. Telescope and apply Cauchy–Schwarz to get
\[
          |F(\rho)|^2\le C(s_j/\ell^2)
                 \int_{[\rho,\rho_*]} A(\sigma)\,d\sigma ,
\]
where the interval is unoriented. Multiply by the polar density and interchange integration. For each \(\sigma\) the relevant \(\rho\)'s occupy length at most \(2s_j\), with \(\rho^{d-1}\le3^{d-1}\sigma^{d-1}\). This proves (F8) after integrating all rays and cells. The macroscopic center net avoids a cut-locus estimate.

Decompose in sign characters of \(G\). The trivial character gives \(Q\). Each other character gives
\[
                   D_\chi QD_\chi+(I-D_\chi)Q_0
\]
on \(Y\), where \(D_\chi\) zeros every site in \(S_j\) for each block in which the character is nontrivial. This is a direct sum of a principal compression of the positive definite \(Q\) and a strictly positive diagonal, hence positive definite. On the diagonal block every entry is at most \(1-p_*\) since every site has a nonloop neighbor. On the compression choose any one such \(j\). By (F8) its upper spectral bound is
\[
               1-c(\ell/s_j)^2\le1-c\ell^2/\delta^2 < e^{-\tau\Lambda}
\]
upon taking \(\delta\) sufficiently small, since \(\tau=2\ell^2\). The diagonal block is also below the cutoff for sufficiently small positive \(\ell\). This proves completeness.

## 5. Ball counts and covers

In \(r\) steps the base moves at most \(2Lr\ell\), so the strip centers encountered, in units of \(w\ell\), lie in an interval of length at most \(4Lr/w+1\). Take \(j_0=\lceil\log_2(4Lr/w+2)\rceil\). Among levels \(j>j_0\) at most one strip center can occur since they are multiples of \(2^{j_0}\). Thus at most \(\lfloor\alpha j_0\rfloor+\lceil\alpha\rceil\) bits can vary. The base count gives the upper \(C r^{d+\alpha}\).

Conversely every prescribed block \(j\) can be reset, leaving all other bits unchanged, by a round trip of at most \(C 2^j\) steps using a two-edge trip at \(S_j\). The sum of these costs through level \(k\le J\) is at most \(C'2^k\). For \(r\) beyond a fixed constant choose the largest \(k\le J\) with \(C'2^k\le r/2\), allowing \(k=0\) to mean no trip. All \(2^{\lfloor\alpha k\rfloor}\) resulting labels can then be combined with every base point reachable in \(r/2\) steps. The diameter of the lift is at most \(C''/\ell\) by the same trips through \(J\), and at least \(c/\ell\) by projection. Since \(2^J\asymp1/\ell\), the label count is \(\gtrsim r^\alpha\) through this diameter with constants depending on \(\delta,w,\alpha\). The base contributes \(\gtrsim r^d\). Adjust constants for bounded radii. This proves (F5). In particular the additional power need not be an integer, and the entire growth range can be a fixed positive fraction of the macroscopic scale.

## 6. Removing all repeated evaluations without changing the graph

This is a finite perturbation preserving exact equations. When the band separates \(M\), it rules out an upper bound on microscopic growth from point separation alone.

Let \(\mathcal E\) be the symmetric support of \(\widetilde P\), including all loops. Initially the input and output matrices \(\Phi,\Psi\) of (F6) are repeated at each binary label. Write \(m=\dim U\). For any nearby evaluation matrix \(\Phi'\) the linear map
\[
       A\longmapsto A\Phi',\qquad A=A^T,\quad
                       \operatorname{supp}A\subseteq\mathcal E
 \tag{F9}
\]
has image precisely the matrices \(B\) with \((\Phi')^TB\) symmetric.

Here is the proof. A matrix \(Z\) in the orthogonal complement of the image satisfies \(Z_i\cdot\Phi'_k+Z_k\cdot\Phi'_i=0\) on every allowed pair, with loops giving the diagonal equations. On any clique \(C\) where \(\Phi'_C\) has rank \(m\) this says \(Z_C(\Phi'_C)^T+\Phi'_C Z_C^T=0\). Orthogonal projection off the columns of \(\Phi'_C\) shows \(Z_C=\Phi'_C K_C\), then \(K_C^T=-K_C\). Such matrices agree across any overlap of rank \(m\).

Within each label take all radius-\(L\ell/4\) manifold balls centered at base sites as cliques. Consecutive centers within \(L\ell/8\) give overlaps containing a radius-\(L\ell/100\) ball, of rank \(m\) by Section 2. These centers form a connected graph by rounding geodesics. For each level \(j\) choose a base site within \(\epsilon\ell\) of the central height of the first strip. Its whole radius-\(L\ell/4\) ball lies in \(S_j\). Choose two disjoint subballs of radius \(L\ell/100\) inside it, using the small normal neighborhood. For two labels differing only in block \(j\), use the first subball in the first label and the second in the second label. Their union is a clique by (F7), because every cross pair has distinct base positions and permits resampling that block. Each overlap with its same-label clique has full rank. This joins all labels. All rank conditions persist for sufficiently small perturbations at this fixed finite size. Thus the only obstructions are \(Z=\Phi' K\) with \(K\) skew, proving the image claim and constant rank of (F9).

Now move all sites independently by arbitrarily small distances on \(M\) to make every position distinct. Restore the prescribed integrals on \(W\) by changing the original masses continuously, solving the linear system on a full-rank minor of its evaluation matrix. This minor exists by Section 2 and persists nearby. The restored masses \(w'\) remain positive and within fixed factors of their original individual values by taking the movements small enough. The new input and output matrices at these positions satisfy
\[
          (\Phi')^T D_{w'}\Psi'
          =\big(\langle f,e^{-\tau\Delta}g\rangle\big)_{f,g\in\mathcal B},
\]
which is symmetric. By (F9) choose a symmetric flow \(A'\) on the same support with \(A'\Phi'=D_{w'}\Psi'\), continuously close to \(A_0=D_{w_{\rm lift}}\widetilde P\). Explicitly correct the residual \(D_{w'}\Psi'-A_0\Phi'\) on independent columns of the map (F9) using an invertible maximal minor. The residual is in the image, and this correction tends to zero with the displacement at fixed size. All original positive flows can be kept within a factor two of their original values. There are no new edges.

The constant input gives row masses, so \(P'=D_{w'}^{-1}A'\) is reversible stochastic. The exact action on the band persists, with its isometric Gram by \(W\). Positive definiteness and the strict complementary spectral inequalities persist by continuity in symmetric coordinates. The equations on \(U\) transport every requested full step, and multiplication of evaluations and integration on \(W\) give every requested word. All positive entries still have uniform lower bounds. The transported band separates the distinct positions when the smooth band does. Displacements can be taken less than \(\epsilon\ell/4\), so every nonloop jump retains length between \(\epsilon\ell/2\) and \((2L+1)\ell\). For a smooth embedding compactness gives the corresponding bounds on evaluation displacement.

With separation, consider the linear span generated from the unit by prepending multiplications by band functions followed by one positive step. It is invariant under \(P'\) by the constant argument, hence under its inverse by finite dimensionality and positive definiteness. It is therefore closed under each band multiplication. Polynomials in point-separating coordinates yield all functions on a finite set by interpolation. Thus there is no permanently unreachable complementary space in this version. The finite protocol is essential, since sufficiently rich words could detect this enlarged dimension.

This last operation supplies no uniform lower separation of the evaluations in the **continuum** metric. Indeed \(H^n\) points cannot be uniformly \(c/H\)-separated there if \(n>d\). Their microscopic separation is the specified graph edge length \(a\). If one also demands such a continuum packing bound for the recovered evaluations and the diameter and lower growth in F3, the packing estimate gives \(n\le d\), and the rank test then forces equality. The base construction attains it. This additional condition is stronger than injectivity of the observed band.
