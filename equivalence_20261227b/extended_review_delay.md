# Review of the delayed rotations and a uniform family consequence

**Verdict.** [XPF](extended_floor.md) passes. The replacement of the second-coordinate period in (XF4) by \(2n_2\) is important. The wave in (XF5) keeps its period \(2n\). I get a bound of **20 added slots per cell**, independent of all slopes. The construction also characterizes the families of profiles admitting one common jump bound. Their kernels can be made arbitrarily close entrywise in relative terms on the same probability space, even for every nonempty mixed composition.

## 1. Fixed choices, localization and geometry

Fix the RX band and time list. For a common lower slope \(c>0\) one can fix the [FE](five_max.md) probabilities, angular masks and noise parameters, the small splitting factor \(\epsilon\) and the main [FMU](five_mixed_upper.md) grouping multiplier independently of the profile. The perturbed main target differs from (FE6) by \(O(\epsilon^2)\) uniformly because \(\|D\|\le\epsilon\) and (FE6) is bounded independently of the cutoff. The active count is linear. Only active low columns need nonzero secondary vectors, so one fixed \(q=O(R)\) works for a given cutoff. The main support and localization estimates are those of [XP §4](extended_profile.md).

For each added group, \(K,N,M,D_0,\alpha_j,\epsilon_j\) can be fixed before \(L\). The count from (EM4) on the proposed interval is \(d_0L^{2/3}+O_R(1+\sqrt L)\), enough for the fixed \(N\). Since \(l=H+O_j(L^{3/4})\), the triangular estimate has an exponent at most \(-5\tau_*L/12\) before the factor \(C\epsilon_j^{-2}l\), which can be absorbed by increasing \(L\). The endpoint corrections lie in \([0,1]\) by the recurrence, and \(\sum_{h>0}p_h^2\le1\) gives \(F_i\ge1/2\) for the product. For \(\omega=e^{-\tau_*L/3}\), the omitted terms are bounded by \(4(K+1)\omega^K\le e^{-K\tau_*L/4}\) for large \(L\). There are at most \(N-1\) initial vectors, including the normalization \(F_i\). The frozen last row annihilates the entire polynomial part, since the additional weight \(\delta_j\) is constant on the group. This proves (XF3) for the whole remote segment.

A change by one in one depth changes just one of its ordered minimum and maximum by one, including at ties. When the maximum changes, the only off-diagonal row couplings occur at the prescribed rotation. Both involved rows then have \(X=pn+n/2\) at both layers and the same \(Y\). On ordinary steps each coordinate changes by at most one, also at \(H\) and the shared block endpoints. At final depth the endpoint corrections are diagonal in the isolated frame. The conjugation of both motions is common, so commutation survives.

For multiplicity put \(A=\max(M,\lfloor H/n\rfloor)\). At fixed \(z_3\) the possible \(u\)'s lie in an interval of at most
\[
 w(A+1)\le (3/2+M+b_j/(2\gamma))L^{3/4}\le n_2
\]
integers. The second coordinate restricts \(u\) to two residue classes modulo \(2n_2\), hence to at most two choices. Each fixes \(Y\). Put \(X=-z_1-D_0\).

* For \(v\le H\), \(H-v\) lies in the half-open strip \([nY,n(Y+1))\). On its integer points the wave is injective and takes values in \([0,n-1]\) for even \(Y\), in \([1,n]\) for odd \(Y\). The corresponding intervals of \(X\) for \(k<N\) are disjoint. For \(k=N\) the value \(X=Nn+H-v\) is beyond all those intervals, including at odd \(Y\) since then \(H-v\ge n\). Thus at most **one** pair \((k,v)\) occurs here.
* For \(v\ge H\), \(Y=\lfloor(v-H)/(n+1)\rfloor\) specifies the block if shared endpoints are assigned to the next one. The final endpoint is separate. At most two rows satisfy \(|X-kn|\le n/2\) and each permits at most two heights. This gives at most four pairs.

Including two orientations gives \(2(1+4)2=20\). Distinct groups have disjoint first-coordinate ranges. All near coordinates are bounded by \(D_0+O_j(1+L^{3/4})\), using \(l/w=O_j(L^{1/2})\). The remote first coordinate adds at most \(H\). These are precisely the bounds needed for (XF6) by increasing \(L\) within each group.

