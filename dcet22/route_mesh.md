# RM. Faster compact multiplication error decay at the available lattice dimension

## 1. Statement

Use the exact all-order comparison of [CS](../dcet2/circuits.md) on the normalized \(d\)-torus. The common complete finite band contains the signed basis phases. The prescribed steps have energies \(P_j\) satisfying CS, including its positive half-kernel condition (CS1). Thus in particular one may take any one positive heat time or any finite list for a positive definite quadratic form. Recall the rational finite-difference dimension \(p_*=\sum a c_a\), and put \(m=d+p_*\). All constants may depend on this fixed record. The model has one stationary law of strictly positive masses, bounded observed labels, positive semidefinite reversible steps, bounded jumps at any prescribed positive spacing on a full lattice, every loop and every nearest-neighbor edge, the required closed cutoffs and step actions and every mixed word with nonempty gaps. Write \(L_f=M_{Uf}U-U M_f\) for the multiplier error on the whole reached space, with values in the whole atomic space. Set \(s_j\) for its singular values.

**Theorem RM.** For every integer \(k>p_*\), on a lattice of dimension \(n=d+1+k\) one can achieve
\[
           s_j(L_f)\ \le\ C_f j^{-\sigma/d}
                   \quad\text{for every observed } f              \tag{RM1}
\]
for any one chosen \(\sigma\) with \(0<\sigma\le1,\ d\sigma<k-p_*\). If \(k>p_*+d\), one can instead achieve
\[
           s_j(L_f)\ \le\ C_f\,\frac{j^{-1/d}}{\log(2+j)}.       \tag{RM2}
\]
This last single comparison belongs simultaneously to all the Lorentz ideals \(S_{d,q}\) for \(q>1\).

At one positive time on the four-torus \(m=13,\ p_*=9\). The available compact-error upper dimension 15 now allows each fixed \(\sigma<1/4\), in particular each prescribed Schatten class \(S_p,\ p>16\). Dimensions 16, 17 and 18 respectively allow \(\sigma<1/2,\ 3/4,\ 1\). The stronger simultaneous Lorentz conclusion holds in dimension 19. The earlier [connected-reservoir theorem CR](../equivalence_20261227b/compact_reservoirs.md) used dimension 24 for this last conclusion. The new construction supplies a continuum of intermediate rates, with dimension 15 still its smallest dimension in this example.

The proof changes two features of the circuit of [CU](../dcet2/circuits_upper.md). It routes whole Fourier layers in parallel through all available auxiliary coordinates. Then it decodes the terminal slots along independent depth lines. The decoding can vary arbitrarily between adjacent lines. A weighted law confines the correction flows without requiring a Lipschitz inverse spatial placement of the slots.

## 2. Parameters, Fourier windows and error budget

Use the half multipliers \(\lambda_j(p)=\exp(-P_j(p)/2)\), the fixed signed observed frequency set \(\mathcal O\), the common auxiliary frequency box of side \(2H+1\), and all the angular choices of [KT §§1–3](../dimensions_20261227/kernel_anytime.md) as in CU. \(H\) will be large and fixed last. The frequency scales below are independent of locations. In a narrow window use \(a=1,\ b=\sigma\). For the logarithmic assertion take
\[
                  1<a<\min(\sqrt2,(k-p_*)/d),\qquad b=a.
\]
In either case choose \(t,\gamma\) satisfying
\[
             0<t<1,\qquad p_*/k<\gamma<1,\qquad
                              t\gamma+bd/k<t .                   \tag{RM3}
\]
Indeed the strict inequality \(bd<k-p_*\) permits \(t\) sufficiently close to one and \(\gamma\) sufficiently close to \(p_*/k\). Use circuit depth \(L=\lfloor R^t\rfloor\).

**Narrow windows.** Use dyadic \(R=2^l\) and the usual cosine partition \(\varphi_j(x)=\cos(\pi(x-j)/2)\) on \(|x-j|\le1\), zero elsewhere. For a small fixed \(\delta>0\) take the mesh \(h_R\) to be the largest power of two at most \(\delta R^\sigma\). Use the angular profiles
\[
   \varphi_l(\log_2 |p|)\prod_{i=1}^d\varphi_{z_i}(p_i/h_R),
                    \qquad z\in\mathbb Z^d ,
\]
and a cube of side \(4h_R\) centered at \(h_R z\) for each nonzero window. Every slot index \(q\) in this cube satisfies \(R/3\le |q|\le3R\), with sufficiently small \(\delta\) and large \(R\). There are \(O(R^{d(1-\sigma)})\) windows per scale, each with \(M=O(R^{bd})\) slots and zero guards around the profile for every fixed observed shift. All slot counts are powers of two. The profile vector has norm one and varies by \(O(|p|^{-\sigma})\) under fixed shifts, by bounded overlap of the active profiles at a point. This is the computation of [CT §2](../equivalence_20261227b/compact_tracks.md) with the indicated mesh.

