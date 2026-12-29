# Independent review of exact multiplication compression and the Lorentz endpoint

26 December 2026. I checked [the endpoint construction](audit_compact_endpoint.md), its finite dilation in [the preceding audit](audit.md), and [the countable boundary theorems](countable_boundary.md). I found no failure of Theorems 2–3 or H1–H3 under their stated structural hypotheses. The normalization, compensation, finite jets, direct-sum estimates and positive-kernel construction are compatible. There is a quantifier correction to a sentence following H2 and a scope qualification concerning non-invariant probe spaces. The final section develops a possible strengthening of the rank conclusion separately from the review of the existing proof.

## 1. Boundary statements and qualifications

**H1.** Let \(R\) be the closed span of the source half words as defined there. The elementary point is that injectivity on the *source* forces
\[
               K u\in R\quad\Longrightarrow\quad u\in R .
\]
Indeed \(R\) reduces \(K\) by self-adjointness, and the component of \(u\) orthogonal to \(R\) must be in \(\ker K=0\). Thus \(KM_fR\subseteq R\) implies \(M_fR\subseteq R\). One may run the entire Gram argument on \(R\), with no totality assumption, obtaining a uniquely forced isometry \(J:R\to\ell^2(w)\) onto the discrete reached space and
\[
   PJ=JK|_R,\qquad PM_{f'}J=JKM_f|_R,\qquad
   L_f=M_{f'}J-JM_f|_R\ \text{ with range in }\ker P.
\]
Joining two halves sums the two positive outside waits. Inserting a multiplier at the junction keeps them separate, so all matrix elements used are permitted by the positive-gap protocol. To recover \(Jf=f'\) one may use the inverse of the band action in a single propagated factor. The image of \(J\) reduces \(P\) and is orthogonal to \(\ker P\), so \(J^*L_f=0\). Conversely the two identities eliminate all internal errors after a positive transition. A zero central wait in a squared norm gives the norm of each error on the dense half-word span. Under totality this proves exactly H1 as written. Non-totality only limits the domain and the uniqueness of any further extension.

**H2.** The compression error for products has the indicated positive sign. In the non-total case use the same statement on \(R\), which already contains 1 and is invariant under all the multipliers. If \(C=\sum_\alpha a_\alpha a_\alpha^\top\), the error is \(\sum_\alpha L_{a_\alpha\cdot f}^*L_{a_\alpha\cdot f}\). A nonpositive sublevel constraint forces every one of these errors to vanish. Bounded polynomial approximation on a compact interval then identifies the laws and gives the nonatomic obstruction.

The sentence following H2 about *every* nonconstant direction escaping at least one convex constraint needs a qualification. Not every direction belongs to the range of any quadratic part of a source identity. For example a single nonconstant real probe on a connected manifold has an interval in its range, so the only quadratic identity in that scalar is the zero polynomial. The implication supported by H2 is the following.

> For every source quadratic equality with positive semidefinite quadratic part whose range contains a nonconstant smooth direction, at least one site of any matching countably atomic model must violate the corresponding closed sublevel constraint.

This preserves the sphere obstruction and is compatible with the independent-coordinate construction inside the regular image. The six-factor test in the square-cyclic case also has the correct normalization. On the discrete side the propagated square is \(J K^n f^2\) for \(n\ge1\), since a positive propagation kills the first multiplication error. The joined squared norm at the middle therefore has excess \(\eta^2\|L_f K^n f^2\|^2\). Distinct positive multipliers with a summable scalar expansion allow extraction of the largest nonzero coefficient even along an arbitrary unbounded subsequence.

**H3.** With \(A_i=M_{f_i}|_R\), \(B_i=M_{f_i'}\), \(T_n=J^*Q_nJ\), the sign is
\[
 [A_i,T_n]=J^*Q_n L_i-L_i^*Q_nJ
           =-J^*(I-Q_n)L_i+L_i^*(I-Q_n)J .
\]
The first equality uses \(B_iQ_n=Q_nB_i\); the second uses \(J^*L_i=0\). For \(S_{d,1}\) strong convergence of the projections kills either tail in ideal norm by finite-rank approximation. [Voiculescu, Sections 2–3 and 6](https://arxiv.org/pdf/2503.23248#page=6) uses the same weight \(j^{1/d-1}\), the increasing finite-rank positive contractions and the positive constant in the absolutely continuous multiplicity formula. The source tuple is the commuting tuple to which the formula applies.

The direct proof also works. For \(d\ge2\) a smooth annulus of radius \(r\) in the cutoff kernel \(z_i/|z|^2\) contributes at most \(C_N r^{d-1}(1+r|k|)^{-N}\) by rescaling. Both geometric sums over dyadic radii are finite with the claimed \(O((1+|k|)^{1-d})\) bound whenever \(N>d-1\). This includes \(d=2\). Compression from a larger periodic box cannot increase singular values. With \(T\) finite rank the trace cyclicity gives \(\operatorname{Tr}(T[A,D])=\operatorname{Tr}([T,A]D)\), so the absolute trace estimate applies. The commutator has rank at most \(2n\), and each partial sum with decreasing positive weights is a nonnegative combination of Ky Fan norms. The resulting lower bound acts on actual site tails, not on the best arbitrary low-rank approximants.

At \(d=1\) the Fourier multiplier of \(z/(z^2+\epsilon^2)\) is \(-i\pi\,\operatorname{sgn}(\xi)e^{-\epsilon|\xi|}\) in the convention used in Section 9. Restrict after extending by zero to get the same norm bound. The commutator kernels converge in \(L^2(I^2)\) to 1, and the trace pairing is first taken with a **fixed finite-rank** \(T\). No uniform trace convergence in both parameters is needed. In particular the bound \(|I|/(8\pi n)\) on the operator-norm site tail follows as stated.

If \(R\) is smaller than the original space, its containing the multiplier-polynomial closure of 1 is enough. The marginal law on a regular \(d\)-coordinate patch dominates a positive density on a box, and the singular part of the global marginal can be removed on a Lebesgue-null set. Multiplication by the inverse square root of the remaining density identifies a reducing copy of Lebesgue \(L^2\) on this box. This verifies the use of H3 in the endpoint note's Section 13.

Theorem 3 itself need not assume that its finite-dimensional probe subspace \(V\) is invariant. Its full isometry still intertwines the heat step and gives the word equalities. Referring to a restricted action **on** \(V\) requires invariance, and referring to the entire retained spectral space requires the full cutoff. The distinction is already respected by the hypotheses in H1 and Section 13.

## 2. The exact upper construction

**Weights and operator identities.** For the unnormalized columns in (2), the lower norm bound uses the tail \(a\ge2b\), and the pointwise bound \(v_k(n)\gtrsim1/a\) follows from \(\sqrt{a/b}/(1+\log(a/b))\) being bounded below. Normalization is stable since the column norms are uniformly bounded above and below. The derivative on the common tail of adjacent columns has square sum \(O(b^{-2})\), and the lost entry has size \(1/b\). Thus the squared overlap loss is at most \(C(1+s)^4/(k+A)^2\), and the product of the two entries at \(n=k\) is at least \(c/(k+A)^2\). This is exactly the cancellation giving (5). No estimate of the corrections by a constant independent of the gap \(s\) is required.

On the \(k,j\) block the weight from the uncorrected sums is \(\sum_n u_k(n)u_j(n)\), since \(w_n'=u_0(n)^2\). The sole correction for \(k>j\) is multiplied by \(\beta_{k-j}u_k(k)u_j(k)\), giving the missing scalar **once**, with its transpose on the opposite block. The diagonal coefficient is 1. Although the individual \(T_n\) need not have uniformly bounded norms, the series of bilinear forms is absolutely convergent by
\[
 \sum_{n,s}w_n'\beta_s|\langle T_n v,B_{i,n,s}T_n u\rangle|
     \le \sup_{n,s}\|B_{i,n,s}\|\,\|v\|\|u\| .
\]
This justifies passage from finite block vectors to all inputs. Spatial splitting is needed for \(B_{i,n,s}\) and the local dilations, **not** for \(T_n\), which can use coarser levels than the dilation box.

**Finite dilation.** The third tensor is symmetric by the initial-column identity and self-adjointness. In [Section 5.2](audit.md) the two radii contribute zero first moment per direction, \(p/M\) in the second moment coefficient and \(\gamma_h\) in the third. The prescribed remaining conditional means give \(E(Y_i b)=E(Y_i bb^\top)=0\) by the first-moment cancellation on each label. The assigned covariance matrices contribute \(W\) in total and \(D_i\) after weighting by \(Y_i\). The triangular factor has each row norm at most the square root of the conditional covariance norm, so multiplication by the first \(j\) signs costs at most a factor \(\sqrt j\). This reasoning places no commutation requirement on the \(D_i\).

One useful quantitative version is that for a fixed number of probes and matrix norm bound \(C\ge1\), the support and triangular constants can be taken \(O(1+C)\). The two finite right inverses give \(|\gamma_h|,\|b_h\|=O(C)\). Choose the exceptional radius a sufficiently large fixed multiple of \(1+C\). Then sign masses are comparable to its inverse square, \(W\ge I/2\), and the conditional covariance norms are \(O((1+C)^2)\). This is used in the last section.

**Redundant coordinates.** The first finite-jet assertion follows from strong unique continuation applied after the spectral components are isolated. [Donnelly and Fefferman, Theorem 1.1](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=1) is stated for a smooth metric; their later analytic assumption pertains to a different theorem. If a nonconstant band combination is flat after subtracting its value, polynomial projectors in the differential operator preserve flatness and every nonconstant eigencomponent vanishes. At a regular rank-\(d\) point with no higher rank nearby, all probes are constant along local \(y\)-fibers since \(d\) selected ones span the differential image. No transverse jets are then needed in this reduction.

For the change \(x_i=z_i+t z_i^M\) the monomial columns divided by \(t^{|\alpha|}\) have limiting jets of distinct monomials \(z^{M\alpha}\), of degrees from \(M\) through \(Mdr\). Their linear span has zero intersection with the span of the original columns by restricting first to orders below \(M\). A finite nonzero minor therefore persists at a finite \(t\) and on a smaller compact chart. The local chart parameter is independent of the heat step. This proves (18) without assuming that an arbitrary product space enjoys unique continuation.

In (19) the scale factor \(l^J\) is a lower bound on the weighted coefficient norm, not the final loss in the inverse estimate. The \(O(l^{J+1})\) remainder is absorbed before bounding the rescaled derivatives. A derivative of order above \(J\) receives its own power of \(l\), which supplies the same bound. Equivalence between the norms of the Taylor polynomial and its coefficients is uniform because the conditional density is bounded above and below. For (20) apply (19) to \(F-\bar F_B\) on the *parent* box \(B\). This bound controls its scaled derivatives on both the parent and each immediate child. Multiplication by a unit-norm piece of \(G\), followed by Taylor approximation on the level \(n-1\) cubes, therefore gives the factor \(C\sigma_B(F)2^{-(r+1)(n-j)}\), after absorbing \(2^{r+1}\). It dominates (5). Thus normalizing in potentially very small variance directions is legitimate. A uniform lower bound of order \(l^2\) on all covariance eigenvalues would in general be false and is not used.

For \(j=0\) the corrected multiplier on \(f_l\) can have an extra term \(c_{n0}E_n(f_i f_l)\). It need not vanish. It is symmetric in \(i,l\), exactly the condition the dilation needs. For \(j\ge1\) the initial vectors extended by zero belong to \(V_{j-1}\) and are killed by the correction. Affine recombination preserves the initial-column identities by linearity, including the scalar contributions from the centered means.

**Endpoint estimates and gluing.** Equation (11) follows from \(\sum_s\beta_s4^s<\infty\) and the shifted bound on \(u_j(j+r)\). For (12), dropping the projection can only increase the squared bound, after which summation in \(n\) gives \(\|u_l-u_j\|_2^2\) for each output level. The two off-diagonal bounds absorb the polynomial factor in the separation. Summing the norms for the input tail gives (13). The ratios of consecutive thresholds \(2^{-k}/(k+A)\) are between 2 and 4 in descending order, so integration introduces no extra logarithmic factor. The slow transverse dimension growth gives exactly the logarithmic numerator in (14). The series at \(q=1\) is not claimed to converge.

The transverse conditional change of variables is valid on the precompact chart boxes and keeps the active coordinates unchanged. The normalized product density allows the two families of projections in (16) to commute. On restricting \(W_{l,b}\) to an output box, the estimate by the initial \(C H_{l,b}^{m+1}\) basis entries holds even if restrictions of different levels cease to be orthogonal. Only inclusion in their successive linear spans is used. Conditional normalization avoids any inverse power of the mass of a spatial block. The \(x\) series has exponential decay since \(r=m+5\), and the \(y\) summand grows at most as \((b+1)^{2h-S+m+2}\), summable for the prescribed \(S\). Chart constants can depend on the finite jet order, while the derivative order required on the tested heat kernel is uniform.

The open regular boxes can be made disjoint modulo null sets by the stated removal and dyadic refinement. Each subbox has a smooth coordinate inverse on its compact closure. Hence the row estimate relative to its center really is \(O(\operatorname{diameter})\) in the scaled smooth norm. First choose subdivisions for row accuracy and probe bounds, then choose the integer \(A\) separately on each subbox. The latter choice does not change those two bounds. Direct sums preserve local singular values because both domain and target masses on a summand have the same prefactor. The subadditivity and Minkowski inequalities in Section 6 yield simultaneous membership for all finite \(q>1\) by the countable diagonal choice; the weak endpoint also follows by monotonicity of the counting function. Each actual row, individually, is an \(L^2\) functional. Applying its uniform smooth estimate in each variable is valid for the smooth fixed-time kernel, and the resulting fixed positive lower bound on \(P_{zz'}/w_{z'}\) suffices for strict positivity on a countable space. The constant and reversibility follow from \(U1=1\) and self-adjointness.

**Distinct values and static scalar moments.** In Section 10 the zero set of a nonnegative polynomial of degree at most three on the open convex box contains the segment between any two interior zeros, by the double-root argument on that line. The covariance identity supplies a full-affine-span support, which proves the relative-interior assertion. The perturbation can avoid countably many proper affine hyperplanes because the probe transformation is nonsingular in the local conditional coordinates. In Section 11 the two exceptional scalar levels give full conditional affine span in the other coordinates, so the two equations \(D\pm RE=0\) are valid. The last diagonal increment in the degree-\(a+1\) moment Gram guarantees at least \(a+2\) distinct scalar values. This gives the necessary polynomial root counts. The endpoint powers are fixed by both the local dilation and \(T_n\). None of these identities permits an unrestricted repeated interior time.

## 3. Additional finite checks

I used exact rational arithmetic in two independent finite checks, with no change to the source programs.

* On \([0,1]\) with uniform measure, take \(G=\mathcal P_8\) and the two probes \(x^7,x^8\). At dyadic levels 0, 1 and 2 the common fine basis has dimension 36. Local monomial Gram entries are \(1/(i+j+1)\) times cell mass. For each \(k\) use the normalized three-entry column with zeros before \(k\), entries \((3/5)(4/5)^{n-k}\) for \(k\le n<2\), and last entry \((4/5)^{2-k}\). Using (4)–(8) for these columns, with all unused gap choices grouped into one event, gave both matrix identities exactly, and all six conditional matrices per probe were weighted self-adjoint with the required initial columns. In particular \(E_1M_{x^7}x^8\ne0\); the two corrected mixed columns agreed even in this genuinely nonzero case.
* In the five-dimensional simultaneous dilation with two probes and two remaining coordinates, use the two axes and \((3/5,\pm4/5),(4/5,\pm3/5)\) as directions, radii 20 and 40 and both signs. I checked the mass, conditional covariances, all third-tensor and mixed entries, and both matrix identities for 25 conditional labels with noncommuting remaining blocks \(\left(\begin{smallmatrix}1/2&1/7\\1/7&-1/3\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1/8&-1/9\\-1/9&1/5\end{smallmatrix}\right)\). The cubic coefficients were \((1/3,-2/5,5/7,-3/8,1/2,-1/9)\) and the directional means \(((i+1)/8,(-1)^i(2i+1)/12)\) indexed from \(i=0\). The checks used exact conditional second moments without numerical square roots.

These checks concern the algebraic identities, not the infinite ideal estimates. In particular the short test columns were chosen for exact arithmetic and are not numerical approximations to the infinite tails of (2).

## 4. Sharpening the variable-rank case in Section 13

This is a separate consequence developed during the review. A constant-rank chart argument alone does not treat a positive-measure critical set with empty interior. On such a set one can instead use rectangular cells, with a slower refinement in directions invisible to the first derivative. The deficit in rank provides enough room to pay for the loss in conditioning on the irregular set.

**Claim.** For a nonconstant finite Laplace-band subspace containing 1, let \(d\) be the **maximum** rank of its joint map on the smooth closed connected \(m\)-manifold. The isometry and strictly positive transition of Theorem 3 can be constructed with errors in all \(S_{d,q}\), \(q>1\), even when the rank varies on sets of positive volume. In particular, for an invariant observation space the infimum and attainment conclusions of Section 13 hold with this maximum rank. The lower bound is already established on any maximum-rank patch. Only the upper construction needs modification.

### 4.1. Geometry of a lower-rank piece

Apply the existing construction on the open rank-\(d\) set, using its own local boxes. For the rest, consider a rank-\(a\) stratum, \(1\le a<d\). Rank zero is null: take any nonconstant band direction and use the first nonzero positive derivative order to cover its critical set by countably many smooth hypersurface pieces, as in [the compact construction](audit_compact.md). Null strata may be discarded.

On a neighborhood of each point of rank \(a\), choose \(a\) independent probes as the first local coordinates \(z\), and complementary coordinates \(y\) of dimension \(m-a\). At every point of the rank-\(a\) set in this chart, all \(y\)-derivatives of order one of all probes vanish. At almost every point of this measurable set **every derivative containing at least one \(y\)-differentiation** vanishes. In fact at a Lebesgue density point a smooth function zero on the set has all its derivatives zero. A first nonzero homogeneous Taylor term would give an open cone of nonzero values of positive relative volume. Apply this observation to the finitely many first \(y\)-derivatives. This proof does not require an open constant-rank neighborhood.

Fix an integer \(L>m\), put \(\alpha=1/L\), and write
\[
       D_a=a+\alpha(m-a)<d .
\]
Choose a single integer polynomial degree \(r\) so large that \(B_*=\alpha(r+1)>2m+6\). It may be used on every lower-rank piece. Use the jet-coordinate device of Section 8 on **all \(m\) coordinates**, applying the separate scalar changes to the \(z\)'s and the \(y\)'s without mixing them. The vanishing of all derivatives containing a \(y\)-differentiation on the density points persists. Shrink to a coordinate cube with compact closure and rescale to unit sides. On this cube the fixed space
\[
      G=\operatorname{span}\{1,f_1,\ldots,f_b,\ x^\gamma:
                              0\le\gamma_i\le r,\ 1\le i\le m\}
\]
has, after omitting the repeated constant, a basis with uniformly independent jets through some order \(J\). Here \(x\) denotes all the new coordinates. The ambient volume has density bounded above and below in the cube. Countably many such cubes suffice, assigning overlaps to the earliest one. Denote the measurable set of assigned density points in one cube by \(E\).

Use nested dyadic rectangles of level \(k\) with sides \(2^{-k}\) in the first \(a\) variables and \(2^{-\lfloor\alpha k\rfloor}\) in the remaining variables. The number of descendants \(j\) generations below any rectangle is at most \(C_m 2^{D_a j}\). After rescaling any such rectangle \(Q\) meeting \(E\) to the unit cube, each probe obeys
\[
       \|f_i-f_i(x_Q)\|_{C^{r+1}(\mathrm{scaled}\ Q)}
                                            \le C\,2^{-k}
\tag{V1}
\]
for a point \(x_Q\in Q\cap E\). To check this, every scaled nonconstant derivative containing a first-group variable gets at least one factor \(2^{-k}\). A derivative involving only the second group and of positive order is flat at \(x_Q\). Its ordinary supremum on \(Q\) is \(O(2^{-\alpha L k})=O(2^{-k})\) by Taylor's theorem to the fixed order \(L\), with bounds on a compact coordinate closure. The function difference itself follows by integration of the scaled first derivatives. The estimates concern the ambient smooth functions on \(Q\), even though the input measure below is restricted to a measurable subset.

### 4.2. Retaining conditional norm control on measurable sets

Choose \(\theta>0\) with
\[
               3\theta<\alpha,\qquad
               1-2\theta>D_a/d .
\tag{V2}
\]
We can partition \(E\), modulo a null set, into countably many positive-volume pieces \(F\) such that in every level-\(k\) rectangle \(Q\) with \(|Q\cap F|>0\),
\[
       \|u\|_{C^{r+1}(\mathrm{scaled}\ Q)}
           \le C_F 2^{\theta k}\|u\|_{L^2(\mu\mid F\cap Q)}
                        \qquad(u\in G).
\tag{V3}
\]
The measure on the right is **conditional probability**. In particular the loss is allowed to grow very slowly. A uniform loss on arbitrary measurable sets is not needed.

Here are the details. Choose a Taylor degree \(J_0\ge\max(J,r+1)\) with \(\alpha(J_0+1)>J+\theta\). Fix \(\eta>0\) so small that \(mJ_0\eta\le\theta\). First obtain pieces \(F\) for which every occupied rectangle has relative Lebesgue volume at least \(c_F2^{-\eta k}\). Given a residual set of positive measure, cut off the tree at depth \(N\). Starting with that residual set, work from the bottom level up to the root. At level \(k\) delete its current intersection with any rectangle where the current volume fraction is below \(c_F 2^{-\eta k}\). The volume deleted is at most \(c_F\sum_{k\ge0}2^{-\eta k}\), which we take below half the initial residual volume. As \(N\) increases, the outputs are decreasing: each fixed-level deletion map is monotone for inclusion and the added finer pass starts from a subset. Passing to their intersection leaves at least half the original residual volume. If a rectangle survives with positive volume in this intersection, at each finite depth beyond it no ancestor deleted it, so its final fraction at that depth was at least the prescribed threshold. The bound persists. Repeat on the residual; the volumes remaining decrease geometrically. This gives the partition.

For a polynomial of coordinatewise degree at most \(J_0\) on a unit cube, its supremum is at most \(C\sigma^{-mJ_0}\) times its conditional \(L^2\) norm on a subset of volume fraction \(\sigma\) with comparable ambient density. To see this, the polynomial is bounded by a fixed multiple of that norm on a subcollection of fraction at least \(c\sigma\) by Chebyshev. In one dimension choose \(J_0+1\) points in that collection separated by \(c_{J_0}\sigma\), and use Lagrange interpolation. In higher dimensions a base set of fraction at least \(c'\sigma\) has last-coordinate sections of fraction at least \(c'\sigma\), by Fubini. Apply the one-dimensional result on these sections and induct on the base, at every fixed last-coordinate value. The same bound controls the polynomial's fixed scaled derivatives by finite-dimensional norm equivalence.

The scaled Taylor polynomial of \(u\in G\) at the rectangle center through order \(J_0\) has coefficient norm at least \(c\,2^{-Jk}|u|_G\) for a fixed coefficient norm on \(G\). Indeed all sides are at least \(2^{-k}\) and the jets through \(J\) have that uniform independence. Its scaled \(C^{r+1}\) remainder is at most \(C2^{-\alpha(J_0+1)k}|u|_G\). Apply the preceding polynomial bound with \(\sigma\ge c_F2^{-\eta k}\). The remainder cost, even after multiplying by \(C_F2^{\theta k}\), is absorbed by the coefficient lower bound for all sufficiently large \(k\). This gives (V3). The finitely many earlier occupied cells have definite conditional Gram matrices because a nonzero element of \(G\) cannot vanish on a positive-measure set: at a density point that would contradict its jet bound. Increase \(C_F\) there. All constants can depend on the piece, independently of later levels.

### 4.3. Compensation with a controlled loss in the dilation bounds

Choose a starting level \(k_0\) on each piece \(F\), to be set for smooth row accuracy. Work on \(F\cap Q_0\) with its conditional measure, for one occupied starting rectangle \(Q_0\) of that level. Use \(V_j\) of arbitrary restrictions of \(G\) on its occupied level-\((k_0+j)\) descendants. The spaces are nested, contain all probes and 1 at level zero, and have dense union by the piecewise constants and shrinking diameters. They have dimensions at most \(C 2^{D_a j}\). Write \(\Pi_j,E_j,T_n,B_{i,n,s}\) exactly as in Sections 2–3 of the endpoint note, using its weights and its free integer \(A\). The projections here are with respect to the actual conditional measure, with no product or independence assertion.

For \(n>j\), estimates (V1)–(V3) give
\[
     \|E_n M_{f_i} E_j\|
        \le C_F\,2^{-(1-\theta)(k_0+j)}\, 2^{-B_*(n-j)} .
\tag{V4}
\]
On a level-\((k_0+j)\) cell subtract the constant in (V1), whose product with the input is already in \(V_j\). The remaining product has scaled \(C^{r+1}\) norm at most \(C_F2^{-(1-\theta)(k_0+j)}\) times the input's conditional \(L^2\) norm. Taylor approximation of degree \(r\) on each descendant at level \(k_0+n-1\) costs the additional factor \(C2^{-\alpha(r+1)(n-j)}\) in supremum norm. Those Taylor polynomials belong to \(G\). Squaring and adding with the parent masses proves (V4).

For \(s\le n\) use the dilation rectangles of relative level \(b=\max(0,n-s-1)\), and for \(s>n\) use \(b=n\). Put \(k_B=k_0+b\). If \(f\) is any linear combination of probes, centering on such a rectangle gives
\[
      \|B_{f,n,s}|_B-\bar f_B I\|
                        \le C_F 2^{2\theta k_B}\sigma_B(f) .
\tag{V5}
\]
For the uncorrected term apply (V3) to \(f-\bar f_B\) on \(B\). For the correction use the same scaled bound for this factor on the immediate children (or \(B\) itself), and (V3) separately on the input on each such child. This costs the two factors \(2^{\theta k_B}\) up to a constant. Taylor approximation gives \(C2^{-B_*s}\) as in (V4), which absorbs the polynomial times \(8^s\) in the compensation. Constants in the multiplier do not contribute to the off-diagonal block. Symmetry of the initial columns follows exactly as for Section 8, including \(j=n-s=0\).

After true conditional covariance normalization the simultaneous dilation thus has coordinate bounds \(C_F2^{2\theta k_B}\sqrt{i+1}\) at index \(i\), by the linear dependence on the matrix bound proved in Section 2 above. Undoing the affine change and using (V1) bounds the actual probe deviations from their local means by \(C_F 2^{-(1-2\theta) k_B}\). The matrix identities (8) remain exact. In particular the forms extend from finite blocks because the unnormalized corrected matrices are uniformly bounded by (V1) and (V5). The first error term of Section 4 of the endpoint note now uses
\[
      \|M_{g_i} S_{n,s}-S_{n,s}\Pi_n M_{f_i}\Pi_n\|
              \le C_F2^{-(1-2\theta)(k_0+n)}\,2^s
\]
on \(V_n\), simply by subtracting the local means. The sum \(\sum_s\beta_s4^s\) is unchanged. The second error term uses (V4) and its transpose, which still have exponential decay in the level difference even after transferring the prefactor to the input level. The same column difference estimate (3) therefore yields
\[
     \|L_i(I-\Pi_{k-1})\|
       \le C_F\frac{2^{-(1-2\theta)(k_0+k)}}{k+A}.
\tag{V6}
\]
For example on a single input block \(E_j\) the squared first-term bound is at most a constant times \(2^{-2(1-2\theta)(k_0+j)}(j+A)^{-2}\) by summing the geometric tail from \(n=j\) with \(u_j(n)\le C(1+n-j)/(j+A)\). For the commutator term use (V4) with \(n,j\) interchanged when the output level is smaller, losing at most \(2^{(1-\theta)|n-j|}\), absorbed by \(2^{-B_*|n-j|}\). Sum the input bounds geometrically. Since \(\dim V_k\le C2^{D_a k}\), (V2) and (V6) give
\[
     [L_i]_{d,1}\le
          C_F 2^{-(1-2\theta) k_0}
             \sum_{k\ge0}\frac{2^{(D_a/d-1+2\theta)k}}{k+A}.
\tag{V7}
\]
This is finite and arbitrarily small for large \(A\). Only the **lower-rank pieces** enjoy this stronger \(q=1\) estimate. The open maximum-rank region still carries the endpoint obstruction.

### 4.4. Uniform smooth rows on the irregular pieces

The growth in the triangular bounds in (V5) cannot be ignored when the dilation rectangle is very small. The constant column removes the problematic contribution. Order the local orthonormal basis after \(1\) and the normalized probes by adjoining the restrictions of \(V_j\) successively, starting at \(j=0\). On a relative-level \(b\) dilation rectangle these spaces have dimension at most \(C2^{D_a(j-b)_+}\). For \(j\le b\) their restrictions are just restrictions of \(G\).

Let \(h\) be smooth in the ambient chart and subtract its value at the starting rectangle center. For the resulting input, the conditional projection \(v_0=E_0h\) has scaled \(C^1\) norm at most \(C_F2^{-(\alpha-\theta)k_0}\|h\|_{C^{r+1}}\). For \(j\ge1\), the scaled \(C^1\) norm of \(v_j=E_jh\) on each occupied level-\((k_0+j)\) rectangle is at most
\[
                    C_F 2^{-(B_*-\theta)(k_0+j)}\|h\|_{C^{r+1}} .
\tag{V8}
\]
Indeed subtract the parent degree-\(r\) Taylor polynomial, killed by the difference. Its remainder is \(O(2^{-B_*(k_0+j)})\) uniformly, absorbing one parent step. Apply (V3) to the projections of this remainder on both levels, using the supremum of the remainder to control each conditional norm. The subtracted constant for \(v_0\) has no effect on any higher level.

Let \(H_j\) denote these bounds on the scaled \(C^1\) norms. When \(j\le b\), subtract a value of the representing smooth \(G\)-function of \(v_j\) at a point in the dilation rectangle. On that rectangle its variation is at most \(C2^{-\alpha(b-j)}H_j\). The dilation preserves the constant and uses at most \(\dim G\) initial basis coordinates for the remainder. Each output is therefore bounded by
\[
         C_F H_j\big(1+2^{2\theta(k_0+b)}2^{-\alpha(b-j)}\big)
              \le C_F' H_j 2^{2\theta(k_0+j)} .
\]
For \(j>b\) the triangular estimate and Cauchy–Schwarz instead give \(C_F H_j 2^{2\theta(k_0+b)}2^{D_a(j-b)}\). Combining these and summing the \(T_n\) coefficients bounded by \(C(1+\log(j+1))\) yields uniformly in \(n,s,A\)
\[
     |(Uh)(z)-h(\text{starting center})|
         \le C_F\,2^{-(\alpha-3\theta)k_0}\|h\|_{C^{r+1}} .
\tag{V9}
\]
Here \(B_*>D_a+3\theta\) controls the series for \(j\ge1\), and \(3\theta<\alpha\) controls \(j=0\). The center is a point in the ambient chart; it need not belong to the measurable stratum. This poses no problem for the ambient smooth heat kernel.

Choose \(k_0\) large separately for each piece, using (V9) and the fixed chart inverse on a compact closure. This supplies a common arbitrarily small row error on global smooth tests and bounds the probe outputs. There are only finitely many occupied starting rectangles per piece. Enumerate the countable collection and choose \(A\) on each by (V7) so the sum of their \(S_{d,1}\) sizes is finite. The direct sum on all lower-rank pieces is therefore in \(S_{d,1}\). On the open maximum-rank region use the original \(S_{d,q}\) construction for every \(q>1\) at once. Use one global smooth derivative order at least the larger of \(r+1\) and the order needed on those maximum-rank boxes. The mixed heat-kernel row estimate of Section 7 gives strict entrywise positivity on the entire countable union, including transitions across the pieces. All multiplier compressions are exact as direct sums on the partition modulo null sets.

This proves the claim. In particular the variable-rank conclusion uses the maximum visible differential rank, with no assertion that this equals the full dimension of the manifold. The additional proof relies on the finite-band jet property for the augmented local spaces and does not assert the same result for arbitrary smooth tuples with flat linear combinations.

### 4.5. A complete four-torus band where the irregular-set issue occurs

Let \(C\) be a closed nowhere-dense positive-length subset of the \(x\)-circle, for example a positive-measure Cantor set. There is a nonnegative smooth \(a(x)\) flat on \(C\), positive on the complementary intervals, and with derivative nonzero there except at their midpoints. On each interval \(I\) put the rescaled bump \(b(s)=\exp(-1/[s(1-s)])\) for \(0<s<1\), multiplied by \(e^{-1/|I|^2}\), and use zero elsewhere. The sum converges in every \(C^k\) by disjoint supports and the bound \(C_k e^{-1/|I|^2}|I|^{-k}\) on individual terms. In particular it is flat at every point of \(C\).

Set \(u=1+\epsilon a\) with a fixed small \(\epsilon>0\) and \(A=1+4u''/u\in[3/4,5/4]\). On the four-torus of period \(2\pi\) in \(x,y,z,w\), take inverse metric
\[
                      g^{-1}=\operatorname{diag}(4,A,4/A,4).
\]
Its determinant is constant, so probability volume is uniform and the positive Laplacian is \(-4\partial_x^2-A\partial_y^2-(4/A)\partial_z^2-4\partial_w^2\). Its **whole** spectral space through 1 is
\[
                  \operatorname{span}\{1,u(x)\cos y,u(x)\sin y\}.
\]
Indeed nonzero \(z,w\) frequencies cost at least \(16/5\), \(y\)-frequencies of magnitude at least 2 cost at least 3, and the first nonconstant eigenvalue of the \(x\)-only sector is 4. At \(y\)-frequency of magnitude one with the other two fiber frequencies zero, \(u\) has eigenvalue 1. The quadratic form relative to 1 on any such coefficient \(v\) is \(4\int u^2|(v/u)'|^2\,dx\) by integration by parts, proving simplicity in the \(x\)-variable and excluding smaller values.

The differential rank of the two centered probes is 2 when \(u'\ne0\), and 1 otherwise, since their \((x,y)\) Jacobian determinant is \(u u'\). The rank-one set has positive probability and empty interior. Merely taking countably many open constant-rank charts would omit that mass. The preceding construction attains \(S_{2,q}\) for every \(q>1\) in a single comparison for this complete band, including \(S_2\), while the open rank-two patch forbids both errors in \(S_{2,1}\). The ambient dimension is four. This example distinguishes the improved conclusion from both the original almost-everywhere rank hypothesis and the unconditional ambient upper bound.

An exact symbolic check of the two eigenfunction equations, the Jacobian determinant and the ground-state identity also passed. For real \(v\) the integrand difference in the latter identity is \(4(u'v^2/u)'\), explaining its zero integral under periodicity.
