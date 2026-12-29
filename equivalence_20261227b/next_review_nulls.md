# Review of the null-partition and moving-window obstructions

I find [NA](next_algebra.md) and [NP](next_placement.md) valid as stated. For the actual signed-phase application of NA, the partition loss can be strengthened from \(b^{-6}\) to **\(b^{-1}\)**, with the test range increasing from \(b\lesssim R^{1/6}\) to \(b\lesssim R\). I give the improved proof in Sections 2–4. It uses both signed phases, unlike the abstract single-shift lemma (NA3). Section 5 checks the geometric currents, packing and limit argument of NP.

## 1. Audit of the one-heat Vandermonde argument

Use \(h_y=J^*\delta_y\) in symmetric counting coordinates. On a column of smooth vectors the shift and heat apply entry by entry, commuting with scalar row mixing. Consequently \(T^k K T^{H-k}\) corresponds to \(A^{H-k} B A^k\), in exactly that order. The heat multiplier on the final smooth argument is
\[
                 e^{-Q(p-k\nu)}=\eta^{k^2}X(p)^k K(p).
\]
Expanding the first shift block, then the heat, then the last shift yields the three error types in (NA5). After multiplication by \(X^{-b-j}\), the third one reduces to \(\eta^{k^2}X^i K T^{k+l}\) since \(k=b+i+j\). There are only \(O(L^2)\) choices of the two remaining indices \((i,k+l)\), with \(H\le4L\). The first two families have the same bound using \((j,l)\) and \((j,k)\). The resulting error space does not depend on \(y\) or the recurrence coefficients.

For a block of size at most \(b\), the stabilized range and kernel at exponent \(b\) are complementary, and the stable restriction is invertible. The relevant powers all have exponent at least \(b\). On the stable ranges the arrays of the two powers used in (NA6) advance by an invertible map on the tensor of the two power algebras. Their dimensions multiply to at most \(|C||C'|\) by Cayley–Hamilton, including the inverse on nonzero stable ranges. There are at most \(\Delta |C|\) relevant \(C'\), so the total dimension is at most \(\Delta b^3\). The characteristic polynomial has a nonzero constant term. In the zero-dimensional case the constant polynomial one suffices. Multiplication by the two remaining nonnegative powers at fixed \(j\) gives exactly the same linear relation on (NA6) for every \(j\). Thus the coefficient \(c_0\) survives. Since
\[
       \eta^{(b+i+j)^2}
            =\eta^{(b+i)^2}\,\eta^{2bj+j^2}\,(\eta^{2i})^j ,
\]
the matrix is an invertible diagonal scaling of a Vandermonde matrix. The \(i=0\) term recovers \(K T^H h_y\) in the one common error space, even when the other recurrence coefficients vary with the block. This proves (NA3) with no normality assumption.

The passage from (NA7) to (NA10) is valid. The cut error \(P_{\cdot,S}\mathbf d_S^0\) vanishes except at the two endpoint layers. Injectivity on \(\mathcal N_S^\perp\) preserves the row-span dimension there by a scalar left inverse. The projections \(N_S,N_{\mathcal Q}\) are real symmetric because \(P\) is real, so the row vectors of their difference span precisely \(\mathcal N_S\ominus\mathcal N_{\mathcal Q}\). This avoids any conjugation ambiguity in the image under \(J^*M_g\). The heat restriction error uses only the inner boundary. Finally the KF independence test and the shell choice are independent of both the partition and the sign. The compact adjoint estimate uses only a finite exclusion of possible centers. The component and perturbation consequences follow by the stated rank inequalities, including the need to bound the sum of the restricted perturbation ranks.

## 2. Improved rank obstruction for actual signed-phase data

Write \(D_S=\operatorname{rank}\mathbf h_S\), \(e=e_1(S)\), and let \(g\) be any one signed basis phase. Use \(B=P_{SS}\). For a partition \(\mathcal Q\) into blocks of size at most \(b\), define
\[
          r_g(\mathcal Q)=
              \dim J^*M_g(\mathcal N_S\ominus\mathcal N_{\mathcal Q}).
\]
All the spaces here are in counting coordinates.

**Theorem NAL.** There is a constant \(c>0\) depending only on \(\Delta\) and the selected heat direction such that for every finite \(S\) and \(b\ge1\),
\[
                  r_g(\mathcal Q)\ge c\,D_S/b-(2+\Delta)e .
                                                               \tag{NR1}
\]
In particular on the critical balls of NA, simultaneously over all signs and all partitions, there are \(c_1,c_2>0\) such that
\[
    r(\mathcal Q)\ \ge\ r_g(\mathcal Q)\
                 \ge c_1 R^m/b
                 \qquad (1\le b\le c_2 R).                     \tag{NR2}
\]
The finite inequality requires both signs, the observed propagation identities and bounded degree. Compactness is used to obtain the KF lower count for the second inequality. In dimension four the growth factor is \(R^{13}\). Any partition of the selected column blocks with loss \(O(R^{12})\) must have a block of size \(\gtrsim R\).