**Wide windows.** Set \(\kappa=\sqrt a>1\), \(R=\exp(\kappa^{l-1})\) and use the profile \(\varphi_l(\log_\kappa\log |p|)\) supported in \(R\le|p|\le R^a\), as in [KL-log §8](../dimensions_20261227/kernel_lattice.md). Use a single centered Fourier cube, with side the least power of two at least \(8 R^a\). Thus \(M=O(R^{bd})\) and there are zero guards at every fixed shift. The vector of profiles on the far region has unit norm and neighboring variation \(O(1/(|p|\log |p|))\).

Write \(\varphi(p)\) for either unit profile vector, and \(\mathcal L(r)=r^\sigma\) or \(r\log r\), respectively, at large \(r\). In KT §3.1 take the ramp start \(R_0=(16\sqrt d\,H)^a\) for the wide case and \(R_0=(16\sqrt d\,H)^2\) for the narrow case. Thus a window active above the ramp start has lower radius at least \(8\sqrt d\,H\) for sufficiently large \(H\). With \(\xi\) zero to \(R_0\), linear to one by \(2R_0\), one thereafter, take the angle \(\psi=\arctan(\xi\mathcal L/R_0^2)\). The principal profile is \(w(p)=\sin\psi\,\varphi(p)\) and the residual amplitude \(b_p=\sin\theta_p\cos\psi\) in the notation of KT. The head angle \(\theta_p\) is unchanged and equals \(\pi/2\) on the far region.

For fixed shifts the change in \(\varphi\) times \(\tan\psi\) is \(O(R_0^{-2})\). The derivative of \(\psi\) divided by \(\cos\psi\), and the derivative of \(\log\cos\psi\), are \(O(\log R_0/R_0)\) on the ramp and \(O(1/r)\) in the tail. Thus the required near/far relative estimates (KT3) hold, including across the ends of the ramp. Positive neighbors of the \(b_p\)'s have uniformly bounded ratios. On positive support \(b_p^{-1}\) is at most polynomial in \(1+|p|\), with constants independent of \(H\), and for fixed \(H\) the tail is \(O_H(1/\mathcal L(|p|))\). All finite-width corrections, paired residuals and simplex amplitudes from KT remain available if the positive-depth Gram costs at most \(\nu b_p^2/8\) and its weighted corrections vanish. Here \(\nu\) is the fixed reserve of KT.


## 3. Slot placement and simultaneous routing

Use physical integer coordinates
\[
                        (s,z,v)\in\mathbb Z\times\mathbb Z^k\times\mathbb Z^d .
\]
The variable \(s\) records the depth with an offset, \(z\) carries the angular slots and the auxiliary state, and \(v\) is the actual velocity coordinate of the state. Use the group \(G=\Lambda\rtimes\mathbb Z^d\) of CU §1. All states through \(L\) and the copies used on reversal have group distance at most \(C_1 L\) from the identity, by the same finite generator list. With the label \(\xi(g)=v(g)\), [PF](../dcet2/placement.md) and the bound \(O(r^{p_*})\) per velocity fiber from CU give a map \(J_G:G\to\mathbb Z^k\) injective together with \(v\), vanishing at the identity and satisfying
\[
                   |J_G(g)-J_G(g')|_\infty\le C d_G(g,g')^\gamma .
\]
In particular the image of each used state is in a cube of radius \(D/10\), where \(D=\lceil C_2 L^\gamma\rceil\) with \(C_2\) large. The available slots for **one** window can be put on a \(k\)-dimensional rectangular grid of mesh \(D\), side at most \(2M^{1/k}\) in grid units, with exactly \(M\) grid points. Split the binary digits of \(M\) evenly over the \(k\) dimensions to obtain side lengths differing by at most a factor two.

