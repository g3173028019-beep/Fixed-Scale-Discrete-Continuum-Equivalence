# A common compact-error lattice for polynomial spectra

This proves the upper half of [Theorem CS](circuits.md). The finite state space at each window is controlled by a group of translated polynomials. Subtracting the value at a small reference frequency gives a rapidly decreasing coupling even when individual steps have different degrees. The auxiliary coordinates are supplied by [Theorem PF](placement.md), so no rotating frame specific to the quadratic group is required.

## 1. States and spatial dimension

Use the notation of CS. On \(G=\Lambda\rtimes\mathbb Z^d\) take the product
\[
             (F,v)(F',v')=(F+\tau_v F',v+v').
 \tag{CU1}
\]
The plus sign corresponds to input rows evaluated on a shifted slot. The change of convention from the lower bound is an isomorphism by changing the sign of the shift. Use individual signed lattice basis generators in the two factors. Write a group element of length at most \(t\) by successively multiplying these generators on the right. Its shift is \(O(t)\). In a lattice basis adapted to \(\Lambda\cap V_a\), each coordinate of weight \(a\) is \(O(t^a)\), since the translation of a fixed polynomial by a shift of size \(O(t)\) has that coordinate \(O(t^{a-1})\) by the finite binomial expansion. Consequently
\[
       |B_G(g,t)|\le C(1+t)^m,\qquad
       |B_G(g,t)\cap\{v=v_0\}|\le C(1+t)^{p_*}.
\]
Left translation preserves a fiber up to changing its shift label. These powers agree with the counts from the words of [CS §3](circuits.md) before evaluating any vectors, taking all \(d\) endpoints for the first estimate and no endpoints for the second.

Apply PF with label \(v\) and \(k=p_*+1\), choosing \(p_* /(p_*+1)<\gamma<1\). It gives \(J_G:G\to\mathbb Z^{p_*+1}\) with \(J_G(1)=0\), injective jointly with \(v\), and
\[
              |J_G(g)-J_G(g')|\le C d_G(g,g')^\gamma .
 \tag{CU2}
\]
The coordinates to be used are \(v\), depth and these \(p_*+1\) coordinates, for \(n=m+2\) in total. Extra ambient coordinates can be set to zero in this part of the construction.

## 2. Angular laws and a shared frame

We use the conditional construction in [KT §§1–3](../dimensions_20261227/kernel_anytime.md) and the connected reservoirs in [CR](../equivalence_20261227b/compact_reservoirs.md). Here are the choices that matter when the spectra change. Put
\[
                \lambda_j(p)=e^{-P_j(p)/2},\qquad
                \Lambda_j=\operatorname{diag}(\lambda_j(p))
\]
on high frequencies. On the common finite band let \(f_i\), \(1\le i\le M_0\), be a real signed-phase basis in cosine and sine form, besides the unit. The half-step cutoff thresholds are \(\beta_j>0\). Denote the finite observed set of nonzero signed frequencies by \(\mathcal O\).

Choose the small angular perturbation in KT using the minimum of the finitely many positive minima in (CS1) and the maximum of the sums \(\sum_p\lambda_j(p)\). Use one large integer \(H\), fixed last, and low box \([-H,H]^d\). The head and ordinary conditional probabilities, the angular laws (KT1), and all the allowed additional scalar tuples of KT §2.1 then depend only on the common band and the chosen perturbation. The same laws work for every step. Their low labels differ by at most \(3\epsilon\) from the usual characters at one angle for each atom. In particular the lower bound for the low heat bracket is simultaneous, by the summable tails. All high conditional labels needed below have norms bounded by a polynomial in \(H\) when the channel counts per location have that bound.

