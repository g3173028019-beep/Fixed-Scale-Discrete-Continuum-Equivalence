# Independent verification of the variable-rank sharpening

26 December 2026

## 1. Verdict and exact scope

I find the [variable-rank proof in Section 4 of the independent review](atomic_endpoint_review.md) correct. No substantive repair is required. In particular the lower-rank pieces do admit a joint **\(S_{d,1}\)** estimate when \(d\) is the maximum rank of the observed map. The maximum-rank open set still requires \(S_{d,q}\), \(q>1\), in the upper construction. Its trace obstruction is unaffected by what happens on the other pieces. This resolves the variable-rank qualification at the end of [the earlier endpoint note](audit_compact_endpoint.md).

The assumptions needed for the conclusion are worth spelling out. Take a smooth closed connected manifold, probability volume, a fixed positive heat time, and a unital real subspace of a finite Laplace band with at least one nonconstant member. Use a basis \(1,f_1,\ldots,f_b\) independent modulo the constant on the nonconstant part. If the observation protocol includes a restricted transition on this subspace it must be invariant. Identifying the complete retained space requires an entire cutoff. The smooth finite-band assumption supplies the finite-jet independence needed at the points of the lower-rank sets. The proof has no general conclusion for arbitrary smooth tuples with flat linear combinations.

For the invariant observation protocol with strictly positive gaps, unrestricted lengths and bounded competing probes, the maximum differential rank is the infimum of the exponents \(p\ge1\) for which a matching reversible countable model has all the forced observable multiplier errors in \(S_p\). The infimum is attained for \(d>1\), and fails at \(d=1\). One model attains all \(S_{d,q}\) for \(q>1\) simultaneously. The obstruction to joint \(S_{d,1}\) already comes from a regular \(d\)-coordinate patch. The comparison is at one fixed step with exact compressions. Neither the site dimensions nor local hopping rules follow from these estimates.

Below I give a separate verification using a polynomial loss in the pruning estimate. It implies the displayed exponential-loss version in the reviewed proof and makes the dependencies on the starting scale and the column shift explicit.

## 2. Flat transverse derivatives, charts and nested rectangles

Fix \(1\le a<d\). Near a rank-\(a\) point choose \(a\) independent probes as coordinates \(z\) and complete by \(y\). On the rank-\(a\) set in this chart all functions \(\partial_{y_j} f_i\) vanish. If a smooth function vanishes on a measurable set, its entire jet vanishes at almost every point of that set. Indeed at any density point in the set a first nonzero Taylor term of degree \(l\) is bounded away from zero after normalizing by radius to the power \(l\) on a cone of positive angular measure. The remainder is uniformly smaller there on sufficiently small balls, contradicting density. Apply this to the finite set of first transverse derivatives. Every derivative with at least one transverse index then vanishes at the retained points, including mixed derivatives of arbitrary order.

The coordinate changes used for finite jets can be performed separately in each coordinate. They preserve this vanishing because no \(z\)-coordinate depends on \(y\). One uses local coordinates centered at the chosen point in the jet argument. The augmented space \(G\) of ambient functions contains the probes, the unit and all polynomials of coordinatewise degree at most \(r\). The [finite-jet device in Section 8](audit_compact_endpoint.md) gives, after shrinking the chart, a fixed \(J\), a coefficient norm \(|u|_G\) and
\[
        \sum_{|\nu|\le J} |\partial^\nu u(x)|\ge c |u|_G
        \qquad (u\in G)
\]
throughout the compact chart closure. It suffices that the nonconstant probe jets modulo constants are independent to some finite order at the center. Spectral isolation by polynomials in the Laplacian and strong unique continuation give this property for the stated finite-band class. No unique continuation property is required of arbitrary polynomial combinations of the original probes.

The critical set of any nonconstant direction has zero measure by the same finite-order argument applied to its derivatives. Thus rank zero is negligible. For a countable chart cover of the positive-rank strata one may discard the exceptional nondensity points in each chart before assigning overlaps. Subsequent measurable restrictions do not destroy the vanishing already proved at the retained points.

Choose an integer \(L>m\), \(\alpha=1/L\), and dyadic side lengths \(2^{-k}\) in the \(a\) active variables and \(2^{-\lfloor\alpha k\rfloor}\) in the others. Let
\[
     D_a=a+\alpha(m-a),\qquad B_*=\alpha(r+1)>2m+6.
\]
The relative number of descendants after \(t\) levels is at most \(2^{m-a}2^{D_a t}\). The largest relative side is at most \(2\cdot 2^{-\alpha t}\). These facts follow by subtracting the two integer parts, so the constants do not depend on the starting level.

On an occupied rectangle \(Q\) take a retained density point \(x_Q\). Every scaled derivative of positive order including an active variable has a factor \(2^{-k}\). For derivatives using only transverse variables, Taylor's theorem at \(x_Q\) to order \(L-1\) gives supremum bounded by a fixed multiple of \(\operatorname{diam}(Q)^L\le C2^{-k}\), since all Taylor terms vanish. This uses the smooth ambient chart even across the gaps of the measurable set. Integrating the scaled first derivatives on the convex rectangle yields
\[
       \|f_i-f_i(x_Q)\|_{C^{r+1}(\text{scaled }Q)}\le C2^{-k}.
\]
This proves (V1) and does not assume that the rank-\(a\) stratum has interior.

