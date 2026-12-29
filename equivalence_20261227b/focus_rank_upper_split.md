# A two-part spectral test for three-dimensional scalar realization

## 1. The test

Take a closed connected smooth four-manifold with probability volume and a complete first band \(\operatorname{span}\{1,f\}\) with one normalized nonconstant mode. Use the projected pair space
\[
        \mathcal H=\bigoplus_\lambda Z_\lambda,\qquad
         Z_\lambda=\Pi_\lambda\operatorname{span}\{1,f,f^2\},
          \qquad A=\Pi_\mathcal H M_f|_{\mathcal H} .
\]
Apart from the finitely many observed lines, all nonzero \(Z_\lambda\) are one-dimensional. All energies, the energy projections and \(A\) on this space are intrinsic to the records through five, by the propagated pair Gram argument of [FM](five_mixed_lower.md). For large \(R\) put
\[
 d_\mu(R)=\|\Pi_{Z_\mu} A\,\Pi_{<R}^{\mathcal H}\|,\qquad
 \Pi_{<R}^{\mathcal H}=\sum_{1+\lambda<R}\Pi_{Z_\lambda},
                             \qquad 1+\mu\ge R .
\]
The norm may equally be taken as Hilbert–Schmidt, since the output is a line.

**Theorem SP.** Suppose for some fixed \(C,a>0\) and an unbounded sequence of \(R\) the counting test
\[
    \#\{\mu:R\le1+\mu\le T,\ d_\mu(R)>e^{-T}\}
                         \le C R^a(1+T)\qquad(T\ge1)               \tag{SP1}
\]
holds. Then for any finite positive time list of rational rank two the entire mixed comparison through five observations has a realization on the full lattice \(a_{\rm site}\mathbb Z^3\) at any given spacing \(a_{\rm site}>0\). The common low labels have finite image. The transitions commute on the whole space, are reversible and positive semidefinite, have the full cutoffs, all nearest-neighbor pairs and loops, bounded jumps and a common floor on positive entries.

The difference from [TS](mixed_two_sparse.md) is the restriction \(1+\mu\le T\) in (SP1), at the same time as the amplitude requirement. This permits, for instance, a sparse set of at most order \(E\) levels through \(E\) on which there is **no** hypothesis on the size of the columns beyond their automatic smooth tails. The complementary list may contain order \(E^2\) levels provided its column rearrangement is exponentially small at rate at least inverse-polynomial in \(R\). The interaction **between** the two lists may be arbitrary. In particular it need not be small, of finite rank, or supported on nearby energies. The scalar hypothesis is used to realize the complete high-high matrix across the split by elementary two-by-two compressions.

No assertion is made that (SP1) holds universally. Section 5 explains its exact relationship to the two separate list conditions. At rank \(r\ge2\) the identical proof with \(r\) path variables gives \(n=r+1\).

## 2. Splitting a single measured matrix across two different path systems

Here is the matrix fact used at the common terminals.

**Lemma SP-L.** For separable real Hilbert spaces \(H_1,H_2\), let \(T\) be self-adjoint on \(H_1\oplus H_2\), with \(\|T\|\le1-\delta\), \(0<\delta<1\). There are isometries \(O_i:H_i\to\ell^2(\mathbb N)\) such that \(T\) is the compression under \(O_1\oplus O_2\) of a direct sum of two-by-two real symmetric contractions acting on matched coordinate pairs. Only finitely many different matrices are needed, with their number bounded in terms of \(\delta\). Given ordered orthonormal bases \(e_j^{(i)}\) and at most \(q\ge1\) prescribed vectors in each \(H_i\), the images of these vectors can be confined to the first \(C_\delta q\) positions and the images of the basis vectors to the first \(C_\delta(q+j)\) positions in each list. These bounds apply also to finite input dimensions by zero padding.

**Proof.** Dilate \(T_0=T/(1-\delta)\) to the symmetric orthogonal matrix
\[
       J=\begin{pmatrix}T_0&\sqrt{I-T_0^2}\\
                        \sqrt{I-T_0^2}&-T_0\end{pmatrix}.
\]
Regroup the two copies into \(K_1\oplus K_2\) with \(K_i=H_i\oplus H_i\), preserving the identification of each original input with its own part. In this regrouping write \(J=\left(\begin{smallmatrix}D&Z\\ Z^*&E\end{smallmatrix}\right)\). Then
\[
           D^2+ZZ^*=I,\qquad E^2+Z^*Z=I,\qquad DZ=-ZE .
\]
The subspaces \(\ker Z^*\) and \(\ker Z\) reduce their respective diagonal operators, on which these are signed identities after splitting the signs. On the complementary spaces identify the second with the first by the unitary part of the polar decomposition of \(Z\). The resulting cross entry is \(\sqrt{I-D^2}\). Since the cross entry has dense range and commutes with \(D\), the other diagonal entry becomes \(-D\).

