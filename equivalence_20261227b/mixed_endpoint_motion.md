# A multiscale rank restriction on the two-clock radial device

[TR](mixed_two_radial.md) controls the number of individual coefficients of observable size through a given energy. This note gives a complementary bound, summing stable ranks over many radial ranges. It applies even when the individual coefficient count of TR is \(o(E)\) at every fixed amplitude exponent. It uses only edges of the **listed products** and does not require that unused neighboring slots or all intermediate auxiliary edges have bounded displacement. It concerns the specific [MD](mixed_device.md) radial device and its common changes of basis. It does not prove an obstruction for every possible realization.

## 1. Rank on a single radial layer

Use the two generators \(\sigma_1,\sigma_2\), the high indices \(i\), termination depths \(L_i=Bq+(B+1)i\), and [the radial polynomials](mixed_device_radial.md) of MD at a fixed sufficiently large auxiliary cutoff. The listed steps are the products \(D^*D\) of MD Section 7. In the high coordinates each listed step is therefore a product of finitely many \(J'_a\) times a nonzero scalar. Assume every nonzero entry of such a product has displacement at most a fixed constant between representative slots. Assume bounded multiplicity of the placement, and for the prescribed input \(z\) assume
\[
             \|\mathbf1_{\operatorname{dist}>D}Qz\|_2\le C e^{-\delta D}
                                                                  \tag{MR1}
\]
about one fixed center. In a proposed placement with polynomial volume this follows already from the pointwise estimate (R1) of TR by summing over shells. In the conditional laws of MD it follows from (MD2) and exponential stationary mass tails. Only these fixed representation hypotheses will be used.

Take scales \(E\) in a finite set \(\mathcal E_D\) with consecutive ratio at least 4, and
\[
            \sqrt D\le E\le D .
\]
Assume that all input indices of energies \([E/2,5E]\) satisfy \(i\ge c_1 E^2\), as for the full high eigenbasis of a fixed four-manifold. At each scale choose polynomially many mixed sums \(s_l\) of listed times with at most \(C_1 D\) factors. Define \(r_E(D)\) as the number of singular values at least \(e^{-C_2D}\) of
\[
                 (z_i e^{-s_l\lambda_i})_
                    {\,i:\lambda_i\in[E/2,5E],\,l},              \tag{MR2}
\]
using fixed common constants and a fixed polynomial bound on the number of columns. The lists of sums may differ between scales. Denote the slot count in the root ball of radius \(s\) by \(V(s)\).

**Theorem MR.** There are constants \(A,c>0\), independent of the sets of scales and the large integer \(D\), such that
\[
                       V(AD)\ \ge\
                          cD\sum_{E\in\mathcal E_D} E^2 r_E(D).
                                                                  \tag{MR3}
\]

**Proof.** For each \(E\) use all integer radial levels \(m\) in \([c_3 E^2,2c_3 E^2]\) which are not termination depths. Choose the fixed \(c_3>0\) small enough that all indices in (MR2) are active at those levels, by the lower index bound. There remain \(\gtrsim E^2\) levels since the terminations are separated by \(B+1\ge3\). These ranges are disjoint across scales.

The columns \(QK_{s_l}z\) in the zero-angular part of level \(m\), before applying its unitary row transformation, have entries
\[
                     F_i P_m^0(\rho_i^2) z_i e^{-s_l\lambda_i}.
\]
Here \(K_s\) denotes diagonal heat on the high indices. The factors \(F_i\) are bounded below, and the radial zero estimate preceding (D6) gives \(P_m^0(\rho_i^2)\ge p_m/2\) on the selected indices. Since \(p_m=\epsilon e^{-\alpha\sqrt m}\), the product of these factors is at least \(c'e^{-C'E}\). Restricting to the selected input coordinates before the unitary gives a lower bound on the full Gram form. Consequently the level matrix has at least \(r_E(D)\) singular values above \(e^{-C_4D}\) for a fixed \(C_4\).

The same columns are products of the listed high transitions on \(Qz\) by the intertwining. They are contractions with propagation \(O(D)\). By (MR1) their tails outside a large fixed multiple of \(D\) have combined operator norm less than \(e^{-C_4D}/2\), even with the polynomial number of columns. Thus at least \(r_E(D)\) zero-angular slots at this \(m\) are inside that ball.