## 3. Pruning and a polynomial conditional norm bound

The following argument applies to the measurable portion \(E\) of any one chart. All volume fractions in the pruning are Lebesgue fractions in the unit coordinate cube. Ambient volume density is comparable to Lebesgue measure there.

Let \(b_k>0\) have finite sum. For any positive residual \(R\subset E\) take \(c>0\) so that \(c\sum_k b_k<|R|/2\). The level-\(k\) operation \(T_k\) keeps exactly the intersections with cells whose present volume fraction is at least \(c b_k\). It is monotone for inclusion of its input. The finite-depth outputs
\[
                      R_N=T_0T_1\cdots T_N R
\]
with the rightmost operator acting first form a decreasing sequence, since \(T_{N+1}R\subset R\) and all earlier operators are monotone. The loss at each \(k\) is at most \(c b_k\) by disjointness of the level cells. Thus \(F=\bigcap_N R_N\) retains at least half of \(R\). If \(|F\cap Q|>0\) for a level-\(k\) cell, for every \(N\ge k\) this cell must have passed the level test and none of its ancestors can have deleted it. Its final fraction at depth \(N\) is at least \(c b_k\), and so is its fraction in \(F\). Repeating on \(R\setminus F\) exhausts the residual up to a null set by geometric decrease. One can use half-open cells throughout. There is no need to assert convergence of an order-independent infinite deletion process.

The reviewed proof takes \(b_k=2^{-\eta k}\). An alternative is \(b_k=(1+k)^{-2}\), which I use below. It gives a polynomial loss even when the stratum has holes at all scales.

Let \(P\) be of coordinatewise degree at most \(J_0\), and \(S\) a measurable subset of the unit cube with relative volume \(\sigma>0\). Write \(\nu_S\) for the conditional probability from an ambient density with fixed upper and lower bounds. Chebyshev gives a subset of relative volume at least \(c_1\sigma\) on which \(|P|\le\sqrt2\|P\|_{L^2(\nu_S)}\). A subset of an interval of length fraction \(u\) contains \(J_0+1\) points with pair separations at least \(u/(3(J_0+1))\), by successively deleting intervals around the points chosen. Lagrange interpolation gives a supremum factor \(C u^{-J_0}\). For a subset of volume \(u\) in an \(m\)-cube, a set of base points of measure at least \(u/2\) has final-coordinate sections of length at least \(u/2\), by integration. Apply the one-dimensional interpolation on those sections and then induct on the base at every fixed last coordinate. This proves
\[
       \|P\|_{C^{r+1}}\le C \sigma^{-mJ_0}\|P\|_{L^2(\nu_S)}
\]
using finite-dimensional norm equivalence for the derivatives. The conditioning on \(S\), not the ambient mass of the cell, is essential.

Choose \(J_0\ge\max(J,r+1)\) with \(\alpha(J_0+1)>J\). Put \(W_k=(1+k)^{2mJ_0}\). The scaled degree-\(J_0\) Taylor polynomial of \(u\in G\) at the center of \(Q\) has coefficient norm at least \(c2^{-Jk}|u|_G\) since the shortest side is \(2^{-k}\). Its scaled \(C^{r+1}\) remainder is \(O(2^{-\alpha(J_0+1)k}|u|_G)\). For a derivative of order \(v\le r+1\) this uses \(v\) powers of the largest side from scaling and another \(J_0+1-v\) from the Taylor remainder. By the pruning bound the polynomial estimate costs at most \(C_F W_k\). This cost times the remainder is \(o(2^{-Jk})|u|_G\), and can be absorbed in the coefficient lower bound. Thus
\[
       \|u\|_{C^{r+1}(\text{scaled }Q)}
          \le C_F W_k\|u\|_{L^2(\mu\mid F\cap Q)}
             \qquad(u\in G).
 \tag{A}
\]
For the finitely many earlier occupied cells, a nonzero \(u\in G\) cannot vanish on a positive-volume set, by the density-point argument and the jet bound. Their conditional Gram matrices are therefore positive definite. Increasing \(C_F\) proves (A) for every occupied cell. Since \(W_k\le C_\theta 2^{\theta k}\) for every \(\theta>0\), this proves the needed (V3). The constants depend on the pruned piece, which is permitted. The estimate is fixed **before** choosing the starting level \(k_0\).

## 4. Compensated matrices and arbitrary conditional variances

Restrict next to one occupied starting rectangle \(Q_0\) at level \(k_0\) with the actual probability conditioned on \(F\cap Q_0\). The spaces \(V_j\) use independent choices of \(G\) on the occupied descendants at level \(k_0+j\). They are nested, have dimension at most \(C 2^{D_a j}\), and have dense union since piecewise constants on shrinking rectangles approximate restrictions of continuous functions. Denote their projections by \(\Pi_j\) and their consecutive orthogonal differences by \(E_j\). These projections act separately within each cell at the relevant level, computed in the actual conditional probability. No product density is used.