Thus on this part \((1-\delta)J\) has blocks from the matrix-valued function
\[
                   (1-\delta)\begin{pmatrix}
                    t&\sqrt{1-t^2}\\ \sqrt{1-t^2}&-t
                                  \end{pmatrix},
                           \qquad -1\le t\le1 .
\]
The two traceless coordinates lie in the disk of radius \(1-\delta\). A finite regular polygon inscribed in the unit circle contains that disk. Use measurable barycentric coefficients \(p_l(t)\) for its vertices, for example the first triangle containing the point in a fixed triangulation. Let \(C_l\) be the associated real symmetric contractions of size two. Applying \(p_l(D)^{1/2}\) to both coordinate spaces, then taking the orthogonal sum over vertices, gives an isometry on each part. The compression of the direct sum of \(C_l\otimes I\) is exactly the displayed function of \(D\) by the spectral theorem. The two kernels can use separate copies with only one part occupied, and the corresponding signed constants multiplied by \(1-\delta\). This construction uses no approximation of the target matrix.

In each summand with a common multiplicity space choose its orthonormal coordinates adapted to the successive spans of the two prescribed lists, then of the two original bases in alternating order. Use their images under the maps just constructed from \(H_1,H_2\). One may discard unused directions by restricting each common multiplicity space to the closure of those spans. The first \(2q\) coordinates suffice there for both initial lists, and the first \(2q+2j\) for both \(j\)-th basis vectors. The transformations preserve the two-by-two blocks because the basis change on both sides is the same. Interleave the positions from the bounded list of summands. This proves the support estimates. \(\square\)

For scalar bounds \(a_-<a_+\) the same conclusion holds for a self-adjoint \(T\) with spectrum a fixed positive distance inside \([a_-,a_+]\), with \(C_l\) now having spectra in this interval. Rescale affinely to the preceding norm bound, apply the lemma, and undo the affine rescaling.

## 3. Two coefficient lists, one local high compression

Use the positive generator list of [FMU Section 1](five_mixed_upper.md), \(\tau_1,\tau_2\), giving the original finite times as nonnegative integral sums. Use the low and primary splitting of [FE Sections 2–3](five_max.md) adapted to the active high space as in [FMA](five_mixed_active.md). For clarity, at a cutoff \(R\) we take the full smooth low spectral space at \(1+\lambda<R\), and only the active high space at larger levels. The shells for the masks use \(2^jR\le1+\mu<2^{j+1}R\), \(j\ge0\), with the initial angle at \(j=0\). All estimates only need the ratios of the boundaries. This choice permits arbitrary real cutoffs in (SP1).

For an inactive low input give the root the unmodified smooth primary entries and use zero secondary cross vector. For active ones take the projected prescriptions (FE7). The full low heat sum remains available for the density estimate. All measured pair products are in the low plus active high space and the fifth comparison needs compression only on \(\mathcal H\). Writing \(\mathcal Z\) for the prescribed secondary cross vectors, we have a common polynomial count \(q\le C R^2\), and
\[
            |z_\mu|\le C' d_\mu(R),\qquad
            \|z\|\le C_L R^{-L}\quad(z\in\mathcal Z,\ L>0).       \tag{SP2}
\]
Indeed (FE7) multiplies the active low-to-high entries by uniformly bounded scalars. For unobserved low inputs the first high block cancels and thereafter the energy ratio is at least two, allowing the rapid separated-energy estimate (FE2). For the observed pair the estimate follows from smoothness.