The proof uses a block-unitary replacement and an exact polynomial inverse with a degree bound independent of the number of components in a block.

### 2.1. Polar replacement in the row-span rank

Write \(N=N_{\mathcal Q}\), \(\mathbf h=\mathbf h_S\) and \(M=M_g|_S\). Use
\[
                     A=(I-N) M (I-N).
\]
This acts on \(\mathbf h\) exactly as the matrix in (NA9), since \(N\mathbf h=0\). The same is true of its adjoint and the opposite sign. Put
\[
    \mathbf d_+=T\mathbf h-A\mathbf h,\qquad
    \mathbf d_-=T^{-1}\mathbf h-A^*\mathbf h,\qquad
    r=\operatorname{rk}\mathbf d_+ .
\]
The two defect ranks agree. Indeed the real structure of \(J\) and the real matrix \(N\) exchange these columns by conjugation of smooth functions. Thus (NA9) gives
\[
                  r\le r_g(\mathcal Q)+(1+\Delta)e.
\]
The identity
\[
                 (I-A^*A)\mathbf h=T\mathbf d_-+A^*\mathbf d_+
\]
has rank at most \(2r\) on the right. In each finite block extend the polar isometry of \(A\) to a unitary, obtaining a block unitary \(W\) with \(A=W|A|\). Then
\[
              W-A=W(I+|A|)^{-1}(I-A^*A).
\]
In particular, setting
\[
       \mathbf d=T\mathbf h-W\mathbf h,\qquad
       \mathbf f=K\mathbf h-B\mathbf h,
\]
one has \(\operatorname{rk}\mathbf d\le3r\), \(\operatorname{rk}\mathbf f\le e\). This argument controls the image on the row column, without requiring \(W-A\) itself to have small rank. We retain the original site basis, in which every row of \(B\) has at most \(\Delta\) entries.

### 2.2. Two recurrences of degree \(\Delta b\)

Increase \(\Delta\) to a positive integer if needed and take integer \(b\). Write \(L=\Delta b\). For each individual site \(y\) choose a monic scalar polynomial \(p_y(z)\) of degree \(L\), all roots on the unit circle, annihilating the blocks of \(W\) that meet the support of the **single row** \(B(y,\cdot)\). Take the product of the characteristic polynomials of these at most \(\Delta\) blocks and pad by powers of \(z-1\). Thus \(B(y,\cdot)p_y(W)=0\). No union over the block containing \(y\) has been taken.

Set \(\mathbf w=K\mathbf h\). For any \(\ell\ge0\),
\[
       T^\ell\mathbf w
          = B W^\ell\mathbf h
             +\sum_{a<\ell,\ a\ge0} B W^{\ell-1-a} T^a\mathbf d
             +T^\ell\mathbf f.
\]
Therefore \(p_y(T)w_y\) belongs to \(\sum_{a=0}^L T^a(D_1+D_2)\), where \(D_1,D_2\) are the spans of the entries of \(\mathbf d,\mathbf f\). This is the same space for all rows, even though \(p_y\) need not be constant on a block.

On unrestricted Fourier sequences put
\[
               Z=K T K^{-1},\qquad q=e^{-2Q(\nu)}\in(0,1).
\]
Since \(Z=e^{Q(\nu)}X^{-1}T\), one has \(Z T=q T Z\). Also \(Z\mathbf w=W\mathbf w+K\mathbf d\). Applying \(Z\) to the preceding recurrence gives
\[
     p_y(qT)(W\mathbf w)_y
             = Z p_y(T)w_y - p_y(qT) K d_y .
\]
For a block \(C\) let \(P_C(z)=\operatorname{diag}_{y\in C}p_y(z)\). Thus every entry of both columns
\[
              P_C(T)\mathbf w_C,\qquad
                   P_C(qT)W_C\mathbf w_C                       \tag{NR3}
\]
belongs to the common space
\[
       \sum_{a=0}^L T^a \mathcal E,\qquad
           \mathcal E=D_1+D_2+ZD_1+ZD_2+KD_1 .
\]
In particular \(\dim\mathcal E\le3\operatorname{rk}\mathbf d+
2\operatorname{rk}\mathbf f\). No bounded inverse heat is assumed on the Hilbert space.

