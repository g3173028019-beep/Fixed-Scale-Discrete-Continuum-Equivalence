# All critical smoothing domains on the product examples

Use the products of \(p\) conformal spheres in [UP](upper_profiles.md), with any complete finite band containing the indicated two letters, any finite positive list of rational rank \(r\ge1\), and any integer \(n\ge r+p\). In particular this includes the 17- and 26-mode bands on the fixed four-manifold in \(n\ge r+2\). Write \(\beta=p/(n-r)\) and \(q(x)=2/(1-x)\), with \(q(1)=\infty\). The operator \(L\) below is the generator on the measured pair space. Define
\[
         \mathcal B_U=\{(x,s)\in [0,1]\times[0,\infty):
            U e^{-sL^\beta}:L^2_{\rm pair}\to L^{q(x)}(\pi)
                                \text{ is bounded}\}.
\]

**Theorem UD.** As the \(n\)-dimensional five-observation comparison varies, its exact domains \(\mathcal B_U\) are precisely the convex \(F_\sigma\) subsets of the displayed strip containing \((0,0)\), upward closed in \(s\), and contained in \(s\ge cx\) for some \(c>0\). Every such domain occurs on the full lattice with the additional positivity, uniform floor, finite label and commutation conclusions of [UPT](upper_tensor.md).

This includes arbitrary allowed patterns of attainment at the boundary. The existence of a model bounded on a requested family from UP does not by itself specify which other bounds it satisfies. The proof extends the line and contact-set construction of [XA](../equivalence_20261227b/extended_attainment.md) from a special cubic record with two independent times to these arbitrary ranks and fractional powers. We give the changed device in detail. Its two features are a diagonal correction supported on one tensor axis, and a coding of the delayed paths in \(r+1\) coordinates uniformly over the packet sizes.

## 1. Necessity and preparation of the main comparison

The common positive lower slope follows from (UPR6). The origin and upward closure follow by isometry and contraction. The operator norm is the supremum of continuous tests over finite spectral unit inputs and finite sets of sites, with the usual endpoint \(L^\infty\) norm. Hence its finite domain is \(F_\sigma\). For convexity apply the three-lines argument of XA §1 with \(L^\beta\) replacing \(L\). In detail, take finite spectral input \(v\), affine complex interpolation parameters \(x_z,s_z\), and a finite-site test \(w\) of norm one in the dual space at \(x_\theta\). Pair \(Ue^{-s_zL^\beta}v\) bilinearly against \(\operatorname{phase}(w)|w|^{(1+x_z)/(1+x_\theta)}\), set to zero at zeros. The two boundary dual norms equal one, and the imaginary spectral factors are unitary. Three lines and density give convexity.

Fix now a target domain with lower slope \(c>0\). Use the construction of UPT with an exponent constant less than \(c/4\) in (UP1). The following modification is uniform in a later choice of diagonal weights. Let
\[
       D=\Delta\otimes P_0\otimes\cdots\otimes P_0,\qquad
                C_1=(I-D^2)^{1/2},
\]
where \(P_0\) projects to the unit on each remaining factor. The operator \(\Delta\) is diagonal in the first product eigenbasis, supported on high even eigenlines beyond the entire primary taper, with entries in \([0,\varepsilon_0]\). Those tensor lines lie in the measured space by (UW1) and the scaling choice in UP. The bound \(\varepsilon_0>0\) is sufficiently small and fixed. For \(p=1\) the extra unit projections are absent. Keep the low and primary prescriptions of UPT unchanged. Replace the main secondary tuple target \(B^b\) there by \(C_1^{-1}B^b C_1^{-1}\), and its prescribed input vectors \(z\) by \(C_1 z\).

These new targets still have (UP3), with arbitrarily small total correction weight. Indeed \(C_1^{-1}=I+J\) with \(J=J_1\otimes P_0\otimes\cdots\otimes P_0\) of norm \(O(\varepsilon_0^2)\). The terms \(JA^b+A^bJ+JA^bJ\) are paired elementary tensors of total norm \(O(\varepsilon_0^2)\), and each previous paired correction expands into at most four such terms of total cost increased by a factor at most \((1+\|J\|)^2\). All compressed identities are on the high space, which the diagonal operators preserve. Start with slack in (UP3) and then take \(\varepsilon_0\) small enough. The vector \(C_1z\) uses only the original factor lists and their images under the one extra elementary tensor \(C_1-I\). Thus (UP4), the schedule lengths and slot and entry bounds are uniform in the subsequent choices. This is why a general norm-small change to the target is unnecessary.