Partition the high energies into
\[
   \mathcal I_1=\{\mu:d_\mu(R)>e^{-(1+\mu)}\},\qquad
                     \mathcal I_2=\{\mu:d_\mu(R)\le e^{-(1+\mu)}\}.
\]
Below shifted energy \(T\), the first set numbers at most \(CR^a(1+T)\) by (SP1). On the second set \(d_\mu(R)>e^{-s}\) implies \(1+\mu<s\), so that
\[
                  \#\{\mu\in\mathcal I_2:d_\mu(R)>e^{-s}\}
                                      \le C R^a(1+s).
\]
Order \(\mathcal I_1\) by energy. On \(\mathcal I_2\) alternate the energy list and the list of positive \(d_\mu(R)\) in nonincreasing order, omitting repetitions. Each item in either list occurs by twice its original position. Using Weyl counting, (SP2), and enlarging a polynomial \(P_R\) in \(R\) as necessary, the two resulting lists satisfy
\[
\begin{array}{ll}
     \mathcal I_1: & \lambda_j\ge c(R+j/P_R),\\
     \mathcal I_2: & \lambda_j\ge c(R+\sqrt j),\qquad
       \|\mathbf1_{\{j>J\}}z|_{\mathcal I_2}\|
                          \le C_L R^{-L}e^{-cJ/P_R}.
\end{array}                                                        \tag{SP3}
\]
Here \(\lambda_j\) is the energy at position \(j\) of the respective list. For the last estimate sum the squared coordinate bound \(C'e^{-c'j/R^a}\) geometrically, then take the geometric mean with the full norm estimate of (SP2). The polynomial loss is absorbed by increasing \(L\). Take \(P_R\ge q+1\) throughout.

Let \(B=V_0^{-1}(A_H-U_0 A_H U_0)V_0^{-1}\) denote the secondary high target of (FE6), where \(A_H\) is the compression to the active high space. It can be made uniformly close to \(A_H\) by using a sufficiently gradual primary taper and sufficiently large \(R\). This follows from the neighboring block estimate of (FE6) and the rapid Hilbert–Schmidt tail on nonadjacent blocks as in FMU Section 4.1. Write \([a_-,a_+]=\operatorname{conv}f(Y)\), with \(a_-<0<a_+\). The spectrum of \(A_H\) is in that interval. For the small positive \(\delta\) of FE the interval \((1+2\delta)[a_-,a_+]\) has a fixed strict margin around it. Fix a smaller positive margin so that whenever a positive diagonal \(F\le I\) has \(\|F^{-1}\|\le1+\epsilon_1\), for a sufficiently small fixed \(\epsilon_1\), the matrix \(F^{-1} B F^{-1}\) still has the required smaller margin in the enlarged interval. All these choices can be made before \(R\) and before determining \(F\). Consequently the prefix constant of Lemma SP-L for this spectral interval can also be fixed in advance.

### Different path profiles

Run the product paths and terminal coordinate changes of FMU Sections 2 and 4.2 **separately on the two lists**. Both use two path directions, the common small motion scale \(\eta=e^{-\min(\tau_1,\tau_2)R/4}\), and the same ending schedule \(l_j=C_1 j+C_2(q+1)\), chosen sufficiently long for the fixed prefix bound of the preceding paragraph. On the first list use
\[
         p_0=1,\qquad p_v=\epsilon_0 P_R^{-1/2}
                                 e^{-\alpha v/P_R}\quad(v\ge1).
\]
On the second list use
\[
         p_0=1,\qquad p_v=\epsilon_0 e^{-\alpha\sqrt v}
                                                   \quad(v\ge1).
\]
The first list has \(\sum_{v\ge1}p_v^2\le C_\alpha\epsilon_0^2\), and likewise the second. For large \(R\) the path drops in (U3)–(U4) of FMU are uniformly exponentially small. In detail the first drop bound is
\[
       C_\alpha\epsilon_0^{-2}l_jP_R
                    \exp[-c(R+j/P_R)+2\alpha l_j/P_R] ,
\]
which is at most \(C'e^{-c'(R+j/P_R)}\) for \(\alpha\) sufficiently small since \(q+1\le P_R\) and \(P_R\) is polynomial in \(R\). On the second list the bound is \(C'e^{-c'(R+\sqrt j)}\) by (SP3), \(q=O(R^2)\) and the original FMU recurrence. The lengths are chosen before \(\alpha\), and after \(\alpha\) we take \(\epsilon_0\) sufficiently small for the product \(F_j\) of normalized terminal factors to give \(\|F^{-1}\|\le1+\epsilon_1\). The same choices work for all large cutoffs.

Now apply the affine version of Lemma SP-L to \(F^{-1} B F^{-1}\), using the two high lists as inputs and the restrictions of the vectors \(Fz\), \(z\in\mathcal Z\), as prescribed vectors. The resulting isometries \(O_1,O_2\) satisfy the support conditions (U5) of FMU. Apply the staggered adjacent QR layer construction separately, using the unused complement procedure there if the terminal isometries are nonsurjective. For a finite active list carry out its finitely many column eliminations and use the entire unused output complement for the infinite auxiliary paths. Zero inputs on this complement introduce no measured components. Empty lists can be omitted.

