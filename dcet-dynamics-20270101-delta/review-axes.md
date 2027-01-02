# Several torus directions and finite left quotients

Let \(G=SU(2)\times\mathbb T^q\), \(q\ge0\), with each circular coordinate of period \(2\pi\). Let \(\Gamma\le G\) be any finite group acting on the left. Equip \(M=\Gamma\backslash G\) with the metric descended from an arbitrary left-invariant metric on \(G\), and normalized volume. In the normalization of [axes](axes.md), after rotating the three round axes the nonnegative Laplacian on the cover is
\[
 L=\sum_{i=1}^3 a_iJ_i^2+2\sum_{i=1}^3\sum_{\alpha=1}^q C_{i\alpha}J_iD_\alpha
             +\sum_{\alpha,\beta=1}^q B_{\alpha\beta}D_\alpha D_\beta ,
 \quad J_i=-\mathrm i X_i,\quad D_\alpha=-\mathrm i\partial_{t_\alpha}.
                                                               \tag{LA1}
\]
Here \(A=\operatorname{diag}(a_1,a_2,a_3)\) and the symmetric block matrix with diagonal blocks \(A,B\) and upper off-diagonal block \(C\) is positive definite. The left-invariant fields have zero divergence for Haar probability. In particular (LA1) is the Laplace–Beltrami operator. By a polynomial on \(G\) we mean a sum of products of polynomials in the four real sphere coordinates and trigonometric polynomials in \(t\).

**Theorem LA.** For every sufficiently high complete finite band the two minimum dimensions of [realization §1](realization.md) on \(M\) are \(3+q\) exactly in the following cases:

1. \(A\) is scalar and \(\operatorname{rank} C\le1\).
2. \(A\) has exactly two equal eigenvalues and \(\operatorname{im}C\) lies in its one-dimensional simple eigenspace.

In every other case there is no finite-dimensional placement under either criterion. The same exclusion applies to reversible stationary word realizations without the concentration assumption. Equivalently, finite dimension requires and suffices that some nonzero \(v\in\mathbb R^3\) obey
\[
       [z\mapsto v\times z,A]=0,\qquad \operatorname{im}C\subset\mathbb R v.
                                                               \tag{LA2}
\]
The high-band qualification can be replaced by **any separating complete finite band** on the unquotiented group. The lower tests use only an infinite subset of one compact positive time interval. The other stationarity, mark and spacing assumptions are those in [axes §1](axes.md).

The new obstruction for \(q\ge2\) already occurs with scalar \(A\). Each individual column of \(C\) then passes the single-circle symmetry test. Two columns with different axes fail together, because changing one Fourier index to another rotates the preferred spin basis.

## LA1. Exact tests and the available states

Write \(\Gamma_1,\Gamma_2\) for the two projections of \(\Gamma\), and take any positive integer \(m\) annihilating the finite torus group \(\Gamma_2\). For \(q=0\) ignore torus indices and take \(m=1\). Every frequency \(k\in m\mathbb Z^q\) has quotient block
\[
              \mathcal H_l(S^3)^{\Gamma_1}e^{\mathrm i k\cdot t}.
                                                               \tag{LA3}
\]
Indeed for these frequencies the torus translation contributes the factor one for every group element. No product hypothesis on \(\Gamma\) is used. The sphere part is invariant under the \(J_i\) since these commute with left translations. Infinitely many **even** \(l\) admit a nonzero such space: enlarge \(\Gamma_1\) by the central antipodal element, and use the infinite-dimensional \(L^2\) of its quotient with the complete harmonic expansion. Every nonzero degree has at least one full spin copy by the ladder calculation in [RF3](review-frames.md). Use the same copy across all \(k\) in (LA3). In its common coordinates (LA1) is
\[
                 H_k=\sum_i a_iJ_i^2+2(Ck)\cdot J + k^\mathsf T Bk .
                                                               \tag{LA4}
\]
The character \(Z_\eta=e^{\mathrm i\eta\cdot t}\), \(\eta\in m\mathbb Z^q\), acts by the identity on these spin coordinates while shifting the frequency by \(\eta\).