## 2. Angular propagation by the actual products

Choose any one listed time. Its high action is a product of \(l=4(k_1+k_2)\ge4\) factors \(J'_a\) times a nonzero scalar, with \(4k_1\) copies of the first coordinate and \(4k_2\) of the second. Consider its block from cosine degree \(h\) to cosine degree \(h+l\) at the same level \(m\), using \(h+l\le m\). At degree zero use the constant. To achieve this angular change each individual factor must increase degree by one. During such moves the radial level can only stay fixed or increase. Hence any contributing path ending at \(m\) must stay at \(m\) throughout. There is no boundary correction there by the choice of \(m\).

At each such move from radial polynomial degree \(k=m-h\) the radial coefficient is
\[
           \int P_k^h(t)P_{k-1}^{h+1}(t)t^{h+1}\,d\mu(t)\ne0 .
\]
It is the ratio of the leading coefficients of \(tP_{k-1}^{h+1}\) and \(P_k^h\), by orthogonality in \(t^h d\mu\). The angular factor over all \(l\) moves is the highest-degree cosine coefficient of the input cosine times \(\cos^{4k_1}\theta\sin^{4k_2}\theta\). This is nonzero by the Fourier expansions, including at \(h=0\). Thus the tested block is a nonzero scalar identity on all active row slots. Conjugation by the same row transformation on each degree leaves it unchanged, including the auxiliary complement.

Each of the counted zero-angular slots can therefore reach \(\gtrsim D\) different slots of this radial level by repeating the actual step up to a fixed small multiple of \(D\) times, since \(m\ge c_3D\). Different initial row indices yield disjoint slots by the identity block. Their displacements from the root are \(O(D)\). Counting over the disjoint radial ranges proves (MR3). \(\square\)

## 3. Strict separation from the individual count test

We give an abstract high input with the counting and decay assumptions of the radial device. This is an example for the device, without a claim that the diagonal spectrum and vector are Laplace data of a manifold. Choose \(\lambda_i=R_*+\sqrt i\) at a fixed large auxiliary cutoff \(R_*\). Use listed times \(1,\sqrt2\). Take \(N\) on a very rapidly increasing integer sequence, for instance \(N=2^{2^j}\) with \(j\) sufficiently large. For each such \(N\) put
\[
       D=\lceil N^{1+1/50}\rceil,\qquad
       E=16^h N,\quad 0\le h\le\lfloor\sqrt{\log N}\rfloor,\qquad
           T=D/E,\quad n=\lfloor T^2/4\rfloor .
\]
The scale lists are disjoint, \(T=N^{1/50+o(1)}\to\infty\) uniformly, and \(\sqrt D\le E\le D\). At each \(E\) choose \(n\) distinct integers \(q\in[E,2E]\) and mark the inputs \(i=q^2\). Set \(z_i=e^{-\sqrt{\lambda_i}}\) on the marked inputs and \(z_i=e^{-i^2}\) elsewhere. These tails are smaller than any inverse power of energy. The number marked through \(E'\) is \(O((1+E')^{1/10})\), since the count in the entire list starting at \(N\) is \(O(N^{1/25})\) by geometric summation. Therefore
\[
           \#\{i:\lambda_i\le E',\ |z_i|\ge e^{-A E'}\}
                                    =O_A(\sqrt{1+E'})=o(E')
\]
for every fixed \(A>0\). The obstruction (R2) of TR alone does not apply.

For each \(E\) choose \(n\) sums of \(1,\sqrt2\) with both integer counts in \([\lceil T\rceil,\lfloor2T\rfloor]\). They have length \(O(T)\) and gaps at least \(c/T\) by the norm of a nonzero integer combination of \(1,\sqrt2\). At the \(n\) marked inputs the energies have gaps at least one. The resolvent-free inverse bound in [JI, Section 1](five_joint_filters.md) gives
\[
       \left\|(e^{-s_l\lambda_i})_{i,l}^{-1}\right\|
                \le n e^{C T E}(n-1)!(C'T)^{n-1}
                \le e^{C''D}.
\]
Indeed comparison of the normalized exponential determinant with a deleted-row and deleted-column minor costs at most \(e^{C T E}\), since the largest time times the energy span and the largest energy times the time span are both \(O(TE)\). Restoring the Vandermonde factors costs the displayed factorial and spacing bound after discarding the other factorial denominators. This uses the proof of JI with \(TE=D\), which can greatly exceed \(n\). The remaining logarithmic cost \(O(n\log D)\) is \(o(D)\). Including the marked \(z_i\)'s costs only \(O(\sqrt E)\) more in the exponent.

Thus \(r_E(D)\ge n\) at common fixed bounds. Substituting in (MR3) gives \(V(AD)\gtrsim D^3\sqrt{\log D}\) on this sequence. In particular the multiscale restriction is independent of the one-scale count obstruction for radial devices.

## 4. Smooth inputs satisfying the multiscale condition

For a smooth application one can choose the metric of [EC3](mixed_endpoint_cubic.md) for \(1,\sqrt2\) with the following extra property. At each of its retained stages \(R\), write \(N=\lceil e^{R^{1/3}}\rceil\) and replace the packet in EC3 Section 4 by the simultaneous sum of the packets of MA Section 3 at all frequencies
\[
                        N_j=4^j N,\qquad
                         0\le j\le\lfloor\sqrt{\log N}\rfloor .
\]
Use the same normal charts, a single scalar perturbation parameter, and the common amplitude \(\eta=N^{-a+1/4}\). At the given induction stage \(a\) is fixed before increasing \(R\). The largest frequency is \(N^{1+o(1)}\) and the number of terms \(N^{1/16+o(1)}\). The coefficient changes through order \(a-1\), including the divergence cancellation, are \(O(N^{-11/16+o(1)})\), and on the fixed complex disk of that stage the smaller required chart norms tend to zero. The nonlinear remainder relative to \(\eta\) is \(R^{O(1)}N^{-a+3/8+o(1)}\).

At each \(N_j\) the narrow gaps of MA have order \(N_j^{3/2}\), and different scales have gaps of order the larger squared frequency. The residuals of individual carriers are at most \(N_j R^{O(1)}\). Thus the overall leakage from other packets relative to \(\eta\) is \(R^{O(1)}N^{-7/16+o(1)}\), and the background term costs \(R^{O(1)}N_j^{-a}/\eta\). These are negligible compared with every fixed inverse power of \(R\). Repeating MA's group estimate gives a uniform lower bound \(c\eta N_j^{-2}R^{-C}\) after projecting \(f^2\) to any one of \(\lfloor N_j^{1/16}\rfloor\) group windows, by using \(v=f\). The exponent in its reciprocal is \(O_a(R^{1/3})\) at the fixed induction stage, so the bound is strictly above \(e^{-\sqrt R}\) for all sufficiently large choices there. The original packet at \(N\) still gives the full moving-subspace estimate required in EC3. All new tests are finitely many open conditions at the chosen stage. They hold for the entire real packet interval, so the single-line determinant transfer and the summable losses of EC3 are unchanged.

For the resulting metric use the full high eigenbasis in MD. Take \(D=\lceil N^{2+1/50}\rceil\), \(E=N_j^2\), \(T=D/E\) and \(n=\lfloor T^2/4\rfloor\). Uniformly, \(T=N^{1/50+o(1)}\) and \(n\ll N_j^{1/16}\). From \(n\) different windows at scale \(E\) choose one eigenindex each with
\[
               |z_i|=|\langle f^2,\phi_i\rangle|\ge c E^{-1} e^{-\sqrt R}.
\]
Indeed the fixed primary correction is absent at these energies by (FE7), and \(O(E^2)\) eigenvectors occur through \(5E\). The indices are \(\gtrsim E^2\) by the Weyl lower bound, and the chosen energy gaps are \(\gtrsim E^{3/4}\). The same mixed sums and inverse estimate as in Section 3 apply. Thus \(r_E(D)\ge n\), and the resulting lower bound in (MR3) is again \(\gtrsim D^3\sqrt{\log D}\) on an unbounded sequence.

This smooth application uses a different metric property from TR. The main extra inference here is the requirement on the sum of ranks over energy scales, which continues to detect the sparse abstract example even when the earlier individual count condition holds. Neither obstruction applies directly to an arbitrary realization without the stated common radial and angular structure.
