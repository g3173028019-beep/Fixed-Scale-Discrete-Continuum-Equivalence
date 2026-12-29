# DGJ. Finite-order displacement with growing multiplicities

## 1. An upper law that counts dimensions inside labels

Use the exact smooth heat protocol of [DZ](depth_size.md) for one prescribed positive step or all steps in a fixed compact positive interval \(I=[t_0,t_1]\), with every mixed positive gap. Let the smooth space be \(Y\). A measure-preserving heat-intertwining submersion from a closed smooth manifold \(\widetilde Y\) onto \(Y\) may be used, with identity allowed. For instance one can work on a finite Riemannian cover. We use only the pullback isometry preserving multiplication and heat.

Suppose there is a real **or complex** orthonormal eigenbasis on \(\widetilde Y\) with labels \(z\in\mathbb N_0^h\), \(h\ge1\), satisfying the following two uniform estimates.

* Multiplication by each observed letter pulled back from \(Y\) connects labels at sup distance at most \(l\).
* The number of basis indices of one label \(z\) is at most \(C(1+|z|)^{d-h}\), where \(d\ge h\) and \(|\cdot|\) denotes sup norm.

No spectral size bound in terms of labels is required. For the unit one can use any fixed label, enlarging \(l\) for its finitely many neighboring entries when necessary.

**Theorem DGJ.** There are finite reversible comparisons through order \(N\ge4\) in every \(n\ge1\) at any prescribed positive separation, with \(O(N^d)\) sites, diameter \(O(N^{d/n})\) in spacing units, one fixed finite alphabet of observed labels, commuting positive semidefinite steps and entire closed cutoffs. The jumps in spacing units satisfy
\[
   A\le C'
    \begin{cases}
      N^{d/n-1},& n\le h,\ n<d,\\
      (1+\log N)^{1/n},&n=h=d,\\
      N^{(d-h)/n},& n>h .
    \end{cases}                                                   \tag{DGJ1}
\]
For \(h=d\) this is the full [AP](../dcet21/audit_patch.md) upper bound, now valid also for complex bases and auxiliary covers. A bounded-size set of real and imaginary components suffices per complex basis element regardless of its conjugation pattern.

## 2. Low and high coordinates

Start with [AP §§4–5](../dcet21/audit_patch.md) for \(h\) type coordinates. We detail the changes. Use the finite spatial torus \(X=(\mathbb Z/M\mathbb Z)^n\), types \(u\in\{0,\ldots,T\}^h\), size \(t=|u|\), and the cells, mass balance and averaging matrices of AP. Require \(T\asymp 1+N\) with a sufficiently large coefficient. At \(n<h\) take \(M\asymp8T,\ M\ge8T\). At \(n=h<d\) use this same choice, so the post-merger stage is absent. At \(n=h=d\) use \(M\asymp T/(1+\log T)^{1/h}\) and at \(n>h\) use \(M\asymp C_1 T^{h/n}\) with large \(C_1\). All side lengths are rounded up to powers of two.

Let \(p_u\propto\delta^t\) be the type masses, \(E_*\) the projection by location, \(E_A\) the conditional average on a unit face by its coarsest cells, restricted to that face, and \(B_0\) the powered base motion of AP §5. There are constants independent of \(T\) such that
\[
 \|B_0|_{\mathbf1^\perp}\|<e^{-t_1\Lambda},\qquad
 B_0\ge c_0 I,\quad B_0\ge c_0 E_*,\quad B_0\ge c_0 E_A
                     \quad\text{entrywise}.
\]
The face proportions are \(p_u/\sum_{v\in A}p_v\). The head proportion at each location is \(p_0\), with \(p_0,1-p_0\) bounded below. Neighboring memberships on any one unit face have mass ratios at most \(\delta^{-1}\). These facts depend on the type dimension, never the dimension of an individual spectral label.