At terminal depth \((0,0)\) place the two slots of the same row number together and use exactly the local two-by-two measured matrix of Lemma SP-L. On every other slot use zero. These matrices can be diagonalized by orthogonal changes within their respective cells, conjugating the two motions by the same changes. Alternatively each is already a positive operator combination of the two scalar endpoints of the enlarged interval. The high compression is exactly
\[
              F (O_1\oplus O_2)^* \widehat T (O_1\oplus O_2) F=B ,
\]
where \(\widehat T\) denotes the simultaneous terminal operator. **No separate weight budget for the off-diagonal block is needed.** The two path recurrences never interact until the terminal measurement. In particular the two different profiles do not have to be made equal by changing energy or weights.

## 4. Three-dimensional localization and completion

Use the raw indices \(u\ge1,v_1,v_2\ge0\) for both lists, where \(u\) is the terminal row index transported to depth \(v=\max(v_1,v_2)\). The high motions are local with unit displacements in these indices. On both lists every slot can receive input only at indices \(j\) with \(v\le l_j\) and \(u\le C_3(j+q+1)+v\). This follows from the support of \(O_i e_j\), the adjacent layers and the removal of the ended columns. Consequently at a slot of raw radius \(s=\max(u,v)\), one must have \(j\ge c_3s-C_4(q+1)\).