For \(u\in E_j L^2\), apply (A) on each level-\((k_0+j)\) cell \(Q\) and subtract the local constant \(f_i(x_Q)\) from the multiplier. The constant times \(u\) on each cell belongs to \(V_j\) and contributes nothing in \(E_n\), \(n>j\). The residual product has scaled \(C^{r+1}\) norm at most
\[
       C_F 2^{-(k_0+j)} W_{k_0+j}\|u\|_{L^2(\mu\mid F\cap Q)} .
\]
Approximation on the level-\((k_0+n-1)\) descendants by degree-\(r\) Taylor polynomials costs an additional factor at most \(C2^{-B_*(n-j)}\), with the single parent level and floor rounding absorbed into \(C\). These polynomials belong to \(G\) also after translating or scaling the coordinates. The supremum error on each descendant is controlled by the **parent** conditional norm. Summing its square with descendant masses recovers the parent mass exactly. Summing parents and applying \(E_n\) gives
\[
       \|E_n M_{f_i}E_j\|
          \le C_F 2^{-(k_0+j)}W_{k_0+j}2^{-B_*(n-j)} .
 \tag{B}
\]
This is the polynomial-loss form of (V4). In particular, no uniform lower bound on individual child-to-parent mass ratios is needed.

Use the weights \(u_k(n),t_{n,k},w_n',\beta_s\) and the correction of [Sections 2–3 of the endpoint note](audit_compact_endpoint.md). For \(s\le n\) put \(j=n-s\), \(b=\max(0,j-1)\). Write \(B\) for one dilation rectangle at relative level \(b\), and \(k_B=k_0+b\). For \(s>n\) there is no correction and \(b=n\). For a real linear combination \(f\) of the probes let \(\bar f_B,\sigma_B(f)\) denote its conditional mean and standard deviation. The centered uncorrected compression has norm at most \(C_F W_{k_B}\sigma_B(f)\) by (A). In the correcting off-diagonal block, \(E_j u\) is a piece of \(G\) on each immediate child of \(B\) or on \(B\) itself. The multiplier \(f-\bar f_B\) has its scaled \(C^{r+1}\) norm bounded first on \(B\) by \(C_F W_{k_B}\sigma_B(f)\), consequently also on each child in its smaller scaled coordinates. The input produces a second factor \(W_{k_B+1}\le C W_{k_B}\) by (A). The descendant Taylor argument now gives
\[
          \|E_n M_f E_j|_B\|
             \le C_F W_{k_B}^2\sigma_B(f)2^{-B_*s}.
\]
The scalar part of the multiplier drops out, and the transpose has the same norm. Multiplying by the coefficient bounded by \(C(1+s)^4 8^s\) still leaves a uniform constant because \(B_*>3\). This verifies the key directional estimate
\[
       \|B_{f,n,s}|_B-\bar f_B I\|
                   \le C_F W_{k_B}^2\sigma_B(f).
 \tag{C}
\]

The potentially small conditional eigenvalues of the covariance matrix cause no further factor. Linear independence of \(1,f_1,\ldots,f_b\) on each occupied conditional space follows from (A), so the conditional covariance of the nonconstant basis is invertible. Apply (C) to *each* normalized linear combination, including those whose coefficients are arbitrarily large. The estimate depends only on its resulting standard deviation one.

For \(j\ge1\) the initial vectors \(1,f_i\), cut off to \(B\), belong to \(V_{j-1}\). Both correcting blocks kill them. For \(j=0\) the correction vanishes on 1 and adds a multiple of \(E_n(f_i f_l)\) to the column on \(f_l\), symmetric in \(i,l\). This is precisely the required symmetry, even if the product is outside \(V_0\). The same identities hold after the affine change to centered whitened coordinates.

In the [simultaneous finite dilation](audit.md), for a matrix bound \(C_0\ge1\) and fixed number of probes the two right inverses cost \(O(C_0)\), independent of the remaining matrix dimension. Choose the large radius \(R=C_1 C_0\) with sufficiently large fixed \(C_1\). The sign probabilities are comparable to \(R^{-2}\), since the unsigned masses are of that order and the sign differences are \(O(C_0/R^3)\). The covariance correction from the conditional means is \(O(C_0^2/R^2)\), so its complement is at least \(I/2\). The remaining covariance matrices have norm \(O(R^2)\), and each triangular row has Euclidean norm \(O(R)\). Consequently the coordinate at index \(l\) is bounded by \(C C_0\sqrt{l+1}\). This verifies the linear dependence used in the review. With (C), take \(C_0=C_F W_{k_B}^2\). Undoing the whitening costs at most the original conditional standard deviation in the selected coordinate times a fixed multiple of \(C_0\). By (V1) this is bounded by
\[
                     C_F W_{k_B}^2 2^{-k_B}.
 \tag{D}
\]
In particular the unnormalized corrected matrices and probe values remain uniformly bounded over all levels. Cauchy–Schwarz with \(\sum_n w_n' T_n^2=I\) justifies extension of the exact compensation forms from finite block vectors to the whole space, even though \(T_n\) alone need not be uniformly bounded.

## 5. Singular values and summability on the lower-rank union

Subtract the unnormalized local means on both sides of the finite isometry. Equation (D), \(b\ge n-s-1\), and \(W_{k_B}\le W_{k_0+n}\) give on \(V_n\)
\[
   \|M_{g_i} S_{n,s}-S_{n,s}\Pi_n M_{f_i}\Pi_n\|
      \le C_F W_{k_0+n}^2 2^{-(k_0+n)}2^s.
\]
To pass to the full error on input level \(j\), the square of the first term is bounded by
\[
    C_F\sum_{s\ge1}\beta_s4^s
        \sum_{n\ge j} W_{k_0+n}^4 4^{-(k_0+n)}u_j(n)^2
      \le C'_F\frac{W_{k_0+j}^4 4^{-(k_0+j)}}{(j+A)^2}.
\]
The first sum is finite. In the second, \(u_j(j+t)\le C(1+t)/(j+A)\), and \(W_{k+t}/W_k\le(1+t)^{2mJ_0}\). The resulting polynomial times \(4^{-t}\) is summable independently of \(A,j,k_0\).

For the commutator term use orthogonality of the output levels and
\[
       \sum_l\|u_l-u_j\|_2^2\|E_l M_{f_i}E_j\|^2 .
\]
For \(l<j\) transposing (B) costs at most \(2^{j-l}\) relative to the prefactor at \(j\), since \(W_{k_0+l}\le W_{k_0+j}\). For \(l>j\) there is no such loss. The remaining exponential \(2^{-(B_*-1)|l-j|}\) absorbs the polynomial in the column-difference bound \(C(1+|l-j|)^2/(j+A)\). Thus this term is bounded by the preceding estimate as well. Summing the input levels by the same polynomial-geometric estimate gives
\[
        \|L_i(I-\Pi_{k-1})\|
             \le C_F\frac{W_{k_0+k}^2 2^{-(k_0+k)}}{k+A}.
 \tag{E}
\]
If a monotonically decreasing threshold is desired for the first few \(k\), replace the displayed bound by its supremum over later levels. The polynomial-geometric comparison bounds that supremum by a fixed multiple of the current expression. Alternatively use any small \(\theta>0\) to majorize \(W_{k_0+k}^2\) by \(C_\theta 2^{2\theta(k_0+k)}\), exactly (V6).

For every fixed \(p>D_a\), counting approximation ranks \(\dim V_k\le C 2^{D_a k}\) in (E) yields
\[
      [L_i]_{p,1}\le C_{F,p}\,2^{-k_0}
          \sum_{k\ge0}
         \frac{W_{k_0+k}^2 2^{-(1-D_a/p)k}}{k+A}.
 \tag{F}
\]
With \(k_0\) fixed this is finite and arbitrarily small for large \(A\). In particular \(D_a<d\), so the direct sum of lower-rank pieces can be put in \(S_{d,1}\) by summing their prescribed sizes. This uses ordinary subadditivity of \(N(t)^{1/d}\) for the sum of counting functions, or the Lorentz ideal triangle inequality. The choices of \(A\) do not affect the smooth row estimates below.

A small extra consequence is available. Given any \(p\) strictly between \(d-1\) and \(d\) for \(d\ge2\), one may choose \(L\) larger so \(D_a<p\) for all the lower-rank strata, then \(r\) sufficiently large. The whole lower-rank contribution then lies in \(S_{p,1}\). This stronger conclusion concerns the singular strata only. The rank-\(d\) patch still excludes joint \(S_{d,1}\) for the total errors.

## 6. The row estimate and strict positivity

Here the main possible problem is the increasing support bound \(C_F W_{k_0+b}^2\) on the normalized finite dilation at relative level \(b\). Estimating the entire coarse input with that factor would give no useful row bound. The exact constant column removes that problem.

Let \(h\) be smooth on the ambient chart, subtract \(h(c_0)\) at the center of the initial rectangle and put \(v_j=E_j(h-h(c_0))\). On each occupied level-\((k_0+j)\) cell write \(H_j\) for a common bound on the scaled \(C^1\) norm of its smooth \(G\) representative. One can take
\[
     H_0=C_F W_{k_0}2^{-\alpha k_0}\|h\|_{C^{r+1}},\qquad
     H_j=C_F W_{k_0+j} 2^{-B_*(k_0+j)}
                            \|h\|_{C^{r+1}}\quad(j\ge1).
 \tag{G}
\]
For the first bound use the diameter of the initial rectangle, contraction of the conditional orthogonal projection, and (A). For \(j>0\), subtract on every parent the ambient Taylor polynomial of \(h\) of degree \(r\), killed by \(\Pi_j-\Pi_{j-1}\). The remainder is uniformly bounded by \(C2^{-B_*(k_0+j)}\|h\|_{C^{r+1}}\), absorbing one parent step. Project this remainder on the parent and on the child separately. Each conditional \(L^2\) input is bounded by that same supremum. Apply (A) separately to the two outputs and then restrict the parent representative to the child. No division by the relative mass of the child occurs. This proves (G) despite arbitrary geometry of the measured subset.

The local orthonormal basis used in the dilation is ordered first by 1 and the whitened probes, then by adjoining the restrictions of the spaces \(V_j\) successively. On a relative-level \(b\) box the first such restricted spaces through \(j\le b\) all coincide with the restriction of \(G\). For \(j>b\) the dimension is at most \(C2^{D_a(j-b)}\). This is a bound on the dimension of a span. Orthogonality of the original differences need not persist on restriction.

If \(j\le b\), subtract from \(v_j\) a value of its representative inside the dilation box. On that box the residual has conditional norm at most \(C 2^{-\alpha(b-j)}H_j\) by the scaled derivative bound and the relative diameter. The removed constant is preserved exactly and has size at most \(H_j\). The local triangular estimate therefore bounds each output row on \(v_j\) by
\[
     C_F H_j\big(1+W_{k_0+b}^2 2^{-\alpha(b-j)}\big)
          \le C'_F H_j W_{k_0+j}^2.
\]
Indeed \(W_{k_0+b}/W_{k_0+j}\le(1+b-j)^{2mJ_0}\) and the exponential dominates every fixed power. For \(j>b\), use Cauchy–Schwarz over at most \(C2^{D_a(j-b)}\) initial coordinates with triangular bound \(C_F W_{k_0+b}^2\sqrt{l+1}\). This yields \(C_F H_j W_{k_0+j}^2 2^{D_a j}\). These arguments use conditional norms on the dilation box even when it contains an arbitrarily small fraction of the starting volume.

Summing against the weights \(t_{n,j}\le C(1+\log(j+1))\), the bound \(B_*>D_a\) gives
\[
     |\lambda_z(h)-h(c_0)|
          \le C_F W_{k_0}^3 2^{-\alpha k_0}\|h\|_{C^{r+1}},
 \tag{H}
\]
uniformly over atoms \(z\), truncation and gap labels \(n,s\), all starting rectangles of the same level in the piece and all shifts \(A\ge1\). Bounding \(W^3\) by \(C_\theta2^{3\theta k_0}\) gives (V9). The center need not be a point of the measurable piece. It is an ambient chart point where smooth global tests and the heat kernel are defined.

For clarity the choice order is as follows.

1. Choose \(L,r\) and the derivative order needed for the global smooth heat kernel, large enough also for the maximum-rank boxes. This order is independent of the jet degree used for the polynomial norm comparison on each chart.
2. Use the jet charts, pruning and (A) to obtain fixed constants for each piece. These can be arbitrarily large from piece to piece.
3. Given a common \(\epsilon>0\), choose \(k_0\) separately for each piece so the right-hand factor of (H), including the coordinate-change constant, is bounded by \(\epsilon\) on global smooth tests of unit norm. There are finitely many occupied starting rectangles on each piece. This choice works regardless of \(A\). It also bounds all the atomic probe values uniformly.
4. Choose \(A\) separately on the resulting countable collection to make the bounds (F) summable. On the maximum-rank region make the analogous simultaneous choices from [the endpoint proof, Sections 6–7](audit_compact_endpoint.md).

The total operator \(U\) is the direct sum of the isometries, weighting both input and output copies by the same actual mass of each partition element. Each row separately is a continuous functional on \(L^2\), although the norms of these functionals need not be uniformly bounded. This suffices for differentiation of \(\lambda_z^x k_\tau(x,y)\) in the untouched variable. The **uniform smooth** row estimate then gives for the assembled kernel
\[
       \left|\frac{(UKU^*)_{zz'}}{w_{z'}}-k_\tau(c_z,c_{z'})\right|
          \le (2\epsilon+\epsilon^2)\|k_\tau\|_{C^{s,s}},
\]
where \(s\) is the common smooth derivative order. This estimate holds also when the two rows come from different rank strata. Fix \(\epsilon\) in advance making this less than half the positive minimum of the fixed-time heat kernel on the compact square. The choice proves strict entrywise positivity of the actual transition. The full heat operator \(K\) is used between the disjoint pieces. Replacing it by a direct sum of restricted kernels would lose transitions between pieces and is unnecessary. The exact isometry, unitality and multiplier compressions give the remaining identities algebraically.

## 7. Why the density loss cannot simply be dropped

There are positive-measure sets admitting **no positive-measure subset** with a uniform lower bound for the occupied dyadic fractions. There are even such sets for which a scale-independent conditional inverse inequality for linear polynomials is impossible on every positive-measure subset. This checks the need to control the losses in (A), (C) and (H).

For an integer \(R\) split the binary digits of \([0,1]\) into successive blocks of length \(R\). Let \(E_{R,N}\) be the event that at least one of the first \(N\) blocks consists entirely of zeros. Its measure is \(1-(1-2^{-R})^N\). Given \(R_l\to\infty\), choose \(N_l\) large enough that the complementary measures are below \(2^{-l-2}\). The intersection \(E=\bigcap_l E_{R_l,N_l}\) has positive measure. Dyadic endpoints can be ignored.

Suppose \(F\subset E\) has a fixed positive density floor \(c\) on every occupied dyadic interval. Choose \(l\) so \(2^{-R_l}<c\). On each prefix of length \((N_l-1)R_l\) with no zero block, \(F\) can occupy only the leftmost \(2^{-R_l}\) fraction, so it must have zero measure there. Thus \(F\subset E_{R_l,N_l-1}\) modulo null sets. Repeat down to zero blocks. This contradicts \(|F|>0\). If the proposed bound instead were \(\|P\|_{\infty,Q}\le C\|P\|_{L^2(\mu\mid F\cap Q)}\) for linear polynomials and every occupied interval, take \(2^{-R_l}<1/C\). On the same prefix cells use the local affine coordinate from 0 to 1 as \(P\). Its conditional norm is at most \(2^{-R_l}\), giving the same contradiction. The example also works on a product cube with the restriction in a single active coordinate, using the anisotropic rectangles of Section 2. Taking closures of the finite dyadic unions changes only a null set and yields a closed nowhere-dense example.

## 8. Check of the warped-torus test case

For the last example of the reviewed proof, the individual flat bumps and all their derivatives are uniformly summable in the sense of the supremum norm of disjoint tails, since the interval lengths tend to zero and the prescribed exponential weights dominate every fixed inverse power. Thus the joint function is smooth including on the closed nowhere-dense set. Small fixed \(\epsilon\) gives \(u=1+\epsilon a>0\), \(A=1+4u''/u\in[3/4,5/4]\). The cometric determinant is \(64\). The positive Laplacian has no first-order drift since the coordinate density is constant and the varying diagonal entries depend only on the transverse \(x\)-variable.

At unit \(y\)-frequency the operator on the \(x\)-profile is \(-4\partial_x^2+A\), and
\[
   4|v'|^2+(A-1)|v|^2
       -4u^2 |(v/u)'|^2
          =4\big((u'/u)|v|^2\big)' .
\]
Hence its lowest eigenvalue is 1 with ground-state line \(\mathbb C u\). The zero \(y\)-frequency has \(x\)-gap 4, higher \(y\) frequencies cost at least 3, and nonzero \(z,w\) frequencies cost at least \(16/5\). The full cutoff stated there is correct. The determinant of the \((x,y)\)-derivatives of the two real signals is \(uu'\), with a nonvanishing \(y\)-derivative vector. Thus maximal rank two and rank one on a positive-volume set of empty interior really do occur in a complete smooth spectral band on a four-manifold. For this example the improved rank result is essential.

## 9. A consequence beyond the maximum rank

The same variable-rank geometry shows that **the entire distribution of observable differential ranks is intrinsic**. The geometric result below needs only smooth functions and a smooth positive volume. It does not require that the functions be eigenfunctions.

Let \(F:X^m\to\mathbb R^b\) be a smooth tuple, let \(X_a=\{x:\operatorname{rank}D F_x=a\}\) and let \(\nu=F_*\mu\). For integers \(0\le r\le b\), write
\[
       c_r(\nu)=\sup\{\nu(B): B\subset\mathbb R^b
                  \text{ Borel},\ \dim_{\rm H} B\le r\}.
\]

**Proposition R.** The supremum is attained, and
\[
                c_r(\nu)=\mu\{x:\operatorname{rank}D F_x\le r\}.
\]
Any two maximizing sets agree modulo \(\nu\)-null sets. Thus the sets \(X_a\) themselves are pullbacks modulo null sets of canonical measurable subsets of the joint value space.

**Proof.** For \(\mu\)-almost every point of \(X_a\), use the charts and transverse flatness of Section 2. For this argument the finite-jet modification to the chart is unnecessary. For any integer \(L\), use rectangles with the first \(a\) side lengths \(2^{-k}\) and the remaining ones \(2^{-\lfloor k/L\rfloor}\). On each rectangle meeting those good points Taylor expansion to order \(L-1\) at one such point has no terms containing transverse variables. Thus the oscillation of \(F\) is at most \(C_L2^{-k}\) on the rectangle. This works also for \(a=0\), with constant Taylor polynomial. There are at most \(C 2^{(a+(m-a)/L)k}\) rectangles. Hence the image of the good portion of \(X_a\) in this chart has Hausdorff dimension at most \(a+(m-a)/L\). Take all \(L\) and the countable chart cover to obtain dimension at most \(a\). By regularity of \(\mu\), take a countable union of compact subsets of this good portion covering almost all stratum mass. Their images are compact, producing a Borel carrier \(Y_a\) of dimension at most \(a\) for the measure \(F_*(\mu|_{X_a})\).

Conversely, if \(a>r\) and \(\dim_{\rm H}B\le r\), every projection of \(B\) onto any \(a\) coordinates has \(a\)-dimensional Lebesgue outer measure zero. Near each point of \(X_a\) one such subset of coordinates of \(F\) is a submersion, so the preimage of this projected null set is null by the product chart and Fubini. A countable cover gives \(\mu(X_a\cap F^{-1}(B))=0\). This proves the upper bound. The finite union of the \(Y_a\) for \(a\le r\) realizes it. Any maximizing set must capture all the rank-at-most-\(r\) mass and none of the other mass, proving uniqueness modulo null sets. Taking successive differences proves the last assertion. \(\square\)

**How the observation data supply \(\nu\).** Use the canonical reached Hilbert space of [the endpoint note, Section 13](audit_compact_endpoint.md). The bounded operators \(A_i\) are obtained from the positive-gap half-word Gram matrix and an additional probe at the junction. On a smooth realization the reached space reduces true multiplication by each \(f_i\). Therefore the joint spectral law of \((A_i)\) in the unit vector is exactly \(F_*\mu\), whether or not the reached space is total. This is an observable law of the compressed operators. It need not be the static joint law of the competing site's values. Consequently two smooth realizations of these data agree on all the \(c_r\), even if their dimensions differ. The same reasoning applies after any prescribed linear recombination of the probes. The rank events for any countable collection of those recombinations are measurable in the same joint value space, yielding their joint distribution as well.

### Individual rank strata also have an intrinsic critical exponent

In the finite-band setting let \(Q_a\) be the joint spectral projection of the \(A_i\) for the canonical value set of rank \(a\) from Proposition R. Assume that \(\mu(X_a)>0\) and \(a\ge1\). With \(J\) the forced isometry into a matching countable model and \(L_i=M_{g_i}J-JA_i\), one has
\[
    a=\inf\{p\ge1:\ \text{some matching countable reversible model has }
                              L_i Q_a\in S_p\text{ for every }i\}.
\]
Here the protocol, invariant band and boundedness assumptions are as in [the countable criterion](countable_boundary.md).

For the upper bound on a lower-rank stratum, given \(p>a\) choose \(L\) large enough in the construction that \(D_a<p\). For lower strata the estimate (F) yields \(S_{p,1}\subset S_p\) on the selected stratum after making the direct sum choices. On the maximum-rank region use the endpoint theorem. The restriction to the reached space preserves these inequalities since \(Q_a\) there is multiplication by \(1_{X_a}\). This gives the desired upper infimum, without asserting that one construction attains every \(p>a\) on a lower irregular stratum.

For the lower bound there are \(a\) probe coordinates whose projection has independent differentials in a chart meeting \(X_a\) in positive volume. The law of those \(a\) coordinates on \(X_a\) thus has a nonzero absolutely continuous component, by pushing forward the restriction to this chart. There is a bounded measurable subset \(C\subset\mathbb R^a\) of positive Lebesgue measure where its density \(w\) is strictly positive and finite, avoiding a null carrier of the singular part. If \(\pi\) selects the \(a\) coordinates, multiplication by the rank indicator and pullback of functions \(v/\sqrt w\) supported in \(C\) through \(\pi F\) give an isometric copy of \(L^2(C,dx)\) in \(Q_a\mathcal H\), where \(\mathcal H\) is the reached space. This copy lies in the reached space because the latter includes the full \(L^2\) closure of functions of \(F\). It reduces the chosen coordinate multipliers.

The direct trace obstruction works on this measurable \(C\) even if it contains no box. Restrict the comparison kernels from a surrounding box to \(C\times C\). Their singular-value bounds survive compression, and the summed commutator is again the constant kernel 1 almost everywhere on \(C\times C\). For \(a=1\) use the regularized scalar kernel of [Section 9 of the endpoint note](audit_compact_endpoint.md), with the same uniform operator norm and the rank-one commutator limit. Thus at least one \(L_iQ_a\) lies outside \(S_{a,1}\). Since \(S_p\subset S_{a,1}\) for \(1\le p<a\), the lower bound follows. At \(a=1\) trace-class attainment is impossible. At an irregular lower stratum with \(1<a<d\) these arguments leave the finer endpoint attainment question open.

## 10. Tangent images and formal graph jets from the law

There is a stronger law-only conclusion. It is important to distinguish the observable tangent subspace of \(\mathbb R^b\) from the source tangent space and its metric.

**Proposition J.** Let two smooth probe tuples \(F:X\to\mathbb R^b\) and \(G:Y\to\mathbb R^b\) on smooth closed manifolds with smooth positive probability volumes have the same law \(\nu\). On full-measure subsets of their domains, all preimages of the same observed value have the same rank \(a\) and the same differential image in \(\mathbb R^b\). More precisely, whenever a linear projection onto \(a\) coordinates is nonsingular on that image, the formal Taylor graph of the remaining coordinates over those coordinates agrees at the matched points, to every order. These objects are measurable functions of the observed value modulo null sets and independent of the chosen smooth realization.

The formal graph at a point of rank \(a\) is defined as follows. Make an invertible linear change in the observed space so that the selected \(a\) components can be used as local domain coordinates \(u\). Complete those by \(v\) on the source. Then \(F=(u,h(u,v))\). At a density point of the rank-\(a\) set all derivatives of \(h\) containing a \(v\)-derivative vanish by Section 2. The formal Taylor coefficients in \(u\) alone, holding \(v\) fixed, therefore do not depend on the choice of the complementary coordinates. This definition only concerns formal jets. It does not assert there is a single smooth graph containing the whole nearby image.

**Proof.** By Proposition R restrict to full-measure sets where rank is a common function of the value, and retain density points of each rank stratum. For the comparison at rank \(a\) one may use countably many invertible rational linear changes of observed coordinates. For any two \(a\)-dimensional subspaces there exists such a change whose first \(a\) rows are nonsingular on both. Each nonsingularity condition is the nonvanishing of a nonzero determinant polynomial in the rows, and rational matrices are dense. Corresponding local domain charts can be taken from countable covers. The cases \(a=0\) and \(a=b\) have no nontrivial graph to compare.

In one fixed pair of charts write \(F=(u,h(u,v))\), \(G=(u',k(u',w))\). At a matching pair \(u=u'\). If their formal graphs differ, consider a lowest-order differing derivative in a component \(l\). There is then a multi-index \(\beta\) and an index \(i\) with
\[
      Q(u,v,w)=\partial_u^\beta h_l(u,v)-\partial_u^\beta k_l(u,w)=0,
                \qquad \partial_{u_i}Q\ne0 .
\]
For a first-order discrepancy this uses equality of the observed values. By the implicit function theorem the zero set locally has the form
\[
                    u_i=T(\widehat u,v,w)
\]
where \(\widehat u\) omits \(u_i\). Countably many such neighborhoods cover the relevant set. At any matching pair of the type in question, every pure positive-order \(w\)-derivative of \(Q\) vanishes, by flatness in the complementary variables of the second graph. Differentiating the implicit identity repeatedly gives every pure positive-order \(w\)-derivative of \(T\) equal to zero there. At order one this follows by division by \(\partial_{u_i}Q\); at higher orders the terms involving lower derivatives of \(T\) vanish by induction.

For fixed \((\widehat u,v)\), the values of \(T\) at points flat in \(w\) form a Lebesgue-null subset of the line. One can see this directly on compact subboxes in the \(w\)-domain: a cube of side \(\delta\) meeting the flat points has image there of diameter \(O(\delta^l)\) for any fixed integer \(l>\dim w\), by Taylor expansion at a flat point. Summing over \(O(\delta^{-\dim w})\) cubes proves the claim. For no \(w\)-variables the graph already gives just one value at fixed \((\widehat u,v)\).

The set of points where all these \(w\)-derivatives of \(T\) vanish is relatively closed in its open chart. Its image under the continuous map \((\widehat u,v,w)\mapsto(\widehat u,v,T)\) is a countable union of compact sets, hence measurable. The preceding sectionwise null bound and Fubini show that its image in the first domain is null. This excludes all bad matching pairs over almost every point of the first domain. Taking the countable union over charts and derivative indices and also applying the argument within each realization proves equality for all matches on suitable full-measure sets.

Agreement at first order gives equality of the differential images. Once graphs agree in one common projection, an arbitrary other regular linear projection gives the same formal conclusion by formal change of variables with invertible leading derivative. Measurability follows by exhausting the good sets in each chart up to null sets by compact subsets. On each compact subset the relevant finite derivative tuples are continuous and constant on fibers, so descend continuously to its compact image. Using countably many orders and charts gives the assertion. \(\square\)

This result uses only the common joint value law and smooth realizability. It supplies no metric tensor on the hidden source, no labeling of sites by points and no inference that equal formal jets force equal smooth germs in the presence of flat functions.

## 11. Independent finite checks

I used two finite tests in addition to the arguments above.

* A depth-16 binary tree with \(65\,536\) leaves and integer volume units tested the pruning with \(b_k=(1+k)^{-2}\) and \(c=|R|/4\) for each residual. The starting mass was \(6\,067\,587\,320\) units on a cube of \(17\,179\,869\,184\) units. The successive retained masses were \(6\,067\,546\,122\), \(41\,188\) and \(10\). The outputs decreased with depth, the required lower fractions held at all occupied nodes and the retained pieces summed to the original input exactly.
* For an exact rational test of the conditional matrices, the levels \(0,1,2,3\) refined \(x\) each step and \(y\) only at the last step. Inside each final rectangle with indices \((u,v)\in\{0,\ldots,7\}\times\{0,1\}\) use the lower-left subrectangle with width \(1/(8\cdot2^{(2u+v)\bmod4})\) and height \(1/(2(1+((u+v)\bmod3)))\). These give nonproduct conditional masses from \(1/384\) to \(1/16\). On each cell use the trial space spanned by \(1,x,x^2,y\) and probe multipliers \(x,x^2\). In the 64-dimensional finest basis the Gram blocks are obtained by integrating monomials exactly. In the finite shift identity use columns \(u_k(n)=0\) for \(n<k\), \(u_k(n)=(3/5)(4/5)^{n-k}\) for \(k\le n<3\), and \(u_k(3)=(4/5)^{3-k}\). For all ten truncation and gap choices with the unused tails grouped, the weighted projection, self-adjointness, block support, initial-column symmetry, isometry and compensation identities held exactly. In three cases the mixed initial correction was nonzero. This tests irregular conditional masses and the compensation identities. It does not approximate the asymptotic rank estimates or the actual smooth heat operator.