## 3. A uniform matrix Bézout lemma

Let \(P(z)\) be a diagonal matrix with monic polynomials of the same degree \(L\ge1\), all roots on the unit circle. For a unitary \(W\) of the same size and \(0<q<1\), there are polynomial matrices \(U,V\) of degrees at most \(C_q L\) with
\[
                         U(z)P(z)+V(z)P(qz)W=I.                 \tag{NR4}
\]
The constant is independent of the matrix size and the roots. A scalar Bézout identity on each row alone would not suffice for (NR3), because \(W\) can mix rows having different \(p_y\).

**Proof.** Put \(r_0=\sqrt q\), \(x=r_0 z\) and
\[
            A_0(x)=r_0^L P(x/r_0),\qquad B_0(x)=P(r_0 x).
\]
The entries of \(A_0\) are monic with roots of modulus \(r_0\), and those of \(B_0\) have constant terms of modulus one and roots of modulus \(1/r_0\). Each matrix has sum of coefficient operator norms at most \((1+r_0)^L\) by the binomial bounds on its diagonal coefficients.

Take \(s=(1+r_0)/2\) and an integer \(M\ge L\) to be chosen. On row polynomials \(f(x)=\sum_{j=0}^{2M} f_j x^j\), use the coefficient norm \(\|f\|=\sum_j\|f_j\|_2\). Write \(f=f_{\rm lo}+f_{\rm hi}\), splitting at degrees \(\le M\) and \(>M\). Form the two row polynomials
\[
      u=[f_{\rm hi} A_0^{-1}]_{\ge0},\qquad
      v=[f_{\rm lo} W^* B_0^{-1}]_{\le 2M-L}.
\]
The first expansion is Laurent at infinity and the second is Taylor at zero. Both polynomials have degree at most \(2M-L\).

The omitted negative tail in the first expression has coefficient norm at most
\[
      \frac{s^{M+2}}{(1-s)(s-r_0)^L}\|f\|.
\]
In fact on \(|x|=s\) the untruncated row has norm at most \(s^{M+1}(s-r_0)^{-L}\|f\|\), and the coefficient at \(-j\), \(j\ge1\), gains a factor \(s^j\) by the circle integral. For the second expansion, on \(|x|=1/s\) the row has norm at most \(s^{-M}(1-r_0/s)^{-L}\|f\|\), using unitarity of \(W\). Summing the omitted coefficients of degrees \(j\ge 2M-L+1\) gives the bound
\[
      \frac{s^{M+1}}{(1-s)(s-r_0)^L}\|f\|.
\]
Both estimates are valid in the indicated vector norm by the vector-valued coefficient integrals, or componentwise duality with unit vectors.

Multiplying the two omitted tails by \(A_0\) and \(B_0 W\) respectively, and taking the coefficient norm on the unit circle, yields
\[
     \|u A_0+v B_0 W-f\|
           \le \frac{2s^{M+1}}{1-s}
                 \left(\frac{1+r_0}{s-r_0}\right)^L \|f\| .
\]
The untruncated Laurent products equal \(f_{\rm hi}\) and \(f_{\rm lo}\). Take \(M=\lceil C'_q L\rceil\) with the displayed factor strictly below one for all \(L\ge1\). The linear map \(f\mapsto u A_0+v B_0W\) on the finite-dimensional row polynomial space of degree at most \(2M\) is then injective and hence onto. Apply surjectivity to each constant coordinate row, and put the resulting \(u,v\) in matrices. Substituting \(x=r_0 z\) and absorbing \(r_0^L\) into the first matrix proves (NR4). \(\square\)

## 4. Completing the improved bound

Apply (NR4) to each block of (NR3), substituting \(T\) in the polynomial identities. Even though all the coefficients may vary by block, every \(w_y\) belongs to
\[
                   \sum_{a=0}^{L+\lceil C_q L\rceil} T^a\mathcal E .
\]
Taking ranks and using injectivity of \(K\) gives
\[
           D_S=\operatorname{rk}\mathbf w
               \le C'_q L(3\operatorname{rk}\mathbf d+
                                           2\operatorname{rk}\mathbf f)
               \le C''_q\Delta b\, (r+e).
\]
The preceding estimate on \(r\) gives (NR1). For real \(b\ge1\) take its integer part. The common KF ball with \(D_S\gtrsim R^m,\ e=O(R^{m-1})\) gives (NR2) on taking \(c_2\) small enough, uniformly over the finitely many signed probes. This proves NAL. \(\square\)