Complete finite bands consist of invariant polynomials by ellipticity, since (LA1) preserves each round-degree and torus-frequency block and has a lower form bound by a positive multiple of the product Laplacian. Conversely every invariant polynomial belongs to some complete finite band. Include the real and imaginary parts of the finitely many shifts below, the finite polynomial marks from [TR4](triaxial.md), and a polynomial embedding of the whole quotient. Such an embedding is obtained by taking the tensor moments through order \(2|\Gamma|\) of the orbit in the standard sphere and circle coordinate embedding. Distinct orbits are separated by polynomial interpolation on their union. Right translations act orthogonally on the ambient embedding and commute with the left orbit sum, so the differential has constant rank. Injectivity on the quotient forces full rank by the constant rank theorem.

Every prescribed vector supported in finitely many quotient blocks is preparable exactly. Enclose those blocks in a finite sum of full numerical eigenspaces. The projection onto that sum of polynomials in the embedding coordinates is dense there by Stone–Weierstrass, hence is the full space by finite dimensionality. For each required polynomial all intermediate spectra are finite. A real signed combination of positive-time steps interpolates any desired spectral function there. In particular both blank identities between marks and the final projection are exact. The preparation can depend on \(l\).

Use the following consequence of (L3) there. To exclude finite dimension it suffices to exhibit, from one such unit vector \(u\), arbitrarily many pairs of bounded-step signed lists with
\[
                      R_iW_j u=\delta_{ij}u .
                                                               \tag{LA5}
\]
The uniform step count concerns each \(R_i,W_j\), with no common bound on coefficients. Formal reversal at the outer end of a complex preparation includes coefficient conjugation. The conclusion for reversible realizations with arbitrary tails follows by inserting a final interpolated projection onto constants, then comparing squared distances to constants by reversal. The entrywise identities hold at every positive-mass site. In the directed case the alternating cuts use concentration. In either argument an unrelated degree or Fourier block with coincident numerical energy creates no difficulty. All calculations are exact on the finite blocks visited, and each successful pair returns the original state.

## LA2. The three exclusions

**Three distinct axes.** Work entirely at \(k=0\). Here all the mixed terms vanish. For the derivative test use only \(\Gamma_1\)-invariant sphere polynomials as in [TR4](triaxial.md). The coordinate commutators also restrict correctly: on a function independent of \(t\), both it and its product with any such mark are annihilated by every \(D_\alpha\). Thus the exact \(X_3\) test of TR4 acts on this subspace without any cross term. The single-chain argument [TR2–TR3](triaxial.md) gives (LA5) with unboundedly many indices on the available even degrees, using at most three steps per list. No measure on the other frequencies enters this argument.

**Two equal axes and a transverse column.** Rotate so \(a_1=a_2=a\ne a_3\). Choose an index \(\alpha\) with a transverse component in \(C e_\alpha\) and put \(k=m e_\alpha\). By a rotation about the third axis write \(Ck=(b_1,0,b_3)\) with \(b_1\ne0\). At frequency zero in spin \(l=2p\) the central weight \(u\) for \(J_3\) is simple in that copy, since \(H_0=a l(l+2)+(a_3-a)J_3^2\). At \(k\) the shifted operator adds \(2b_1J_1+2b_3J_3+k^\mathsf TBk\). It is tridiagonal with all neighboring entries nonzero. The vectors \(u,H_k u,\ldots,H_k^p u\) are independent by their successive outermost nonzero coordinates. Hence at least \(p+1\) distinct target energies see \(u\).