Use a fixed large energy threshold \(D>\Lambda\). Through \(D\) retain precisely the real low eigenbasis of \(Y\), including all observed functions. Above \(D\) use the realification of the given basis on \(\widetilde Y\). To realize this concretely on \(\widetilde Y\times\{-1,1\}\) with an independent uniform sign \(\rho\), replace a complex high function \(\phi\) and its imaginary multiple \(i\phi\) by
\[
           \operatorname{Re}\phi+\rho\,\operatorname{Im}\phi,\qquad
           -\operatorname{Im}\phi+\rho\,\operatorname{Re}\phi .
\]
Use the pullbacks of real low functions independent of \(\rho\). These coordinates are a real orthonormal system, since \(v\mapsto\operatorname{Re}v+\rho\operatorname{Im}v\) is a real isometry and real multiplication commutes with this map. In the real basis case omit the sign and the duplication. At high levels the matrices of observed multiplications are the realifications, hence have the same block displacement and bounded operator norms. At low levels we use only the physical subspace. The full physical pullback lies in the combined coordinate space. Compression onto these coordinates after multiplication gives exactly the physical product on a physical input. The omitted low directions cannot contribute there. This permits additional observed-size eigenvalues on the cover because they have been entirely removed.

Every retained low basis function has only finitely many high neighbors, since its pullback has finite spectral expansion and the given system is label finite with bounded displacement. Choose a fixed \(H_0\) larger than the heights of all such neighbors and the low pullback labels. Retain all high labels with \(|z|\le R=H_0+l(N+2)\). Take \(T\ge R+2\), increasing fixed constants for the profiles below. Physical products through \(N\) insertions stay in the retained coordinates, including after arbitrary positive heat steps. This follows by the low-neighbor condition and the original displacement for every high-to-high move.


## 3. Profiles and uniformly small perturbations on large blocks