In particular at least \(c_1 R^m/b\) vertices belong to components larger than \(b\) in the nonzero-entry graph of the orthogonal null projection, for every \(1\le b\le c_2 R\), by splitting precisely those components as in NA. This conclusion concerns decompositions of the actual column dependencies. It does not contradict the presence of many disjointly supported exact kernel vectors.

## 5. Independent checks of the moving-window placement proof

### 5.1. Adjoint signs and layer recovery

Write the forward label product as \(A_j=s_{\nu_j}\cdots s_{\nu_1}\) and the backward product as \(B_j=s_{-\nu_{j-1}}^{-1}\cdots s_{-\nu_0}^{-1}\). These are the inverse permutations for the two \(C_j^\pm\) acting before packet restriction. The weights in \(L_\nu\) may vary since all are nonzero and the inverses are used on exactly the matching action. With the row convention in NP, the incoming sum from layer \(j\) at \(z\) is
\[
         \pi_z\big((P D_{-\nu_j}W_j)(z)\big)^*
                       D_{\nu_{j+1}}(z)V_{j+1}(z).
\]
This equals the outgoing charge at layer \(j+1\) because \(D_{-\nu_{j+1}}=\overline{D_{\nu_{j+1}}}\) and the two recurrences hold. At zero the current divergence is a positive weighted Gram matrix. This verifies the signs even for complex Hermitian couplings and loops.

For a fixed initial packet the divergence of any set avoiding all sinks sums to the initial Gram matrices on that set, whose rank bounds the number of independent starts there. Each nonzero crossing edge contributes rank at most one, in either traversal direction. Including unit edges from a formal source for the starts gives the necessary cut inequality even when a cut omits some starts. Integral flow on the finite undirected network supplies edge-disjoint paths, and truncation at first contact with a sink retains this property. Exterior vertices are sinks regardless of their charges. A zero-charge terminal vertex has zero divergence, so it need not be designated as a sink. This argument uses the finite support of the packets on each tested finite graph region and is valid over the stated scalar ultrapowers by positivity of finite weighted Gram matrices.

Since \(s_{-\nu}^{-1}=(-1,\nu,0)\), the backward increment through layer \(j\) has horizontal coordinates \((-j,\sum_{k=1}^{j-1}\nu_k)\). The forward increment at \(j+1\) has \((j+1,\sum_{k=1}^{j+1}\nu_k)\). Their clock difference is precisely \(2j+1+\alpha\cdot(\nu_j+\nu_{j+1})\), up to the width-one initial bin. This remains true when a path traverses the edge opposite to chronology, provided the marks are read in chronological order. After the two clock intervals and the two letters are fixed the possible \(j\)'s occupy an interval of uniformly bounded length, irrespective of the size of \(\alpha\). For each such \(j\) the earlier mark is in \(B_jD\), a common bounded scaled translate of the chosen packet partition. Pulling back the \(K\) covering balls and counting the shifted bins therefore bounds the number of possible \(D\)'s. In the unshifted initial case the bound does not depend on the original projected positions, because the distortion under left translation in the right-invariant metric depends on the translating element and the displacement, not on the base point.

### 5.2. Terminal count and the common partition

For the word ending in an idle and having angular sum zero, the forward central coordinate is \(\sum_{k=1}^N k\nu_k\). The backward central coordinate is \(-\sum_{k=0}^{N-1} k\nu_k\). Thus the two terminal displacements are inverses. In a fixed bounded region the central-coordinate variation inside a scaled ball of radius \(\zeta_i\) is \(O(\zeta_i)\) by the group law. The starting projected cell contributes \(O(\sqrt{\gamma_i})\) after a bounded common translate. Neither terminal displacement has angular part, so left multiplication introduces no further mixed central term. Fixing the two covering balls therefore determines \(2a\ell_i(e_j)/R^2\) up to \(O(\delta_i)\). The clock difference confines \(N\) to boundedly many possibilities. This gives \(O(1+R^2\delta_i)\) possible terminal words at a site, with only boundedly many packet and incident-edge choices for each word. The list of candidate words is common to all starts. Since \(\delta_i\ge R^{-2}\) and \(t\asymp R\delta_i^{1/4}\),
\[
       R^{m+1}(1+R^2\delta_i)/t^3
         \lesssim R^m\delta_i^{1/4}=o(R^m).
\]
Thus the exceptional endings can indeed be discarded simultaneously by averaging. Any surviving path must reach the exterior, even if it changes its chronological direction many times. A first segment of length \(\lfloor rR\rfloor\) stays in the required fixed graph enlargement.