Every permutation of this rectangular grid can be routed in \(O_k(M^{1/k})\) rounds of disjoint nearest-neighbor swaps. In one dimension use the odd-even transposition sort on the required destination labels. Alternatively, a general permutation matrix factors into \(O(M)\) disjoint consecutive-coordinate unitary layers by the elimination in [KL §2](../dimensions_20261227/kernel_lattice.md). To see the higher-dimensional bound, regard the grid as a union of slices indexed by its first coordinate. Form the regular bipartite multigraph of starting and destination slices, one edge per item. Partition the edges into perfect matchings by Hall's theorem and successive deletions. Use the matchings as distinct addresses inside the slices. A recursive within-slice permutation puts each item at its assigned address. Permute along the first coordinate at each such address, then recursively permute within destination slices. This proves the bound by induction. With the elimination version the allowed rounds are disjoint nearest-neighbor two-coordinate unitaries rather than swaps, which suffices equally well.

The Fourier synthesis on a cube with power-of-two side factors into \(O(\log M)\) rounds of permutations and arbitrary disjoint pair rotations, by the cyclic even-odd decomposition in each coordinate. For a pair layer first route the pairs into disjoint adjacent edges by one permutation, perform the operations and invert that permutation. The grid has a perfect matching whenever \(M>1\) because one side length is even. This proves a total of \(O_k(M^{1/k}\log M)\) nearest-neighbor rounds. One such round costs \(2D+1\) actual circuit layers. On a chosen edge move one slot to its partner by \(D\) unit changes of translation, perform the operation at the common position and undo the moves. During motion the matrix factor is the identity. In a disjoint grid matching the swept edges of distinct pairs remain at sup distance at least \(D\) from each other and from all nonparticipating slots. Diagonal layers cause no movement. Thus the actual total depth is at most
\[
                     C D M^{1/k}\log M=o(L)
\]
by (RM3). Pad to depth \(L\) by identities. Denote the translation of slot \(u\) at depth \(\ell\) by \(z_u(\ell)\), and the consecutive unitary factors by \(B_\ell\). We have \(F_0\) equal to the desired synthesis, \(F_\ell=B_\ell F_{\ell+1}\), \(F_L=I\) by taking successive remaining products. Positions have the property
\[
    (B_\ell)_{u u'}\ne0\quad\Longrightarrow\quad
                         |z_u(\ell)-z_{u'}(\ell+1)|_\infty\le1 .
\]
The starting and terminal positions are the same arbitrary ordering of the original slots. No requirement to place slots of close frequency near one another survives in this ordering.

In the narrow case, translate the boxes for all windows at scale \(R\) to disjoint \(z\)-boxes of side \(O(D M^{1/k})\), with enough margin for state offsets, in a single block of side
\[
                   O\big(R^{t\gamma+d/k}\big).
\]
Indeed there are \(O(R^{d(1-\sigma)})\) windows, each with \(O(R^{\sigma d})\) slots. In the wide case one window needs a block of side \(O(R^{t\gamma+ad/k})=o(R)\). Since \(p_*\ge1+2d\), \(d/k<1/2\). Thus the narrow block has exponent less than \(3/2\). Choose \(A<2\) strictly larger than \(a\), \(t\gamma+d/k\) and one. In the wide case use only \(1<a<A<2\). Place successive scale blocks disjointly along the first \(z\) coordinate with distances and extents bounded by \(C R^A\). This can be done by cumulative sums because the scales grow at least geometrically after finitely many initial terms. Write \(Z_\omega\) for the total offset of a window, with a sufficiently large fixed margin for the state scatter. Place its used cell \((\ell,u,g)\) at
\[
           (s_0(R)+\ell,\ Z_\omega+z_u(\ell)+J_G(g),\ v(g)),
                  \qquad s_0(R)=\lceil 20\sqrt d\, R^a\rceil .     \tag{RM4}
\]
Every internal coupling has a bounded jump. At fixed position the window is unique, the depth is read from \(s\), there are at most two possible slots by the separation along matched edges, and the pair \((J_G(g),v(g))\) determines \(g\). The fixed offsets and signed copies multiply this by a constant. Thus the full circuit multiplicity is uniformly bounded.


## 4. Exact circuit equations

For clarity we recall the transfer to the algebra of CU. The nonconstant low labels and the finite residual corrections are those of KT. The frequency split and boundary coordinates of the high frame are unchanged. For a window and a state \(g=(F,v)\), the raw vector at slot \(q\) is
\[
     (H_{\zeta,g}u)_q=w_\omega(q+\zeta)
           \exp\bigl(-(F(q)-F(q_*))/2\bigr) u_{q+v},
                          \qquad q_*=\epsilon_0 R e_1 .
\]
When the profile vanishes use the zero row, including at dormant low slots in the wide cube. At any nonzero slot \(|q|\ge R/3-O(1)\). The offsets \(\zeta\) belong to the fixed first-reversal list of CU. All contributing shifts have size \(O(L)=o(R)\). Multiplying by a half heat and then shifting by a fixed observed increment \(v'\) gives the raw successor with group label \(g(P_j,v')\) times \(\exp(-P_j(q_*+v)/2)\). For small fixed \(\epsilon_0\), adding any such positive increment to \(F\) leaves \(F(q)-F(q_*)\) nonnegative at every contributing slot, by positivity of the leading parts of the finitely many \(P_j\) and \(L=o(R)\). The scalar on an update is \(O(e^{-c R^2})\). These estimates do not require \(|q|=O(R)\).

Use actual blocks \(R^{-B_0\ell}F_\ell H_{\zeta,g}\) with the original phase tuples at depth zero, and the signed pairs with diagonal tuples \(\pm c_0 e_i\) at positive depth. All positive-depth weighted Gram corrections cancel in pairs. Each ordinary Gram contribution is diagonal by unitarity and each raw slot's single shifted input. There are only polynomially many states, slots and windows per scale, and the scales touching input \(p\) satisfy \(cR\le |p|\le C R^a\). Hence only a bounded number of scales matter for a fixed \(p\), also in the wide case since successive logarithms increase geometrically. Taking \(B_0\) fixed sufficiently large gives the positive-depth ordinary Gram bound \(\nu b_p^2/8\). Use the residual corrections of KT §3.2, leaving the full simplex reserve for the outer completion.

Write
\[
  \mathcal F=[Q,C'_1Q,\ldots,C'_{m_0}Q],\qquad
  \mathcal G_j=Q\Lambda_{j,\rm out}[I,A_1,\ldots,A_{m_0}]
\]
as in CU, with \(m_0\) the number of real centered letters. The internal Hermitian solver applies unchanged. Subtract previous adjoint contributions from the desired rows and apply \(F_\ell^*\). By the successor rule the direct terms are raw successors. Incoming terms are copies of preceding states because \(B_{\ell-1}^*F_{\ell-1}=F_\ell\) and signed tuples are constant within a block, with only the cyclic first-reversal exception of CU. Use the two signed copies of the next state to send a coefficient \(u\) of the unit block with equal entries \(uR^{B_0(\ell+1)}/2\), or of block \(i\) with opposite entries \(\pm uR^{B_0(\ell+1)}/(2c_0)\). Multiply by \(B_\ell\), add repeated assignments and install the adjoints. At every step include the successors and copies of preceding states, joining equal labels at equal depths, exactly as in CU. All state changes are from a fixed finite generator list or its inverse, so the number of incident blocks is bounded. The largest internal coupling obeys
\[
      x_\ell\le C(R^{B_0}e^{-cR^2}+R^{2B_0}x_{\ell-1}),\qquad x_{-1}=0.
\]
Thus the bound is \(e^{-c'R^2}\) up to adjustment of constants. The residual \(\mathcal G_j-S_j^0\mathcal F\) vanishes on internal rows, and on a terminal slot of raw frequency \(q\) all contributing indices lie at \(p=q+v+O(1)\). This follows by \(F_L=I\), even at a slot with zero profile but nonzero adjoint demand. The residual at that slot is \(O(e^{-c'R^2})\), while the unscaled feature vector has norm \(O(1)\).