Write \(A_i\) for the compression of multiplication by \(f_i\) to the high input space, \(C'_i\) for the conditional compressed multiplication on the output high channels. The construction requires one isometry \(Q\) in counting coordinates and one small Hermitian operator \(S_j\) for each step, satisfying
\[
 \begin{split}
             Q^*Q&=I,\qquad Q^*C'_iQ=A_i,\\
             S_j Q&=Q\Lambda_j,\qquad
             S_j C'_iQ=Q\Lambda_j A_i .
 \end{split}
 \tag{CU3}
\]
Only the second line changes with \(j\). All the frame budgets in the first line are independent of the spectra once the angular parameters have been chosen.

For dyadic radius \(R\) set
\[
 \sigma=\frac{1-\gamma}{16d},\qquad
 h_R=\lfloor R^\sigma\rfloor,\qquad
 M=(4h_R)^d,\qquad L=\lfloor R^{1/4}\rfloor .
\]
Use [CT §2](../equivalence_20261227b/compact_tracks.md) with this mesh and depth. Its cosine partition on dyadic shells and cubes has unit profile norm and variation \(O(|p|^{-\sigma})\) over bounded frequency shifts. Each used cube has \(M\) slots \(k\), \(R/3\le |k|\le3R\), with zero guards for all fixed observed shifts. The principal amplitude \(w_\omega(k)\) for window \(\omega\) is the CT profile times the sine of its ramp angle. Let \(b_p\) denote the leftover amplitude in KT, including the inner head transition. On its positive support \(b_p^{-1}\le C(1+|p|)^\sigma\) uniformly for large \(H\), while \(b_p=O_H(|p|^{-\sigma})\) at infinity. CT verifies the near and far bound \(1\le r_{pq}\le1+\delta\) in (KT3) using these profiles. This verification involves no heat coefficients. Thus the ordinary finite-width correction, two-row corrections, residual singletons and simplex group of KT §3.2 are available provided the intermediate rows consume at most \(\nu b_p^2/8\) of ordinary diagonal Gram and give zero weighted Gram.

## 3. A reference frequency and the sparse equations

Use \(\zeta=0\) or one of the finitely many offsets needed for the first adjoint reversal of [KL §3](../dimensions_20261227/kernel_lattice.md). For a raw state \(g=(F,v)\) put
\[
 (H_{\zeta,g}u)_k
       = w_\omega(k+\zeta)
          \exp\!\left[-\tfrac12\{F(k)-F(k_*)\}\right] u_{k+v},
      \qquad k_*=\epsilon_0 R e_1 .
 \tag{CU4}
\]
Here \(\epsilon_0>0\) is a small real constant independent of \(H\), and \(k_*\) is only a polynomial evaluation point. It need not be an integer. The principal state is \(\zeta=0,\ g=1\). With the convention that a shift evaluates a row at its input plus \(s\), for every \(s\in\mathcal O\cup\{0\}\)
\[
 H_{\zeta,g}\Lambda_j\,{\rm shift}_s
   =\exp[-P_j(k_*+v)/2]\,H_{\zeta,\,g(P_j,s)} .
 \tag{CU5}
\]
Indeed the increment of \(F\) is \(P_j(\cdot+v)-P_j(v)\); subtracting its value at \(k_*\) cancels the constant. All nonzero incidences stay on high frequencies beyond the outer split, as checked next.

At each successive depth include the forward successors in (CU5) for every \(j,s\), and copies of all preceding-depth states for adjoint contributions. The initial reversal additionally permits \((\zeta,F,v)=(s,0,s)\) by the Fourier grid rule in KL. Identify equal states at the same depth. Each state is obtained by at most \(L\) forward updates after an initial state with bounded shift and zero polynomial. In particular every contributing velocity \(v'\) is \(O(L)\), and every \(g\) lies in \(B_G(1,CL)\). The first condition implies \(|k+v|\asymp R\) throughout. Positive definiteness of each leading part gives constants \(a_j,A_j>0\) such that for large \(R\)
\[
  P_j(k+v')\ge a_j R^{\deg P_j},\qquad
  c_j' R^{\deg P_j}\le P_j(k_*+v')\le A_j \epsilon_0^{\deg P_j} R^{\deg P_j}.
\]
Choose \(\epsilon_0\) so the last upper bound is less than half the first for every \(j\), then take \(R\) large. These estimates give \(F(k)-F(k_*)\ge0\) by summing the individual increments, and every scalar in (CU5) is \(O(e^{-cR^2})\). The CT starting radius grows faster than \(H\), so that every such incidence, including fixed shifts, is beyond the outer split.

Let \(F_\ell\) now denote the unitary synthesis factors with \(F_0\) the Fourier synthesis on the cube, \(F_L=I\), \(F_\ell=B_\ell F_{\ell+1}\), each \(B_\ell\) an identity, diagonal unitary or two-row rotation on consecutive slots. Their placement is specified in §4. Give each state at depth \(\ell\) the output block
\[
              a_\ell F_\ell H_{\zeta,g},\qquad
              a_\ell=R^{-B_0\ell}.
\]
At positive depth use the signed copies of KT with tuples \(\pm c_0 e_i\). At depth zero the row tuples are the actual grid phases. Each positive-depth ordinary Gram contribution is diagonal by unitarity and the single shifted input of (CU4). Each weighted contribution vanishes over signed pairs. There are polynomially many states, slots and windows at each \(R\), by §1 and the mesh, and the relevant \(R\)'s are comparable to \(|p|\). Since every positive depth has \(a_\ell\le R^{-B_0}\), first increasing \(B_0\) and then \(H\) gives the required diagonal Gram bound. This completes the counting-coordinate frame budgets before the reservoir replication.

For each step separately use the internal Hermitian solver of KL §3. Write
\[
  \mathcal F=[Q,C'_1Q,\ldots,C'_{M_0}Q],\qquad
  \mathcal G_j=Q\Lambda_{j,\mathrm{out}}[I,A_1,\ldots,A_{M_0}]
\]
using the same near and outer frequency sets for every step as in KT §4. At an internal block subtract all already specified adjoint terms from \(\mathcal G_j\), then apply \(F_\ell^*\). By (CU5) each direct term is a raw successor. The incoming terms are previous raw states by \(B_{\ell-1}^*F_{\ell-1}=F_\ell\), with only the initial Fourier grid exception already included. For a raw coefficient \(u\) in the unit block direct \(u/(2a_{\ell+1})\) to each of one signed pair. For block \(i\) send \(\pm u/(2c_0 a_{\ell+1})\) to its pair instead. Multiply these assignments by \(B_\ell\), add repeated assignments and install their adjoints. This gives a Hermitian \(S_j^0\) satisfying \(S_j^0\mathcal F=\mathcal G_j\) on all internal rows. Even a state used only by other steps is included in these equations.

Every displacement between neighboring states lies in a fixed finite subset of \(G\) and its inverse, since a copied prior state traverses the old displacement in reverse. The initial exception adds a fixed finite set. Thus both incoming and outgoing degrees are bounded uniformly, after allowing the bounded offsets, signed copies and rotation degrees. For each step the maximum size of an internal coupling at layer \(\ell\) satisfies
\[
       x_\ell\le C\{R^{B_0}e^{-cR^2}+R^{2B_0}x_{\ell-1}\},
                 \qquad x_{-1}=0 .
\]
Consequently all these entries are \(O(\exp[-cR^2+C_{B_0}L\log R])\), uniformly over the finite step list. The terminal residual comes only from the final direct requirement and the incoming adjoints with \(B_{L-1}^*F_{L-1}=I\). Its frequencies at slot \(k\) are \(k+v+O(1)\).

## 4. Moving slots in the available coordinates

Use the slot schedule of [CT §§2–3](../equivalence_20261227b/compact_tracks.md). We include the dimension and metric details. Take the \(M\) slots in any order. Ordinary elimination from bottom to top in each column factors the synthesis into at most \(M(M-1)/2\) consecutive-slot rotations and a diagonal unitary. By (CU2) the part \(J_G(g)\) has norm at most \(C_1L^\gamma\). In the first coordinate of \(J_G\), translate slot \(a\) normally by \(Da\), \(D=\lceil 10(C_1+1)L^\gamma\rceil\) (local notation for the slot spacing). Before a rotation of \(a,a+1\), move slot \(a+1\) by one unit in each of \(D\) identity layers until the translations coincide. Rotate there, then restore in \(D\) layers. There is room since
\[
                    D M^2=O(L^\gamma R^{2d\sigma})=o(L).
\]
Pad with identities through depth \(L\), including the final layer.

Write the resulting address as \((z,v)\) with \(z\) comprising depth and the \(J_G\)-coordinates after slot translation. Its local \(z\) is \(O(L)\). Jumps are bounded by (CU2) and the meeting rule, also on adjoints. At fixed address the depth and \(v\) are known, at most two slots are possible by the spacing, and each such slot determines \(g\) by (CU2). Thus multiplicity is bounded. At terminal depth all distinct slots have \(z\)-separation \(\gtrsim L^\gamma\), which dominates their \(O(h_R)\) frequency difference.

There are at least \(2d+1\) coordinates in \(z\), because \(c_1\ge1\) and \(c_2\ge d\) by the independent first derivatives of one top form. To separate the windows translate their local \(z\)-boxes by vectors having first \(d\) coordinates the mesh centers \(c_\omega\), next \(d\) coordinates \(P(c_\omega\bmod P)\) with \(P\) a large integer multiple of \(L\), and one more coordinate \(R\). The total offset is \(O(R)\). Same-scale boxes are separated by \(\gtrsim L\), since either the residues differ or the centers are separated by \(P\). Different-scale boxes are separated by a multiple of their larger \(R\). For terminal \(z\) the assignment \(\Phi(z)=k\) and \(\Phi(0)=0\) is therefore Lipschitz. Within one window use the terminal separation just proved, and across windows of the same scale compare the first \(d\) offset coordinates with the total separation to absorb \(O(L+h_R)\). Extend \(\Phi\) to the entire integer lattice in \(z\) by the infimum of cones with a fixed integer slope, separately for each component.

For each frequency \(p\) the finite set
\[
             E_p=\{(z,p-\Phi(z)):\ |z|_\infty\le C_2(1+|p|_\infty)\}
 \tag{CU6}
\]
is connected with bounded jumps, with anchor \((0,p)\). Each location specifies the frequency uniquely. The sets at bounded shifts have bounded Hausdorff distance by moving excess coordinates to the smaller box and using the Lipschitz bound. All points of \(E_p\) have norm \(O(1+|p|)\). By the terminal incidence result, increasing \(C_2\) covers every terminal requirement in a bounded neighborhood. Padding with zero coordinates preserves these properties.

## 5. Completing all steps on one lattice

The hypotheses of [CR §1](../equivalence_20261227b/compact_reservoirs.md) now hold simultaneously, with the common sets (CU6). For precision we record the bounds used from the connected-reservoir proof. The ambient dimension \(n\ge m+2\ge3d+3\) allows two coordinate blocks of dimensions at least \(d+1\), one containing the anchor axes. CR §2 enlarges \(E_p\) to \(\mathcal R_p\) with polynomial local multiplicity in \(1+H\), bounded Hausdorff distance at bounded shifts, and all locations included when \(|p|_\infty\le C_3(1+H)\). For each \(y\in\mathcal R_p\) it supplies a bounded-jump path to one fixed root of that list, with
\[
               |w|_1+|y-w|_1\le |y|_1+C(1+|p|)
 \tag{CU7}
\]
at every visited \(w\). Use a common product geometric measure \(\mu(y)\propto 16^{-|y|_1}\). Then \(e^{-C(1+|p|)}\le Z_p=\mu(\mathcal R_p)\le1\) by the anchor, and \(Z_p=1\) in the indicated near region.

Replicate heads with factor \(\sqrt{\mu(y)}\) and each finite-width correction, pair, singleton and simplex group with factor \(\mathbf1_{\mathcal R_p}\sqrt{\mu(y)/Z_p}\) for one chosen supporting frequency. Principal and circuit rows stay in their single copies. This is a single \(Q\) satisfying the first line of (CU3) by the identical squared replication sums. At each group \(\alpha=(p,y)\) of the simplex, the square block \(R_\alpha\) of \(\mathcal F\) in its own frequency is invertible with
\[
        \|R_\alpha^{-1}\|\le C(1+|p|)^C/\sqrt{\mu(y)},\qquad
        \|R_\alpha\|\le C e^{C|p|}\sqrt{\mu(y)} .
\]
All channel counts are polynomial in \(1+H\) uniformly over locations. As in CR §4, the near part of \(S_j\) is the direct sum of \(\mu(y)^{-1}Q_y\Lambda_{j,\mathrm{in}}Q_y^*\), since every contributing row is replicated at every location with common factor \(\sqrt{\mu(y)}\). Its norm is \(O(e^{-cH^2})\). Take \(C_3\) large enough for the full near margin of KT §4.

For each \(j\) the product \(\mathcal F^*\mathcal G_j\) is Hermitian by the two Gram identities. All outer requirements involve only frequencies where \(b_p>0\), by the KT split margin. The residual \(\mathcal H'_j=\mathcal G_j-S_j^0\mathcal F\) vanishes on internal rows. At any remaining incidence of a nonreservoir row \(a\) at \(y\) with frequency \(p\), all relevant frequencies differ by \(O(1)\) and
\[
    \|(\mathcal H'_j)_{a,p}\|\le C e^{-c|p|^{3/2}}\sqrt{\mu(y)},\qquad
    \|\mathcal F_a\|\le C e^{C|p|}\sqrt{\mu(y)} .
\]
For terminal rows this uses \(|p|\asymp R\), \(|y|=O(R)\) and the estimate in §3. For the replicated rows it follows from the bounds on \(Z_p\), the fixed widths and \(\lambda_j(p)\le Ce^{-c|p|^2}\). Couple each incidence to a nearby group \(\alpha\) by \((\mathcal H'_j)_{a,p}R_\alpha^{-1}\) and its adjoint. Such a group exists by (CU6) or the Hausdorff bound. The resulting residual \(\mathcal H''_j\) is supported on the groups, with \(\mathcal F^*\mathcal H''_j\) Hermitian. The charges
\[
           T_{(p,y),q}=R_{p,y}^*(\mathcal H''_j)_{(p,y),q}
\]
obey \(\|T_{(p,y),q}\|\le Ce^{-c'|p|^{3/2}}\mu(y)\), absorbing all linear exponent losses and polynomial local counts. Active outer frequencies satisfy \(|p|\ge c_4 H\).

For distinct \(p,q\) the \(p\)-list charges and the negative adjoint \(q\)-list charges sum to zero. Route them to the \(p\)-root along (CU7), alternating the two lists through nearby vertices by the Hausdorff bound. For equal frequencies use the Hermitian part on the diagonal and route the skew-Hermitian part. The sum of absolute contributions at \(w\) is bounded by
\[
       Ce^{-c'|p|^{3/2}+C(1+|p|)}\mu(w)
                          \sum_z 16^{-|z|_1},
\]
by (CU7). This proves absolute convergence and the correct row sums including at the root. Conjugating each edge total \(Y_{\alpha\beta}\) by \(R_\alpha^{-*}\) and \(R_\beta^{-1}\) solves the remaining Hermitian equations, exactly as in CR §5. Bounded jumps and polynomial local counts make the outer norm smaller than any inverse power of \(H\). Realify the ordinary complex rows as in KT, leaving the conjugate head law on its real form. This gives (CU3) for every \(j\) with the same labels and frame.

## 6. Stochasticity and errors

Use a common power of the geometric location walk of CR §6, followed by the common cluster averaging. Choose its power before \(H\), so that it dominates all required location displacements by a fixed positive lower bound and its complementary norm is below \(\min_j\beta_j/2\). On low coefficients use this motion times \(\lambda_j(p)\), on high channels use \(S_j\) in counting coordinates, and on unused directions use zero. These half-steps are real self-adjoint and fix the unit. The simultaneous low bracket estimate of §2 and the polynomial bounds on labels, channel counts and bounded-displacement mass ratios dominate the high perturbation for one sufficiently large \(H\). There is positive motion between all conditional sites at equal or neighboring locations. The complementary norm on the non-global low and mean channels and on the high channels lies below the threshold, while the global low eigenvectors have their prescribed eigenvalues. This verifies all complete cutoffs, including after squaring.

The shared angular identities (KT1) supply the low-to-high boundary coefficient on heads and recover the high-to-low coefficient by cluster averaging. Together with (CU3) they give the two equations (CS6) at half step, with the same unital isometry for the whole list. Squaring yields the desired positive semidefinite stochastic steps. Applying (CS6) from the right across the gaps proves every ordered mixed word with positive gaps. No identities between the steps on the complement of the common image have been used.

In fact the common observed band image reduces every self-adjoint half-step. Its orthogonal complement has norm strictly below \(\beta_j\) for step \(j\), by the finite remaining low sector and the uniform cap on all other components. Consequently on the complement each ordered composition of squared steps has norm strictly below the product of the corresponding \(\beta_j^2\). On the observed band all the resulting singular values are at least that product. This gives complete separation even by the singular-value cutoff of the ordered composition, allowing noncommuting actions on the complement.

Finally the ordinary principal rows carry pointwise phase multiplication and their Fourier shifts have error \(O_H(N^{-\sigma})\) in operator norm on inputs above radius \(N\), by the guard and profile estimates. The remaining far Gram is at most \(\operatorname{diag}(b_p^2)\), and bounded observed labels and bounded shifts give the same error estimate there. Removing \(O(N^d)\) inputs proves the asserted singular-value bound. At the fixed \(H\) the conditional atom counts are uniformly finite. Duplicating atoms to a common cube size and assigning cubes as in [KL §7](../dimensions_20261227/kernel_lattice.md) gives the full lattice at the prescribed spacing, including every loop and nearest-neighbor edge. This concludes the construction. \(\square\)