The vacant annulus in §4 of NP is needed for the rank count. The forbidden radial intervals have total length at most \(8KB\theta_*r+o(1)<Br\), so the common unshifted test domains exist. A word of length at most \(\lfloor\theta_* rR\rfloor\) cannot move a projected mark by more than \(B\theta_*r\) in scaled distance. Hence the fixed test domain retains exactly the translate of the original nonempty cut portion. The conflict-free selection kills contributions from other selected rows on this domain. The lexicographic order is left invariant by the specified product law, and distinct group products give distinct leading labels of a translated finite vector. This proves the stated independent count even if different words carry unrelated nonzero scalar factors. Projecting the row equations onto the union of **these same domains**, including every clock bin there, expresses the resulting independent vectors in a single packet list to which the escape estimate applies. For an unshifted partition the visit bound is uniform. Dependence of the negligible terminal-count constants on the fixed bounded test region causes no loss after taking the limit.

### 5.3. Limits, the two path families and the commutator

The nested graph-ball extraction and slow enlargement in §2 avoid identifying a physical Euclidean ball with a graph ball. Fixed rescalings and recenterings can be made at approximating occupied pairs, using the common limit of all fixed graph enlargements. Right translation of formal labels preserves the left label increments. Any associated permutation weights may change, which the assumptions allow. In diagonal changes of scale one keeps the new scale denominators diverging and the scaled covering radii tending to zero. Equivalently the latter radii may first be controlled on bounded product regions growing sufficiently slowly.

The upper Hausdorff estimate follows by the physical-to-projected covering proved with the rank count. For the lower one the retained visits have mass \(\gtrsim r^{m+1}\) after scaling by \(R^{-(m+1)}\), with a uniformly bounded physical density in the limit by the visit multiplicity and site packing. The common graph-enlargement limits place that mass on the limiting relation. Projecting a product ball to its physical ball now gives its required mass upper bound and hence the Hausdorff lower bound. The path occupation bound is justified in the same way using one step of interpolation of size \(O(1/R)\). The constant projected coordinate stays within \(o(1)\) of an occupied mark. The factor estimate (NP7) follows by covering the \(W\) factor above each base ball at that base ball's radius.

At a density point of a positive-measure compact subset, the two ball estimates imply that every nearby point of the limiting relation is at \(o(r)\) distance from the subset on the scale \(r\). Otherwise one could place a ball of radius comparable to \(r\) in its complement inside a fixed multiple of the density ball. This justifies transferring approximate translation invariance to every point of a blow-up in (NP8). For each fixed velocity tolerance choose a density point first, blow up, and only afterwards let the tolerance tend to zero. Uniform physical speed gives a converging subsequence of the additional velocities. Existing invariance under \(W\) persists at both passages. Thus maximality of its dimension forces constancy of the projected escape paths, giving (NP9).

For transport by one letter, exterior expansion of the independent list selects a neighboring packet for each entry while retaining independence. The translated partitions have uniformly bounded scaled translating elements over the tested unit-time interval. The estimate (NP9) for list limits therefore applies to every fixed-time marginal of any subsequential path limit, using discrete times within \(1/R\) of the specified time. It requires no simultaneous measurable selection of the auxiliary escape paths. All marginal measures are dominated by a common finite multiple of \(\sigma'\) on a fixed compact region. This is what allows weak convergence to the initial measure to give convergence on Borel sets by \(L^1\) approximation, as used in (NP10).

For the final two horizontal motions, composing the three forward segments changes the central coordinate by a difference of magnitude \(|\lambda-\lambda'|r^2|\ell_\infty\nu|\) between the different choices, with identical final horizontal components. The intermediate \(o(r)\) returns do not alter this order in the Carnot distance because a translation of size \(O(r)\) sends an error of size \(t\) to \(O(t+\sqrt{rt})\). The physical endpoints all lie within \(2\tau_*r+o(r)\) of the same target. Choosing the tolerance after fixing the covering constants gives the claimed \(M+1\) contradiction.

### 5.4. Scope of the placement consequence

The map \((b,v,T)\mapsto(b,v,bv-T)\) reverses the group product and sends the raw right increment \((1,\nu,0)\) to \(s_\nu\). For [EV](end_volume.md) the decompositions and the recorded adjoint contributions in its internal equations are identities on the formal packet states at each fixed raw slot. The weights of (EV4) never vanish. The principal multiplier is scalar on its own row and the signed channels combine into conjugate multiplier pairs. A radius-\(L\) ball in the internal graph starting at a principal channel has all required equations in its interior since edges change depth by one. These observations justify the stated application to independent placements of the formal subsystem. They do not imply such a formal lifting for arbitrary evaluated Fourier equations. Accordingly NP obstructs the specified bounded-clock, small-window construction class in fourteen dimensions without proving an unrestricted lower bound of fifteen.