## 5. Decoding by independent lines and a weighted reservoir

At every terminal \(z\) in (RM4) assign the raw frequency \(q_z\) of its unique slot and the height \(s_z=s_0(R)+L\). Uniqueness follows from the disjoint scale and window blocks and the final separation \(D\) of slots compared with the state scatter \(D/10\). At this step the velocity coordinate has been forgotten. Different states with identical \(z\) have the same raw slot, which is all that is required. For each assigned \(z\) take an integer path \(s\mapsto\Phi_z(s)\) in \(\mathbb Z^d\), zero for \(s\le0\), constant at \(q_z\) for \(s\ge s_z\) and changing by at most one in sup norm per step. This exists by \(s_0(R)\ge\max_q |q|_\infty\). Use zero on unassigned lines. No continuity in \(z\) is imposed.

For each \(p\in\mathbb Z^d\) take the infinite set
\[
           E_p=\{(s,z,p-\Phi_z(s)):\ s\in\mathbb Z,\ z\in\mathbb Z^k\}.
                                                                  \tag{RM5}
\]
Every location belongs to exactly one \(E_p\). Their Hausdorff distances are at most \(|p-p'|_\infty\). Each terminal incidence of index \(p\) lies at bounded distance from \(E_p\), and \(E_p\) contains the anchor \((0,0,p)\). A path from any location in \(E_p\) first lowers \(|s|\) while keeping \(z\) fixed and adjusting \(v\), then moves \(z\) monotonically to zero at \(s=0\). This has uniformly bounded jumps even if neighboring lines carry unrelated frequencies.

Use the weighted location potential and law
\[
       D(s,z,v)=(2d+2)|s|+|z|_1+|v|_1,\qquad
                         \mu(y)=c_\rho\rho^{D(y)},\quad\rho=1/16 .
\]
Each step of the path to the anchor decreases \(D\) by at least one, since the total velocity correction per step is at most \(d\). Thus every visited \(w\) from starting \(y\) obeys
\[
                  D(w)+c_1|y-w|_1\le D(y)                         \tag{RM6}
\]
for a fixed \(c_1>0\). This is why a large, discontinuous terminal ordering entails no additional routing dimension.

Enlarge these sets to \(\mathcal R_p=E_p\cup I_p\cup W_p\) using [CR §2](../equivalence_20261227b/compact_reservoirs.md). We repeat the relevant geometry. Split the coordinates into two blocks of size at least \(d+1\), with the \(v\)-axes in the second, possible since \(k\ge2d+2\). From the clipped, folded frequency \(u(p)\) use [D1](../dimensions_20261227/duality_max.md) in each block to get its set of centers \(C_{i,p}\) and the distinguished center \(c_{i,p}\) above zero. The sets have polynomial multiplicity in \(1+H\), are the entire block when \(|p|_\infty\le C_2(1+H)\), and vary by bounded Hausdorff distance on bounded frequency changes. The distinguished centers are \(O(1+|p|)\) and move by bounded distances. Use the two cross sets \(C_{1,p}\times X_2,\ X_1\times C_{2,p}\) for \(W_p\), and join the anchor to the first cross set by moving the first block monotonically to \(c_{1,p}\) with the second fixed. This gives \(I_p\) and preserves multiplicity since the second block still determines \(p\).

Each \(\mathcal R_p\) has polynomial multiplicity jointly, equals the entire lattice at the indicated inner frequencies, and varies by bounded Hausdorff distance at all fixed finite shifts. Every vertex has a bounded-jump path to the common root of this list \((c_{1,p},c_{2,p})\) with
\[
         D(w)+c_1 |y-w|_1\le D(y)+C(1+|p|) .                     \tag{RM7}
\]
For the crosses use monotone coordinate paths as in CR. For \(E_p\) use (RM6), followed by paths in a ball of radius \(O(1+|p|)\) through \(I_p,W_p\). The weighted triangle bound on monotone paths and the anchor estimate prove (RM7), decreasing \(c_1\) if necessary. The anchor also gives \(e^{-C(1+|p|)}\le Z_p=\mu(\mathcal R_p)\le1\).


## 6. Completion and positivity

Use the head and ordinary clusters at every location, with the same angular laws as in CR. Replicate the heads by \(\sqrt{\mu(y)}\) everywhere. Keep each principal and circuit row once at its (RM4) location. Replicate the finite-width corrections, pairs and residual singletons as in CR by \(\mathbf1_{\mathcal R_p}\sqrt{\mu(y)/Z_p}\) using a supporting frequency \(p\), and likewise one simplex group at each positive residual amplitude. The two Gram equations are exact by unit replication sums. The per-location counts are polynomial in \(1+H\) and all simplex blocks \(R_{p,y}\) of \(\mathcal F\) have
\[
        \|R_{p,y}^{-1}\|\le C(1+|p|)^C \mu(y)^{-1/2},\qquad
        \|R_{p,y}\|\le C e^{C|p|}\sqrt{\mu(y)} .
\]
In the near sector all contributing rows are replicated with identical factor and the direct sum \(\mu(y)^{-1}Q_y\Lambda_{j,\rm in}Q_y^*\) gives both high equations exactly with norm \(O(e^{-cH^2})\) as in CR §4. The clipping constant in Section 5 is taken large enough for the inner split plus the finite widths and shifts.

We check explicitly the modification of the outer estimates, since the new circuit addresses can have norm much larger than the input radius. Fix
\[
                   1<\lambda<2/a,\qquad a\lambda<2
\]
with \(\lambda\) close enough to one. For a terminal incidence of frequency \(p\) in a window \(R\), one has \(cR\le |p|\le C R^a\) and \(D(y)=O(R^A)\) with \(A<2\). Thus each first coupling \(H'_{a',p}R_{p,y'}^{-1}\) to a group at bounded distance from terminal row \(a'\) is \(O(e^{-c'R^2})\), by Section 4 and \(\mu(y')^{-1/2}\le C\exp(CR^A)\). The adjoint contribution times the terminal \(\mathcal F_{a'}\), divided once more by \(\sqrt{\mu(y')}\), is still \(O(e^{-c''R^2})\), hence \(O(e^{-c'''|p|^\lambda})\). The weaker bound \(\|\mathcal F_{a'}\|\le C\) is sufficient here. It is unnecessary and generally unjustified to use \(\|\mathcal F_{a'}\|\le C e^{C|p|}\sqrt{\mu(y)}\) at these locations.

All replicated row estimates of CR §§4–5 use only the displayed bounds on \(Z_p\), comparability of neighboring location masses and the Gaussian or faster decay of the diagonal heat. They thus still apply. After these couplings the remaining charges \(T_{(p,y),q}=R_{p,y}^* H''_{(p,y),q}\) satisfy
\[
             \|T_{(p,y),q}\|\le C e^{-c|p|^\lambda}\mu(y),
                     \qquad |p-q|\le C .
\]
The total charges for the two orientations of a pair are adjoints, by Hermiticity of \(\mathcal F^* \mathcal G_j\) and of the couplings already installed. Route the charges to the common \(p\)-root, alternating the two sheets through bounded Hausdorff neighbors as in CR. For coincident indices use the Hermitian part on the diagonal and route the skew part. The only infinite sum needed for convergence is bounded by
\[
 \sum_{y:\text{path from }y\text{ visits }w}\mu(y)
       \le C e^{C(1+|p|)}\mu(w)
                    \sum_{z\in\mathbb Z^n}\rho^{c_1|z|_1}
\]
by (RM7), including the bounded intermediate displacements. Erase loops if needed. The factor \(e^{C(1+|p|)}\) is absorbed by \(\lambda>1\). Conjugating the edge flows by the two inverse simplex matrices gives a Hermitian outer solution of norm decreasing faster than any inverse power of \(H\), by bounded displacement and polynomial channel counts. This proves (CU3) for every step with the same frame.

For positivity use the product geometric walk of CR §6 with the one-dimensional parameter \(\rho^{2d+2}\) on the depth axis and \(\rho\) elsewhere. The estimates of [D §4](../dimensions_20261227/duality_max.md) still give a strict gap, positive semidefiniteness and a common positive lower bound on equal and neighboring location entries. A single fixed power covers all the required displacements and gives complementary norm below half the least half-step threshold. This choice precedes the final increase of \(H\). The ratio of adjacent masses remains bounded for every required displacement. The low density bracket has a uniform positive lower bound by (CS1), the angular perturbation and the summable spectral tails. The high corrections have superpolynomially small norm against the polynomial counts and norms of their conditional labels. Hence one fixed \(H\) gives reversible stochastic half-steps with all required positive edges. The remaining cutoff, exact propagation, squaring and finite-atom duplication arguments are those of CU §6. No commutation of different steps on the unobserved complement is used.

On inputs above frequency radius \(N\) the principal Fourier channels carry exact sitewise phase multiplication and the error of commuting an observed shift past the profiles is \(O_H(1/\mathcal L(N))\). Guards exclude cyclic wrap. The rest of the high Gram is at most \(\operatorname{diag}(b_p^2)\) there, unchanged by replication, giving the same tail norm estimate by boundedness of the labels. Removing \(O(N^d)\) input directions proves (RM1) and (RM2). This completes the proof. \(\square\)

## 7. Boundary of this method

The strict slot inequality \(bd<k-p_*\) leaves one unresolved endpoint for each fractional tradeoff. The full Lorentz construction spends more than \(d\) auxiliary coordinates beyond the state-fiber exponent. At the smallest possible value \(k=p_*\), even the raw state subgroup is at its critical growth degree and (RM3) is impossible. Labels remaining separate along all raw edges would face the [DC obstruction](../equivalence_20261227b/stencil_columns.md). The construction improves the approximation ideal while keeping all observations exact. It has not answered whether fourteen Euclidean coordinates suffice for compact errors on the four-torus.