**Scalar sphere block and two independent columns.** Take \(k=m e_\alpha,\ k'=m e_\beta\) with \(Ck,Ck'\) linearly independent. Choose axes with \(Ck\) along the third axis and \(Ck'=(b_1,0,b_3)\), \(b_1\ne0\). The input operator at \(k\) is scalar plus a nonzero multiple of \(J_3\). Choose its highest \(J_3\)-weight vector \(u\), simple in that copy. The shifted operator at \(k'\) is scalar plus \(2b_1J_1+2b_3J_3\), irreducible tridiagonal. This time \(u\) is an endpoint vector. Its successive powers under \(H_{k'}\) through order \(l\) are independent. **All \(l+1\) target energies** see this input.

For both shift arguments let \(\eta\) be the target minus the input Fourier index. Let \(P\) be the input energy projection and \(E_i\) the distinct target energy projections seeing \(u\). In the common spin coordinates let \(d_i=\|E_i u\|>0\). Suppressing frequency tags, take
\[
          W_i=E_i M_{Z_\eta}P/d_i,\qquad
          R_i=P M_{\overline{Z_\eta}} E_i/d_i.
\]
Each list uses two positive steps with the specified measured characters. The target projections are mutually orthogonal on the shifted copy. The opposite shift restores precisely the input frequency and the last \(P\) projects onto the single line of \(u\) within that copy. This proves (LA5). For \(q=1\) the two-equal-axis test requires exactly the pair of frequencies \(0,m\), even for a nondiagonal finite left quotient group.

## LA3. Sharpness and band size

Under (LA2) diagonalize the spin along the common axis and choose an opposite-side weight as in [axes §3](axes.md). On the cover a joint complex label consists of degree, both weights and \(q\) Fourier indices. The operator (LA1) is diagonal in these labels, including for arbitrary \(B\). Pair conjugates and fold signed indices to obtain a real eigenbasis with bounded fibers on a \((3+q)\)-dimensional grid. Every polynomial has bounded displacement by the product rule for weights, sphere harmonic decomposition and addition of Fourier indices. The [finite-quotient descent argument](descent.md) gives the upper bound in that same dimension for arbitrary finite \(\Gamma\). For the lower bound use monomials of degree at most \(n\) in \(3+q\) embedding coordinates independent in differential on a patch. They are independent since the joint image contains an open set. As in [axes §3](axes.md), interpolation gives (LA5) with \(u=1\), at least \(\binom{n+3+q}{3+q}\) labels and length \(O(n)\). Packing proves the claim.

**Separating bands on the cover.** For \(\Gamma=1\) the complete band is invariant under all left translations. Its polynomial algebra is a union of finite-dimensional left-invariant spaces obtained by bounding the degree of products. The projection onto any finite collection of full round-degree and torus-frequency blocks closed under conjugation preserves this algebra. Indeed each product space is invariant under the infinitesimal generators of left translations, hence also under the opposite-side round Casimir and the torus derivatives. Polynomial interpolation in these commuting operators on that finite space gives the block projections, working first over the complex numbers. Separation makes the algebra uniformly dense. Projecting gives the whole of each finite sum of blocks, so every polynomial on \(G\) belongs to the algebra. Replace each required mark by a polynomial in the available ones with interpolated identities between successive factors. The step cost increases by a bound independent of spin.

## LA4. Several sphere factors with rank-one pairwise couplings

Let \(G=SU(2)^p\times\mathbb T^q\), with any finite left quotient. Write \(A_i\) for the diagonal block of the positive cometric at sphere \(i\), \(C_i\) for its torus block, and \(B_{ij}=B_{ji}^{\mathsf T}\) for the coupling between two distinct spheres. Assume only that each \(B_{ij}\) has rank at most one.

**Theorem LA4.** For sufficiently high complete bands, or every separating complete band on the cover, both minima are \(3p+q\) precisely when for each sphere \(i\) there is an axis \(v_i\ne0\) with
\[
      [z\mapsto v_i\times z,A_i]=0,\qquad
      \operatorname{im} C_i+\sum_{j\ne i}\operatorname{im} B_{ij}
                                      \subset \mathbb R v_i .
                                                               \tag{LA6}
\]
Otherwise the same exclusions as in LA hold. The result does not classify higher-rank couplings between sphere factors.

For sufficiency all couplings are products of commuting axial weights or torus frequencies. Product labels and descent in LA3 apply with \(p\) degree and \(2p\) weight coordinates. The orbit embedding and monomial bound likewise give \(3p+q\). In the separating-band argument use one opposite-side Casimir per factor.

**Recovering an individual Casimir.** Write \(Y_r\) for the full left-invariant product frame of round sphere and unit torus fields, and \(K\) for the constant cometric matrix, so \(L=-\sum K_{rs}Y_rY_s\). In the orbit embedding \(f\) of LA1 put \(U_{r\nu}=Y_r f_\nu\). The determinant of \(UU^\mathsf T\) is a positive constant. The pullback metric of \(f\) on the cover is right-invariant by equivariance, so its volume relative to product Haar volume is constant. Thus the entries of
\[
                   h=K^{-1}(UU^\mathsf T)^{-1}U
\]
are invariant polynomials. Since \(hU^\mathsf T K=I\), the product rule gives
\[
       \sum_\nu M_{h_{r\nu}}[L,M_{f_\nu}]
                   - M_{\sum_\nu h_{r\nu} Lf_\nu}=-2Y_r .
\]
Consequently the individual round Casimir \(\mathcal C_j=-\sum_{r\text{ in }j}Y_r^2\) and each fixed polynomial in it are implementable by bounded-step lists on any prescribed finite block calculation. The measured factors do not depend on the input degrees, although the spectral interpolation coefficients may.

**Activating one adjacent factor.** Restricting to one sphere and the torus with all other spins zero gives LA for each \(A_i,C_i\). On the quotient use functions invariant under the projections of \(\Gamma\) to the relevant factors. Hence assume each \(A_i\) scalar or axial. For an edge \(B_{ij}\ne0\), write \(B_{ij}=w_i w_j^\mathsf T\) with directions specific to that edge. Keep sphere \(i\) as the large spin, set torus frequency zero and put all spheres except \(i,j\) in degree zero.

Suppose \(A_i\) is axial with \(w_i\) transverse. At \(j\) fix a positive even degree \(d\) containing a full spin copy invariant under the projected finite group. Choose a normalized highest-weight vector \(v\) there for \(w_j\cdot J_j\) with eigenvalue \(\sigma\ne0\), writing \(J_j\) for the triple of angular operators at \(j\). Use the central axial weight \(u\) at \(i\) of degree \(2r\), initially with \(j\) constant. Multiplication by \(v\) puts the state into \(u\otimes v\). In the activated block the operator is
\[
        H_i\otimes I+ I\otimes H_j
                        +2(w_i\cdot J_i)\otimes(w_j\cdot J_j),
        \qquad H_s=J_s^\mathsf T A_sJ_s .
\]
In the axial weight ordering at \(i\) it is block tridiagonal. The outermost component reached in \(n\le r\) powers on \(u\otimes v\) is a nonzero scalar multiple of \((w_j\cdot J_j)^n v=\sigma^n v\), because each factor must move the \(i\)-weight. The arbitrary term \(H_j\) has no effect on this component. Hence at least \(r+1\) distinct energies see the activated vector.

To return, multiply by \(\bar v\) and project the \(j\)-factor to constants. After multiplication only degrees through \(2d\) occur, so this operation costs a fixed number of steps using
\[
                \prod_{h=1}^{2d}\left(I-\frac{\mathcal C_j}{h(h+2)}\right).
\]
The result on the activated block is the partial inner product against \(v\) with normalized Haar probability. Then project the \(i\)-factor to its simple central line by its original energy. Normalizing each output by the corresponding projection length gives (LA5), with forward activation and adjoint return in place of the opposite shifts of LA2. This rules out transverse edges even when both ends violate alignment.

**Two directions meeting a scalar factor.** We may now assume each incident edge at an axial factor is aligned there. At a scalar factor \(i\), every nonzero incident direction can be switched on separately to give a nonzero linear term along that direction. For a torus column use the pure frequency of LA2. For an edge \(ij\) use the preceding fixed vector \(v\) at \(j\), now also an eigenvector of \(H_j\) since \(A_j\) is scalar or aligned. No other neighboring factor is active. The resulting invariant copy carries a scalar plus a nonzero multiple of \(w_i\cdot J_i\).

If two directions are not parallel, use the highest-weight vector in the first activated copy as input. Switch to the second copy by deactivating the first auxiliary state and then activating the second. Deactivation is the opposite character shift for the torus or the partial inner product above for a sphere. This switch is the identity on the \(i\)-spin, and the reverse switch is its inverse on these copies. The endpoint tridiagonal argument of LA2 gives all \(l+1\) observed target energies and the exact return (LA5) with bounded-step lists. There is no simultaneous activation, so any edge between the two neighbors is immaterial. This proves (LA6).