Use the unit type profiles \(w_i\) of [D (9)](../dimensions_20261227/duality_max.md). Give every low function and every high index of height through \(H_0+l\) the profile \(w_*=(\sqrt{p_u})_u\). Then rotate along the shorter great-circle arc to the head vector \(e_0\) over a fixed integer length \(L>2l\), and keep \(e_0\) for another \(l\) heights through \(H_1=H_0+2l+L\). Beyond \(H_1\) use the tensor product, over \(1\le i'\le h\), of the unit profiles
\[
       \cos(\pi s/2)e_j+\sin(\pi s/2)e_{j+1},\qquad
       j+s=(z_{i'}-H_1)_+/L,\quad 0\le s<1.
\]
Their supports lie in the type cube. At type \(u\) the profile amplitude is \(\alpha_i=w_i(u)/\sqrt{p_u}\). An index is active when it has positive amplitude. On each step at heat time \(\tau\) its channel acts by \(e^{-\tau\lambda_i}W_i\), where \(W_i=B_0\) on the low indices and on high indices of height through \(H_0\). For the remaining profiles through the rotation use \(W_i=M_{\alpha_i} E_* M_{\alpha_i}\). From the head plateau onward use \(W_i=p_A M_{\alpha_i} E_A M_{\alpha_i}\) with \(A=\operatorname{supp}w_i\). The choice at the first head height may use the face formula since at that height a neighboring rotating input is tested at the head. For the reverse interaction the plateau prevents any non-head tensor input.

By the conditional proportions above, each \(W_i\) is a positive semidefinite contraction fixing \(\alpha_i\), dominated entrywise by \(C_0 B_0\) with a constant independent of \(D,H_0,L,T\). For any nonzero observed triple,
\[
               W_j\alpha_i=\langle w_i,w_j\rangle\alpha_j.
\]
This follows for \(B_0\) by constant ratios on both profiles, for the location average by head and nonhead constancy, and for a face by the stated proportions. On high-to-high neighboring labels \(z,z'\) the reciprocal inner product \(\omega_{zz'}\) differs from one by \(O_h(l^2/L^2)\) by the arc lengths. With a low neighbor it equals one.

At one cluster, restrict the high-to-high multiplication matrix \(T^p\) to the active high indices and prescribe the perturbation
\[
              E^p_{zz'}=(\omega_{zz'}-1)T^p_{zz'}
\]
on neighboring blocks, zero elsewhere. **The multiplier is constant on each pair of labels.** Each compressed block has norm at most \(\|f_p\|_\infty\) and each block row and column has at most \((2l+1)^h\) nonzero blocks. The ordinary Schur bound applied to the array of block norms gives \(\sum_p\|E^p\|\le C L^{-2}\), independently of every label multiplicity. Choose \(L\) large enough for (DZ2). This replaces any estimate by the number of scalar indices in a neighborhood.

Apply [DZ §2](depth_size.md) on the active coordinates over the auxiliary probability space of Section 2. The proof there uses orthonormality, boundedness and the smooth heat tail. The low approximations refer to points on \(Y\). For the high coordinates the squared suprema have a uniform summable majorant after the heat weights by the corresponding bound on \(\widetilde Y\), with a fixed factor for realification. Hence one may first choose \(D\) with the physical tail and \(C_*C_0\) times the auxiliary tail sufficiently small relative to the kernel minimum on \(Y\). Then choose \(\epsilon\) small enough for the low estimate, and finally choose \(L\). This order is independent of \(T\).

On the conditional means over the clusters use \(B_0\). On each active channel use the \(W_i\) above with its heat multiplier. Set the remaining action to zero. As in [D (17)](../dimensions_20261227/duality_max.md) these are commuting self-adjoint positive semidefinite stochastic matrices. In detail the absolute high contribution to an entry relative to the target conditional mass is at most
\[
 C_0 B_0(z,z')\Big(\sum_{i\in H}e^{-t_0\lambda_i}|Y_i(z)|^2\Big)^{1/2}
               \Big(\sum_{i\in H}e^{-t_0\lambda_i}|Y_i(z')|^2\Big)^{1/2}
\]
where \(z,z'\) here include the outcomes and the corresponding cluster arguments of \(B_0\) are understood. This is absorbed by the low kernel minimum by (DZ3). The constant action fixes the unit and the spectral gap gives the complete cutoffs, since every high index has energy above \(D\). The map \(1\mapsto1,\ \phi_i\mapsto\alpha_iY_i\) is isometric. The adjusted third tests (DZ2) give the reciprocal \(\omega_{zz'}\) on each nonzero high pair, canceled by the channel action. Physical multiplication followed by one step is exact on all required inputs. Thus every mixed word through \(N\) is correct.

## 4. Occupancy and placement

Only boundedly many labels are active on a cluster, and each has height \(O(1+t)\), with constants depending on the fixed profiles. Thus (DZ2) uses \(O((1+t)^{d-h})\) atoms there. In the \(n\le h\) geometry, for a fixed spatial address and a fixed dyadic scale \(q\) the number of merging clusters is \(O(q^{h-n})\) by [AP §4](../dcet21/audit_patch.md), with \(t\asymp q\). Therefore the cost at that scale is \(O(q^{d-n})\). The sum is \(O(T^{d-n})\) when \(n<d\), and \(O(1+\log T)\) when \(n=d=h\), including the post-merger residue count in AP. If \(n>h\), AP has bounded cluster occupancy and the atom count is \(O(T^{d-h})\). The fixed splits used for mass balance do not affect these bounds. Denote the corresponding upper count by \(B\). Fold the base cycles as in AP, duplicate masses to fill blocks of side \(\lceil B^{1/n}\rceil\), and keep the transition probabilities proportional to the splitting at the destination. The old support has uniformly bounded cyclic displacement. The new site count is \(O(M^nB)=O(T^d)\), the diameter is \(O(T^{d/n})\) in spacing units and jumps have order at most \(B^{1/n}\). This proves (DGJ1). \(\square\)