After division by the square root of the cell mass, each prescribed vector \(z'\) has added slot magnitude at most
\[
 C\|z'\|_2 e^{-a_jL-3L^{9/10}/4},
\]
with a further factor \(e^{-2L}\) on the remote part by (XF3). The constant is independent of the group. This yields (FE14) with the same uniformity. The slot count and conditional label norm remain polynomial in \(R\). All extra motion norms are \(O(e^{-\tau_*R/4})\), and the original mean motion has a fixed positive floor in both probability and counting coordinates. The single FE margin therefore works for all groups and all profiles with the same \(c\). The common Gram, positive completion and measured identities are unchanged from XP. At a finite threshold the squared group bounds are eventually \(O_{\rm mod}(N_j e^{-3L_j^{9/10}/2})\), summable by (XF6). At the last terminal row \(\gamma\|z\|_\infty\ge b_jL_j\). The lower logarithmic estimate loses only \(L_j^{9/10}+\frac12\log N_j+O(1)\) and the smoothing loss \(sL_j^{2/3}\), all \(o(L_j)\). This verifies the extended endpoint assertion.

## 2. Corollary on simultaneous geometry and relative proximity

Fix [RX](focus_rank_metric_example.md) data and spacing \(a\). Let \(\mathcal F\) be a nonempty family of extended convex functions on \([0,1]\) taking values in \([0,\infty]\) and vanishing at zero. The following are equivalent.

1. Some \(c>0\) satisfies \(S(x)\ge cx\) for every \(S\in\mathcal F\) and every \(x\).
2. Each \(S\in\mathcal F\) occurs on \(a\mathbb Z^3\) with a uniform bound on the jumps of the listed steps over the family.

In the forward direction one may fix **the same masses, observed labels, supports and positive probability floor for the listed steps** across the family and attain each finite threshold. For any chosen \(\varepsilon>0\) the family can moreover satisfy
\[
       e^{-\varepsilon}P^{S'}_{\mathbf t}(i,i')
          \le P^S_{\mathbf t}(i,i')
          \le e^\varepsilon P^{S'}_{\mathbf t}(i,i')
\]
for all \(S,S'\), all sites and every nonempty composition \(\mathbf t\) of the listed times, with no bound on its length. The common geometric and probability parameters may depend on \(c,\varepsilon\). Each profile uses its own transitions.

**Necessity.** Let \(J\ge1\) bound jumps in lattice units. For one fixed listed step at \(t_0\), the full cutoff bounds the mean-zero norm of its lazification by \(\xi=(1+e^{-t_0\lambda_1})/2<1\), where \(\lambda_1\) is the first positive smooth energy. Hence \(\pi(B_D(o)^c)\le \xi^{2D}/\pi(o)\) for the union support balls. On the RX scales take \(D=\lfloor X/(1000J^3)\rfloor\). For large \(X\),
\[
   |B_{2D}(o)|/\binom{D+2}{2}
            \le (4JD+1)^3/\binom{D+2}{2}\le250J^3D\le X/4 .
\]
By (RX4) at least \(3X/4\) singular values of the exterior map on \(V_X\) exceed \(h_X/4\). Thus some original input of energy at most \(C_0X\) has exterior norm at least \(\sqrt3\,h_X/8\), by summing the squared column norms. Hölder as in [EM §1](end_metric.md) gives, for each model,
\[
                    S_U(x)\ge\frac{|\log\xi|}{1000 C_0J^3}\,x .
\]
The root mass and observed supremum enter only fixed additive logarithmic errors. This bound is uniform even without a common probability floor.

**Sufficiency and closeness.** By §1 fix one sufficiently large \(R\) for the family. Pad all secondary lists to the same polynomial upper bound and use the same cubature, low variables and independent signs of FE §§7–8. This fixes the finite outcome law \(\nu\), mean motion \(B\), cell masses, site enumeration and observed labels. The secondary labels \(C_z^S\) may differ. In any one model the channel decomposition is common to the two generators. For a word of \(k\ge1\) generators of total time \(T\), divide its entry from \((z,\omega)\) to \((z',\omega')\) by \((B^k)_{zz'}\nu(\omega')\) on that support. The exact quotient is
\[
  1+\sum_{i\in I}e^{-T\lambda_i}Y_i(\omega)Y_i(\omega')
    +\frac{C_z^S(\omega)^{\mathsf T}
        (\mathcal S^S_{a_1}\cdots\mathcal S^S_{a_k})_{zz'}
                     C_{z'}^S(\omega')}{(\widehat B^k)_{zz'}} .
\]
The first two terms together are common and bounded below by \(c_*/2\) for all \(k\). Indeed these low densities compose by orthonormality in \(\nu\), and each generator density has this lower bound and integrates to one. If \(c_t\) is a positive floor for nonzero entries of \(\widehat B\), the denominator of the last term is at least \(c_t^k\) by one positive path. Its absolute contribution is at most
\[
              C R^A\big(C'e^{-\tau_*R/4}/c_t\big)^k .
\]
Outside the mean support all entries vanish. Choose the one cutoff large enough that the displayed bound is at most \((c_*/2)\tanh(\varepsilon/2)\) for every \(k\). Comparing both quotients to their common low part proves the claimed relative estimate. For the generators the actual entries on that support also have a common positive lower bound by the floors of \(B,\nu\) and the positive quotient margin. Each listed step is a product of bounded length, giving the corresponding common floor and jump bound. The relative inequality holds for arbitrary lengths, while the absolute floor is asserted only for the fixed finite list. \(\square\)