On the second list the corresponding row has norm at most one and the tail estimate (SP3) gives
\[
                |(Q_2 z)_w|\le C_L R^{-L} e^{-c_4 s/P_R}
                                       \qquad(L>0).              \tag{SP4}
\]
For bounded \(s/P_R\) this uses just the full norm bound and \(q+1\le P_R\). On the first list write each radial factor as in (U4) of FMU, a constant normalizing factor times \(p_v\) times one plus an error \(O(e^{-c'(R+j/P_R)})\). The leading product of the two factors acts in each slice on the vector \(O_1(F z|_{\mathcal I_1})\) through the product of the first \(v\) layers. It is supported through \(C_\delta q+v\), while the profile provides \(e^{-\alpha v/P_R}\). The error product gains the exponential in \(j/P_R\) on the active columns and the row has norm at most one. Thus (SP4) holds also on the first list. The norm estimate is the same as in FMU Section 3 with the rescaled first profile, and uses no inverse bound for the conditioning of the seed family.

Use ordinary cubic tiles in the three coordinates of side \(\lceil C_5 P_R\rceil\), translating their integer indices one step to avoid the root. The common terminal rows of the two lists always belong to the same cell. All motions connect only equal or neighboring cells, and the number of slots per cell is polynomial in \(R\). Choose \(C_5\) large enough for the decay in (SP4) to absorb the inverse square-root cost of the cell masses in FE. After a polynomial loss for taking the cell norm, FE14 follows by increasing \(L\).

The low perturbation and root laws of FE now apply, and the secondary cell law uses the enlarged scalar interval just obtained. All high motion norms are at most \(5\eta\). They commute as in FMU on the full slot space because the two groups are separate directions of the direct sum and the matched terminal changes were common orthogonal conjugations. The uniformly positive heat minimum absorbs the high corrections at a single sufficiently large \(R\). The product of two observed factors has its correct projection and common killed defect. The multiplier compression on the entire active pair space follows from the low third tensor, the active low-high cross equations and the exact correction \(B\). Mixed words through five follow by transporting both outer pairs and compressing the middle factor. Powering and composing the commuting generators, and using the equal-size finite conditional lists on each lattice cell as in FMU, gives every assertion of SP. The identical proof uses \(r\) paths instead of two for a list of rational rank \(r\), with the final slot count still a fixed polynomial in \(R\). \(\square\)

## 5. Strength of the condition and a placement converse for MD

At a fixed low cutoff, (SP1) is equivalent, up to constants, to partitioning the high directions into one list with linear energy count and one with exponential rearranged \(d_\mu(R)\). The proof from (SP1) is the explicit partition in Section 3. Conversely count the first list through \(T\) and the second by threshold \(e^{-T}\). The same argument preserves polynomial dependence on the low cutoff. The criterion permits much slower coefficient decay in the first list than a pure exponential rearrangement, and much larger energy counts in the second than in the first.

There is a useful distinction between (SP1) at one scale and its asymptotic use in SP. The endpoint support theorem [TR](mixed_two_radial.md) applies to the original MD square motions, not to arbitrary realizations. For any fixed prescribed cross vector \(z\) satisfying the locality bound (R1), its necessary count at \(n=3\) is
\[
          \#\{i:\lambda_i\le T,\ |z_i|\ge e^{-A T}\}
                                      =O_A(1+T) .
\]
For active low indices beyond the primary taper, the vector (FE7) is exactly the corresponding column of \(A\). At a fixed cutoff finitely many columns control \(d_\mu(R)\) by their Euclidean norm. If all their TR bounds hold, the joint count (SP1) follows at this cutoff with a cutoff-dependent coefficient. A polynomial bound on this coefficient along large cutoffs is sufficient for the new construction. This implication does not claim necessity of SP for all common chains. It identifies a counting threshold appearing separately in an old assembly obstruction and in a positive construction with genuinely different profiles.

In the cyclic setting of [TE](mixed_two_escape.md), the remaining unresolved regime includes data with a superlinear number of incoming coefficients above \(e^{-T}\) among energies through \(T\). In particular (SP1) does not remove the obstruction exhibited by the [volume tests](lead_mixed.md) used there. Nothing in the lemma on two scalar colors chooses a decomposition satisfying (SP1) for arbitrary four-dimensional data.

## 6. Several letters with a small off-diagonal block

For a larger complete observed band, replace the quantity \(d_\mu(R)\) by the Hilbert–Schmidt sum over all observed nonconstant multipliers as in (S1) of [TS](mixed_two_sparse.md). Keep (SP1) with this quantity. Use all active directions at each energy, in the same part of the split. Their multiplicities have the common bound \(\dim\operatorname{Sym}^2 V\), so (SP3) and the path profile estimates persist, changing only constants. Let \(A^p\) be the true compressions to the active pair space and let \(\Pi_1,\Pi_2\) project onto the two lists of high directions just used.

**Corollary SPm.** If in addition
\[
                        \max_p\|\Pi_1 A^p \Pi_2\|\longrightarrow0
\]
along the chosen sequence, the same three-dimensional conclusion holds for two independent generators. A sufficiently small fixed bound, depending on the positivity margin and number of probes, is enough. This hypothesis concerns the smooth multiplier across the split, with no small-norm requirement on its two diagonal blocks.

Only the terminal step changes. Fix the constants \(\delta,\kappa>0\) of FE with \(\pm\kappa e_p\in\mathcal C=\operatorname{conv} f(Y)\), and choose a small fixed \(t>0\) with
\[
                               (1-t)(1+2\delta)>1+\delta .
\]
Let \(m\) be the number of nonconstant probes. The target tuple \(T^p=F^{-1} B^p F^{-1}\) can be made uniformly as close as desired to \(A_H^p\) by the angular width and the terminal normalizations. Consequently each diagonal tuple \(T^p_{aa}/(1-t)\), \(a=1,2\), has a finite positive operator representation with a fixed alphabet in \((1+2\delta)\mathcal C\). Use the finite convex polytope for the genuine compression and the positive reserve for norm-small errors in [FU Section 2](focus_rank_upper_fibres.md). Also the cross matrices \(M_p=m T^p_{12}/(t\kappa)\) are contractions.

On the two lists take separate terminal isometries for the diagonal tuples using square roots of their effects, with amplitude \(\sqrt{1-t}\), occupying disjoint output positions. For each \(p\) the positive matrix
\[
                         \begin{pmatrix}I&M_p\\M_p^*&I\end{pmatrix}
\]
is a Gram matrix of two isometries into one common space, with cross inner product \(M_p\). On each side take its isometry with amplitude \(\sqrt{t/m}\). Put the symmetric two-by-two matrix with diagonal zero and off-diagonal \(\kappa\) on each matched row for coordinate \(p\), zero for the other probes. This realizes the required cross matrix and does not alter the diagonal. The Gram costs on each side sum to one. On every multiplicity space take output coordinates adapted first to the joint prescribed lists and then to the two ordered bases as in Lemma SP-L. Interleaving the fixed number of summands gives the same support bounds independently of \(R\). These local measurement tuples can be diagonalized in each cell since each pair has only one nonzero probe, and each diagonal-only output uses scalar labels. This proves the required terminal assertion, and Sections 3–4 finish the proof. \(\square\)

The smallness hypothesis in SPm is not needed in the scalar case. The scalar proof uses a special two-projection decomposition that does not require the simultaneous version of a symmetric unitary dilation for noncommuting matrices.

## 7. Finite checks and numerical conditioning

I tested the scalar two-part lemma on twelve symmetric contractions with list sizes \((4,4),(7,5),(3,6),(15,9)\) and zero, rank-one or unrestricted off-diagonal block. Normalize their norms to \(0.77\), dilate after division by \(0.8\), and use an inscribed regular octagon to carry the \(0.8\)-scaled two-by-two matrices. An initial numerical implementation that discarded diagonal eigenvalues within \(10^{-8}\) of \(1\) or \(-1\) lost genuine cross entries as large as \(10^{-5}\). That test was corrected by using the cosine-sine decomposition of a real orthogonal eigenbasis of the symmetry, padding the two parts to equal size and equalizing the two sign multiplicities. This computes \(\cos(2\theta)\) and \(\sin(2\theta)\) separately, avoiding recovery of tiny singular values by subtracting nearly equal numbers. The maximum residual over the reconstructed symmetry, the two Gram equations and the compressed matrix was \(1.2\cdot10^{-14}\) or less. The proof of Lemma SP-L works directly with the exact kernel and polar decomposition, independently of any threshold for numerical rank.

## 8. A smooth example separating the two counting tests

One can satisfy (SP1) while failing both the frequency count \(O(E)\) of the earlier \(h=1\) construction and the rearranged exponential condition (S2) of TS. Use the free half-period translation quotient of [FSI Section 4](four_sharp_inverse.md) with three different even, period-\(\pi\) log densities. For factors 2 and 3 use the local inverse of FSI Sections 2–3 with target tail \(y_j=\epsilon e^{-D j^4}\), \(j\ge3\), and the same negative initial target direction \(y_2<0\). The target is in the required weighted space, and with the tail sufficiently small relative to the initial direction the splitting sign is unchanged. Thus these factors have
\[
                 c e^{-Cj^4}\le |c_{2j}|\le C e^{-c j^4}.
\]
All first-mode conventions are those of FSI.

In factor 1 use a small positive multiple of \(\cos(2x)\) in the log density, giving the same strict first-mode splitting by the derivative in FSI. Now add independent even cosine frequencies \(2j\) for \(j\) sufficiently large, with coefficients uniform on \([-\epsilon e^{-\sqrt j},\epsilon e^{-\sqrt j}]\). The series converges smoothly and can be kept in the open splitting neighborhood. The estimate (J8) in [JW](five_joint_windows.md), applied on the even subspace, gives a uniform lower derivative \(c j^{-2}\) for \(c_{2j}\) along each frequency. Conditional on the other coefficients, the probability \(|c_{2j}|<e^{-2\sqrt j}\) is at most \(C\epsilon^{-1}j^2e^{-\sqrt j}\), summable. Fix a smooth realization with \(|c_{2j}|\ge e^{-2\sqrt j}\) for all sufficiently large \(j\).

Take the three metric constants near one avoiding the countably many coincidences of the sums of even-sector energies, and the fibre radius small, just as in FSI. The complete first band is again the unit and the product first probe \(F\). Its active high energies are indexed by triples \(\mathbf j\), with energies comparable up to constants to \(j_1^2+j_2^2+j_3^2\). Their number through \(E\) is comparable to \(E^{3/2}\). Each individual half-period translation negates \(F\) and leaves the square invariant. Thus the only odd direction for the descended translation in the pair space is the probe itself. Every high incoming norm \(d_\mu(R)\) is exactly the square coefficient magnitude \(\prod_i|c^{(i)}_{2j_i}|\), once both observed directions lie below \(R\).

The joint test through energy \(T\) and above amplitude \(e^{-T}\) permits \(j_1\le C\sqrt T\) and \(j_2,j_3\le C(1+T)^{1/4}\), by the smooth energy count and the two fast factor bounds. This gives (SP1). Without the energy restriction the count instead dominates \(c T^{5/2}\) at each fixed low cutoff. Indeed take \(j_1\) from its lower-bound threshold through \(c' T^2\) and the other two indices through \(c' T^{1/4}\), with \(c'\) sufficiently small. Each product exceeds \(e^{-T}\), and excluding finitely many initial indices does not affect this count. This proves failure of (S2). The example is designed to distinguish the two counting conditions. Its sign symmetry also makes RD applicable, independently of the new scalar matrix construction.