Write \(Q_1\) for this new main secondary isometry. For the added groups we construct an isometry \(Q_2\) on the support of \(D\) with zero measured tuple. Use
\[
                      Qh=(Q_1 C_1 h,Q_2 D h).
\]
This preserves the Gram and gives the exact prescribed compression. The main cells have positive first coordinate. The extra groups use only negative first coordinates. In the common mean motion write \(\pi_y=\pi_0 e^{-2\gamma\|y\|_\infty}\) on \(\mathbb Z^n\). Choose the large auxiliary cutoff of UPT first. Its choice does not depend on the packet sequence, since the added cell multiplicity and motion bounds will depend only on \(r\) and the fixed data. Let \(q_0\) be the number of prescribed secondary low cross vectors at that cutoff.

## 2. The added groups and their eigenvectors

Write \(E_i=\lambda_i^\beta\) on the selected first-axis even lines. Through \(T\) these have count asymptotic to a positive constant times \(T^{1/\beta}\) by the surface Weyl law. Given any fixed group size \(N\), one can choose \(\gtrsim_N T\) disjoint groups of \(N\) different such lines with each group's transformed energies in \([L,L+C_N]\subset[T,2T]\). Partition \([T,2T]\) into \(\lceil T/C_N\rceil\) equal bins, with \(C_N\) sufficiently large, and discard fewer than \(N\) leftovers per bin. This proves the claim also for \(\beta=1\), and different groups may occupy the same bin. All stages below use successively disjoint energy ranges above the primary taper.

At one stage fix a bound \(B_*>0\) on the desired slopes \(b'>0\) and put
\[
     K\tau_*/4>B_*+2,\qquad N=1+q_0\binom{K+r-1}{r},\qquad
     J=N(N-1)/2,\qquad \delta_1=1/(4r).
\]
Here \(K\) is a positive integer chosen once for that slope bound and \(\tau_*\) is the minimum generator time. Let \(D_0\ge3\) exceed every previous negative depth by at least three. For a group in the preceding energy interval put
\[
  m=2\lceil L^{1-\delta_1}\rceil,\qquad
  H=\lfloor b'L/\gamma\rfloor-D_0-Nm,\qquad l=H+J(m+1).
                                                                  \tag{UD1}
\]
Within each stage the slopes have a common positive lower bound. Increase \(T\) after fixing the stage constants so \(H>0\) and \(l\le C_{B_*}L\). All constants depending on the fixed comparison data are suppressed.

Give each input its own \(r\)-fold cube of paths of length \(l\), as in [XPF §2](../equivalence_20261227b/extended_floor.md). For generator \(a\) use the quadratic form scaled by \(\eta=e^{-\tau_*L/2}\),
\[
           \sum_{v=1}^l (u_v-p_v u_{v-1}/p_{v-1})^2+d_i u_l^2,
        \quad p_0=1,\quad p_v=\epsilon_1 e^{-\alpha v}\ (v>0).
\]
The endpoint term \(d_i\) is set separately for each generator. The target eigenvalue after removing the scale is \(\vartheta_{a,i}=e^{-\tau_a\lambda_i}/\eta\le e^{-\tau_* L/2}\) since \(0<\beta\le1\). For the unnormalized eigenvector \(p_v y_v\) with \(y_0=1\), the recurrence reads
\[
   y_v=1-\vartheta_{a,i}
      \sum_{j=1}^v p_j^{-2}\sum_{u<j}p_u^2 y_u
             =1-\vartheta_{a,i}(\mathcal T y)_v.
\]
Choose \(\alpha>0\) sufficiently small for the length bound and then \(\epsilon_1>0\) so the product of the \(r\) terminal normalization factors \(F_i\) is at least \(1/2\). Indeed \(\|\vartheta_{a,i}\mathcal T\|_\infty\le e^{-\tau_* L/3}\) for large \(L\), by bounding the sums by \(C l^2 e^{2\alpha l}\), and the \(y_v\) stay between \(1/2\) and one. The endpoint value \(d_i=\vartheta_{a,i}+y_{l-1}/y_l-1\) lies in \([0,1]\). Thus the commuting path motions are positive semidefinite with norms at most \(5 e^{-\tau_*L/2}\).

Choose an orthogonal row frame whose last row annihilates all \(N\)-vectors
\[
            \left(F_i z_i \prod_{a=1}^r\vartheta_{a,i}^{k_a}\right)_i ,
        \qquad \sum_a k_a<K ,
\]
for all \(q_0\) prescribed vectors. Their count is at most \(N-1\). Keep this frame until maximum depth \(v=\max_a v_a\) reaches \(H\). Then eliminate it to a signed diagonal by \(J\) adjacent rotations, including trivial rotations if necessary, one per block of \(m+1\) layers. At \(v\le H\) the last row of the isometry on input \(z\) has modulus at most
\[
                              e^{-K\tau_* L/4}\|z\|.             \tag{UD2}
\]
Indeed the finite triangular series for each \(y_v\) has coefficients from powers of \(\mathcal T\), the same across the group. Contributions of total degree below \(K\) vanish exactly. The remaining norm is at most
\(\sum_{h\ge K}\binom{h+r-1}{r-1}e^{-h\tau_* L/3}\|z\|\), giving (UD2) for large \(L\). At an endpoint diagonal the frame is already isolated. All other edges between layers use scalar multiples of the identity or the indicated adjacent rotation.

## 3. Packing in \(r+1\) coordinates

Sort the depths, writing \(v\) for their maximum and \(u_1,\ldots,u_{r-1}\) for the others in nondecreasing order. Sorting costs at most \(r!\) in multiplicity, and changing one original coordinate by one changes just one sorted coordinate by one. Put \(\sigma_m(t)=\operatorname{dist}(t,2m\mathbb Z)\). For row \(k\) with \(1\le k\le N\) and \(0\le v\le H\) set
\[
   X_k(v)=
     \begin{cases}
        km+\sigma_m(H-v),& k<N,\\
        Nm+H-v,& k=N ,
     \end{cases}
   \qquad Y_v=\lfloor(H-v)/m\rfloor .
\]
For the subsequent block \(v=H+i(m+1)+t\), \(0\le i<J\), \(0\le t\le m+1\), let the next rotation be on the pair \(j,j+1\). Set
\[
 \begin{split}
     X_k(v)&=km+\omega_k\min(t,m+1-t),\\
     \omega_{j+1}&=-1,\quad\omega_k=1\ (k\ne j+1),\qquad
     Y_v=i+\mathbf1_{\{t=m+1\}} .
 \end{split}
\]
Endpoint definitions agree. Execute the rotation between \(t=m/2\) and \(t=m/2+1\), where the two corresponding \(X_k\)'s coincide.

Let \(h=\lceil C_{B_*}L^{\delta_1}\rceil\) with the constant large enough that \(l/m\) and the maximum \(Y_v\) are at most \(h\). Use the following address, padding by zeros if \(n>r+1\),
\[
 \left(-D_0-X_k(v),\quad
         Y_v+\left\lfloor\sum_{i=1}^{r-1} h^i u_i/m\right\rfloor,
             \quad \sigma_m(u_1),\ldots,\sigma_m(u_{r-1})\right). \tag{UD3}
\]
For \(r=1\) the sum and final list are empty. Since \(h^{r-1}/m\le1\) eventually, all actual displacements have sup norm at most one. This includes the rotation edge where the smaller depths stay fixed.

For a fixed output, \(u_{r-1}/m\) lies in an interval of bounded length after dividing the second coordinate by \(h^{r-1}\), since \(u_i/m\le h\), \(Y_v\le h\). The specified wave value gives only boundedly many possibilities for this integer \(u_{r-1}\). Subtract its contribution and proceed in descending order to recover boundedly many lower tuples, with bounds depending only on \(r\). Then \(Y_v\) is known. In the first part this confines \(H-v\) to a strip of length \(m\). The first coordinate gives at most two neighboring row choices below \(N\), with at most two depths per choice, and at most one last-row solution. In the later part the block is determined up to an endpoint. Its first coordinate gives at most two row choices since \(\min(t,m+1-t)\le m/2\), and at most two times for each. Thus the slot bound is independent of all stage constants.

The second coordinate has range \(O_r(h^r)=O_{B_*}(L^{1/4})\). Translate this coordinate to disjoint strips for any \(O_{B_*}(\sqrt T)\) groups with \(T\le L\le2T\) at the same stage. The resulting total range is \(O_{B_*}(T^{3/4})\). Different stages are disjoint by their first-coordinate ranges. Except for row \(N\) at \(v\le H\), all cells have
\[
                 \gamma\|y\|_\infty\le \gamma D_0+
                                    C_{B_*} L^{1-\delta_1}.          \tag{UD4}
\]
For that exceptional row the bound is \(b'L\), with its terminal value at least \(b'L-\gamma\). This uses (UD1) and the fact that all transverse costs are \(o(L)\), after increasing the scale for the stage's positive lower slope.

## 4. Norm bounds and construction of a desired domain

On each group take the scalar diagonal weight \(\Delta_i=\varepsilon_0 e^{-aL+h_0}\) where \(a\ge0\) and \(h_0\) will be specified. We ensure \(aL-h_0\) exceeds the right side of (UD4). On the exceptional rows (UD2) absorbs \(b'L\). Thus all normalized prescribed coefficients on the group are bounded by a fixed multiple of the full norms of the inputs, uniformly on all groups. This suffices for (UP2) and the conditional completion of UPT. Its common positive transition floor is retained because the group motions have uniform norm at most \(5e^{-\tau_*R/2}\) on taking \(L\ge R\), and the slot multiplicity bound is uniform. The auxiliary cutoff \(R\) can be chosen before any later group parameters. The terminal pairing of the main copy is unaffected.

For any \(x\in[0,1]\), \(s\ge0\), write
\[
                         Z=(b'x-a-s)L+h_0 .
\]
The log operator norm into \(L^{q(x)}\) on the added output of this group after smoothing is at most \(C+Z\). Some unit group eigenvector has log norm for the full smoothed map at least
\[
                   -C+Z-\tfrac12\log N-s C_N .                  \tag{UD5}
\]
Indeed the added group isometry before weighting has \(L^2\) norm one and supremum norm at most \(C_{\rm mod}e^{b'L}\), by the mass bound and uniform conditional norms on each cell. Interpolate and use the spectral contraction \(e^{-sL}\) on the group, with \(L\) here denoting the lower transformed energy. In the terminal last row some coefficient has magnitude at least \(1/(2\sqrt N)\). The measured isometry in counting coordinates and conditional orthogonality give the lower bound on its cell by Hölder. This also explains the possible loss \(sC_N\). Constants outside those two explicit losses are independent of the stage. Added groups use pairwise orthogonal input spaces and disjoint cell supports. Their aggregate operator norm is therefore bounded by the supremum of the group bounds for every \(q(x)\ge2\), including infinity. The main contribution is bounded whenever \(s\ge cx\) by its \(c/4\) estimate and polynomial spectral counting, including \(x=0\) by isometry.

We give the remaining contact-set argument to make explicit how these bounds are used. Write \(S(x)\) for the infimum of the desired section, \(D_S=\{S<\infty\}\), \(E_S\) for the points where the finite infimum belongs to the domain, and \(u=\sup D_S\). Then \(S\) is extended convex, \(S(0)=0\), \(S(x)\ge cx\), and \(0\in E_S\). One can exhaust \(E_S\) by increasing compact sets \(F_j\) containing zero on each of which \(S\) is continuous. Indeed its graph on \([0,u)\) is continuous by convexity, including continuity from the right at zero, and the prescribed domain is \(F_\sigma\). Use closed subintervals exhausting \([0,u)\), retaining \(u\) separately if it is in \(E_S\). On every affine contact interval, \(E_S\) intersects it in an interval by convexity. Put \(P=L^{1-\delta_1/2}\). This tends to infinity, dominates (UD4) after increasing the stage scales, and is \(o(L)\).

**Baseline.** Take countably many supporting lines \(b x-a\) at a dense set of interior points, repeating them so their limsup is \(S\) there. Their slopes are at least \(c\), and \(a\ge0\). Interleave lines \(b(x-u)+d_b\) with \(b\to\infty\), where \(d_b=S(u)\) if finite and \(d_b=\sqrt b\) otherwise, starting with \(bu\ge d_b\). If \(u=0\), take just \(bx\), \(b\to\infty\). The lines recover \(S\) everywhere in limsup and are eventually below it at each fixed point of the finite domain. Use \(b'=b\), \(h_0=-P\). Take scales so large that the losses \(\log N+C_N\) are \(o(L)\) along the stages. By (UD5) this excludes all \(s<S(x)\) and retains every finite threshold for now. If \(u=0\) this finishes the construction.

**Unique contact points.** For each positive integer triple \(j,B_*,m_0\), use all supporting pairs \((y,b)\) with
\[
  1/m_0\le y\le u-1/m_0,\quad c\le b\le B_*,\quad
  a=by-S(y)\ge1/m_0,\quad
      \min_{x\in F_j}\big(S(x)-bx+a\big)\ge1/m_0 .
\]
At the corresponding stage, choose one pair in each occupied bin of \(y+b\) of width \(T^{-1/2}\). This costs \(O_{B_*}(\sqrt T)\) groups. Slopes are monotone in \(y\), so within a bin the differences in both coordinates are at most \(T^{-1/2}\). If \(x\) is another contact with its slope in the same bin, then \(0\le S(x)-bx+a\le1/T\) by the two supporting inequalities. Use \(b'=b,\ h_0=j\), and choose \(T\) so large that \(aL-j\) pays (UD4), \(L/m_0\ge2j\) and \(j/T\to0\) along these stages. On \(F_j\) each upper bound is at most \(C\) at threshold. For any fixed attained point all earlier \(j\)'s have the harmless uniform bound \(C+j\), even though they may occur at infinitely many stages. Above threshold the term \(-(s-S(x))L\) absorbs \(j\).

For \(x\in(0,u)\setminus E_S\) in no nondegenerate affine interval, take a supporting line at \(x\) and an integer \(B_*\) bounding its slope, both fixed. Its gap is positive on every compact \(F_j\), and its \(a\) is positive by uniqueness of contact. Hence some \(m_0\) allows it at each \(j\). The selected bin representative gives lower bound \(j-2-C-\frac12\log N-S(x)C_N\) at \(s=S(x)\) by (UD5). The two losses are fixed because \(B_*\) was fixed. This excludes the desired boundary point.

**Affine intervals and endpoint.** Each supporting line \(b x-a\) having at least two contacts gives a full contact interval \(I\subset D_S\). The different interiors are disjoint, so there are countably many. Cover \((I\cap(0,u))\setminus E_S\) by a countable family of compact subintervals \(A\), allowing singletons, each on one side of \(I\cap E_S\) if that set is nonempty. Repeat each target infinitely often. At overall stage \(j\) choose an affine \(\theta(x)=d+e x\) with \(|\theta|\le1\), strictly positive on \(A\) and strictly negative on \(F_j\cap I\). This intersection is compact by continuity on \(F_j\). A separating affine function exists since \(A\) lies on one side. If the intersection is empty take \(\theta=1\). When \(a=0\), zero belongs to \(F_j\cap I\), so \(d<0\).

Use a single group with \(b'=b+eP/L\) and \(h_0=dP\). A slope bound \(B_*\ge b+1\) can be fixed before taking the scale large enough, with \(b'\ge c/2\). Either \(a>0\) or \(d<0\), so the weight pays (UD4). On \(F_j\) the gap \(S(x)-bx+a\) has a positive minimum on the compact subset where \(\theta\ge0\), if nonempty. Choose \(L\) sufficiently large that
\[
 \begin{split}
 P\theta(x)-L(S(x)-bx+a)&\le0 &&(x\in F_j),\\
 P\min_A\theta-\tfrac12\log N-C_N\max_A S&\ge j.
 \end{split}
\]
This retains every desired boundary point and excludes the repeated targets. At a strict upper time the gap absorbs the tilt since \(P/L\to0\).

If \(u\in D_S\setminus E_S\), add single groups for lines \(b(x-u)+S(u)\) with \(b\to\infty\), starting with \(bu>S(u)\), and take \(\theta=1\). They are eventually harmless for each fixed \(x<u\). At \(u\), increase the stage scales until \(P-\tfrac12\log N-S(u) C_N\ge j\). This excludes just the endpoint threshold while preserving its strict upper times. All countable stage lists can be interleaved with increasing energy ranges. This proves UD. \(\square\)

At critical dimension \(n=r+p\) the power \(\beta\) is exactly one. In particular every allowed boundary pattern occurs for the extra single letter in four smooth dimensions at \(n=r+2\) and arbitrary time rank, including rank two at \(n=4\). The proof does not require or imply existence of an unaugmented three-dimensional comparison at that rank.
