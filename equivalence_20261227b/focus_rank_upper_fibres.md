# Three coordinates with finite energy-offset fibres and a defect of bounded rank on each shell

## 1. Statement

The rank-two construction [RD](focus_rank_dilation.md) uses only boundedly many multiplier directions on each energy shell. The present construction allows the multiplier on a shell to have full rank and order-one entries on all its directions. One part is a direct sum of bounded-size matrices whose heat actions are common up to a scalar energy. The matrices can differ in every fibre and need not commute. A separate part of bounded rank per shell can couple all the fibres and all the shells. The rank condition is imposed on the latter part alone.

Take a complete finite Laplace band \(V\) on a closed connected smooth manifold of dimension \(d\le4\), with orthonormal basis \(1,f_1,\ldots,f_m\), \(m\ge1\). Write \(L\) for the positive Laplacian and
\[
 \mathcal H=\bigoplus_\lambda Z_\lambda,\qquad
 Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv):u,v\in V\},\qquad
             A^p=\Pi_{\mathcal H}M_{f_p}|_{\mathcal H}.
\]
The energy projections and these operators are determined by the pair Gram and middle-letter data through orders four and five, as in [FM](five_mixed_lower.md). Any statement about their matrix forms below is existential over orthonormal bases.

Suppose that, apart from a finite set of low eigendirections, there is an orthogonal decomposition into finite-dimensional reducing spaces \(H_i\) for \(L\), with real orthonormal coordinates in which
\[
        L|_{H_i}=\nu_i I+\Delta_{t(i)},\qquad
   \Delta_t=\operatorname{diag}(0,\delta_{t,2},\ldots,\delta_{t,k_t}),
               \qquad \delta_{t,l}\ge0,\quad k_t\le b .           \tag{U1}
\]
There are only finitely many types \(t\), but any number of fibres of each type. Group whole fibres into shells \(\mathcal H_j\) according to \(E_j=2^j\le 1+\nu_i<2E_j\). Assume the existence of uniformly bounded real symmetric matrices \(D_i^p\) on \(H_i\) such that, extending \(D^p=\bigoplus_i D_i^p\) by zero on any initial exceptions, the defects satisfy
\[
        B^p=A^p-D^p,\qquad
        \dim W_j\le b_0,\qquad
        W_j=\sum_{p=1}^m \Pi_{\mathcal H_j} B^p \mathcal H          \tag{U2}
\]
on all sufficiently high shells. No invariance of \(W_j\) under heat or under \(D^p\) is required. In the scalar-fibre case (U1) is automatic in an eigenbasis and (U2) permits arbitrary bounded diagonal entries in every probe.

**Theorem FU.** Under (U1)–(U2), any finite list of positive heat times of rational rank two admits a single reversible positive semidefinite realization through five observations on all of \(a\mathbb Z^3\), at every fixed \(a>0\). The stationary masses, finite-image band labels and band isometry are common, each cutoff is complete, and every nonempty mixed gap is allowed. The motions have a common finite jump bound and common positive floor on positive entries, including all loops and nearest-neighbor pairs. Commutation on the hidden space is not imposed.

The defect in (U2) can be large. Simply adding two independent positive comparison models with weights would require a norm budget not assumed here. Instead we represent the block-diagonal part throughout a shell array and replace its action on a fixed-dimensional terminal subspace by the full compressed multiplier. This costs no extra isometry norm for the main correction. We use [FS](four_sharp.md) for the matched moments, the partner compression and placement of [RD Sections 4–6](focus_rank_dilation.md), and the common conditional laws of [FE](five_max.md).

## 2. Finite approximation within each fibre

Choose half-generator times \(\sigma_1,\sigma_2\) so each prescribed time is \(2k_1\sigma_1+2k_2\sigma_2\) with nonnegative integers \(k_1,k_2\), by the simplex argument in [FMU](five_mixed_upper.md). Set \(\mathcal C=\operatorname{conv} f(Y)\). Use the constants \(\delta,\kappa\) of FE at the two half-generators. In particular \(0<\delta<1/8\) and \(\pm\kappa e_p\in\mathcal C\). Say a tuple of matrices \(T^p\) is representable in \(K\subset\mathbb R^m\) if it has a simultaneous finite decomposition
\[
                T^p=\sum_\alpha d_{\alpha,p}G_\alpha,
        \qquad G_\alpha\ge0,\qquad\sum_\alpha G_\alpha=I,
                            \quad d_\alpha\in K.                 \tag{U3}
\]
This is the condition in RD for the conditional moment matrices. Compression by an isometry and orthogonal direct sums preserve it with the same alphabet. Every compression of the genuine smooth multiplication has a representation in \((1+\delta/16)\mathcal C\) with a common finite alphabet by measurable barycentric coordinates on a circumscribed polytope, as in FMU Section 4.1.

We need a uniform margin. If \(T\) is a compression of the smooth tuple and \(T'\) differs from it in each operator norm by at most a sufficiently small \(\varepsilon_*>0\), then \(T'/(1-\delta)\) is representable in \((1+2\delta)\mathcal C\) with a fixed finite alphabet. Indeed \(c_*=(1-\delta)(1+2\delta)>1+\delta/2\). Use the proportion \((1+\delta/16)/c_*<1\) of the budget to represent \(T\) by scaling its alphabet into \(c_*\mathcal C\). The remaining proportion \(t\) can represent any tuple \(Z^p\) of norms \(\le\kappa t/m\) via \(\pm\kappa e_p\) with effects \(t I/(2m)\pm Z^p/(2\kappa)\). Divide all tuple values by \(1-\delta\). This argument is dimension independent.

Choose small \(\varepsilon>0\) to be fixed by this margin and the residual budget. Approximate all \(D_i=(D_i^1,\ldots,D_i^m)\) by a finite list \(D_\gamma^\circ\), with error at most \(\varepsilon\) per matrix. This is possible by uniform boundedness and bounded dimension. Refine the types so a class \(\gamma\) fixes both the offsets and this approximating tuple. On each shell,
\[
               \mathcal H_j=\bigoplus_\gamma
                          \mathbb R^{I_{j\gamma}}\otimes\mathbb R^{k_\gamma}.
\]
Let \(X_{j\gamma}\subset\mathbb R^{I_{j\gamma}}\) be spanned by all first-factor components of the projection of \(W_j\) onto that class, obtained by testing against the \(k_\gamma\) coordinate vectors of the second factor. Then
\[
              W'_j=\bigoplus_\gamma X_{j\gamma}\otimes\mathbb R^{k_\gamma}
\]
contains \(W_j\), has dimension bounded independently of \(j\), and reduces every constant fibre tuple \(I\otimes D_\gamma^\circ\).

If \(X_{j\gamma}=\mathbb R^{I_{j\gamma}}\), change the approximating tuple on that whole shell-class to zero and transfer its previous value into the defect. This only adds a block supported on \(W'_j\). Denote the remaining piecewise constant tuple by \(D^\circ\), the increased defect by \(B^\circ\), and the unaltered small fibre error by \(Y\). We have
\[
       A=D^\circ+B^\circ+Y,\qquad
       \sup_{p,i}\|Y_i^p\|\le\varepsilon,\qquad
       B^\circ_{jk}=\Pi_{W'_j} B^\circ_{jk}\Pi_{W'_k} .           \tag{U4}
\]
The last equality for high shell pairs uses symmetry. Every surviving constant fibre tuple is itself within \(\varepsilon\) of a genuine compression. Indeed take a unit vector in \(X_{j\gamma}^\perp\) and tensor with the full second factor. The defect vanishes on that compression. This explains the preceding treatment of fully occupied classes.

## 3. Smooth cuts and tensor actions

Take the low space to contain all modes at \(1+\lambda<R=2^J\), all active fibres with base \(1+\nu_i<R\), and all low exceptions. Use a basis adapted to active subspaces and fibre coordinates. Full modes above cutoff perpendicular to \(\mathcal H\) are unnecessary. All retained low energies are at most \(R+C_\Delta\) for large \(R\), where \(C_\Delta\) bounds the offsets. All omitted nonconstant modes have shifted energy at least \(R\). Thus the low heat density estimate using the entire omitted tail remains valid, and the full observed cutoff is included.

The remaining high active space is \(\bigoplus_{j\ge J}\mathcal H_j\). Use the gradual masks of FE, constant on each new shell. For active low inputs use the root prescription and (FE7), projected to the high active space. For inactive low inputs use the unchanged smooth primary entries and zero secondary cross vectors. Every active low-to-high coupling is from \(B^p\), since no fibre is split by the cut. Consequently the prescribed vectors \(z\) of (FE7) satisfy
\[
       z_j=\Pi_{\mathcal H_j} z\in W'_j,\qquad
                    \|z_j\|\le C_A E_j^{-A}\quad(A>0) .          \tag{U5}
\]
This is uniform in all low inputs and large \(R\). For unobserved low inputs the first secondary block cancels, and the ratio of high shifted energies beyond it to the low ones is at least \(2R/(R+C_\Delta)\). The commutator proof of (FE2) works with every fixed ratio strictly greater than one. The same applies between nonadjacent sufficiently high shells, with ratio at least \(4/3\). The observed pairs are fixed smooth products. All sizes and suprema used in FE for the primary labels remain polynomial.

The secondary target of (FE6) multiplies each high block of \(A^p\) by a scalar \(\chi_{jk}\) which is one on diagonal blocks, differs uniformly little from one on neighboring blocks when the angular width is large, and is uniformly bounded everywhere. Thus the fibre terms \(D^\circ,Y\) are unchanged. Only blocks of \(B^\circ\) need the angular correction.

For each high shell and each class, use the [FS](four_sharp.md) array and the terminal improvement of [RD Section 3](focus_rank_dilation.md) on the **base** coordinates \(\mathbb R^{I_{j\gamma}}\) with base energies \(\nu_i\). There are \(O(E_j^2)\) such coordinates by Weyl counting. Their multiplicity at any base energy is bounded by \(\dim\operatorname{Sym}^2 V\), since an offset-zero eigenvector from each fibre lies in the corresponding active eigenspace. As seeds take an orthonormal basis of \(X_{j\gamma}\) and its image under the inverse squared path normalization. If their projections fail to span some repeated energy, append boundedly many additional unit seeds to span every energy. For example, place the coordinate of number \(l\) in each eigenspace into one vector with equal nonzero weights over the existing coordinates and normalize. This uses at most the multiplicity bound. The total seed count is bounded independently of \(R,j\). The common path length can be fixed before computing these seeds as in RD.

Tensor each motion at auxiliary time \(\sigma_a\) with \(e^{-\sigma_a\Delta_\gamma}\) and the high isometry with the identity on the fibre. This preserves the exact heat action by (U1), the norm bounds, positivity in quadratic form and all displacements. Keep fibre coordinates together as slots in one cell. Use common finite upper bounds on the initial terminal rows and common layout parameters for the finitely many classes. Write \(Q_j\) for the direct sum of these isometries and \(R_j\) for its restriction to the terminal slots of copy zero, depth zero and a bounded initial set of Jacobi rows. The result of RD gives
\[
    R_j^* C_j=\iota_j:W'_j\hookrightarrow\mathcal H_j,\qquad
    \|C_j\|\le1+\varepsilon_1,\qquad
    C_j=\bigoplus_\gamma C_{j\gamma}\otimes I_{k_\gamma},        \tag{U6}
\]
with \(\varepsilon_1>0\) arbitrarily small and fixed, and the localization (RD5) on \(W'_j\). In particular \(C_j^* C_j\ge I\) since \(R_j\) is contractive. At every slot let \(\widehat D^\circ\) act by the same constant \(D^\circ_\gamma\) on the fibre, or by zero when that class was transferred. Then
\[
          Q_j^* \widehat D^{\circ,p} Q_j=D^{\circ,p}|_{\mathcal H_j},
      \qquad
          \widehat D^{\circ,p} C_j=C_j D^{\circ,p}|_{W'_j}.       \tag{U7}
\]

## 4. The replacement on the common terminals

Use the overlapping groups and amplitudes from RD Section 5. Explicitly if \(j-J=lT+k,\ 0\le k<T\), put
\[
          w(j)=\cos(\pi k/(2T))e_l+\sin(\pi k/(2T))e_{l+1}.
\]
Group \(l\) contains the shells with \(w_l(j)\ne0\). It uses a copy of \(Q_j\) scaled by \(\sqrt{1-\delta}\,w_l(j)\) on each such shell. Place all their terminal slots in one cell by the grouped layout in RD Section 4. This costs only a fixed multiplicity since at most \(2T\) consecutive shells participate. For each group write \(C=\bigoplus C_j\), \(W'=\bigoplus W'_j\), and use ordinary compression of \(B^\circ\) to the group, denoted by \(B^\circ_{\rm gr}\). Its action is supported on \(W'\).

On the unscaled group slot space take
\[
                   \widehat T^p=\widehat D^{\circ,p}
                                +C B^{\circ,p}_{\rm gr}|_{W'} C^* .
                                                                   \tag{U8}
\]
Here \(C\) has values only at the common terminals, so (U8) acts within cell coordinate sets. By (U6)–(U7) its compression is precisely the group compression of \(D^{\circ,p}+B^{\circ,p}\). The actual slot moment in this part will be \(\widehat T^p/(1-\delta)\).

To verify (U3), write \(C=U H_0\) in polar form, with \(U\) an isometry and \(I\le H_0\le (1+\varepsilon_1)I\). The range of \(U\) reduces all the slot matrices \(\widehat D^{\circ,p}\), by (U7) and self-adjointness. Since \(C\) acts trivially on the fibre factor, \(H_0\) commutes with all \(D^{\circ,p}|_{W'}\). Thus on this range (U8) is unitarily identified with
\[
                       D^{\circ,p}|_{W'}+
                          H_0 B_{\rm gr}^{\circ,p}|_{W'} H_0 .
\]
It differs from the genuine tuple compressed to \(W'\) by at most
\[
                   \varepsilon+(2\varepsilon_1+\varepsilon_1^2)
                                                   \|B^{\circ,p}\| .
\]
The defect norm is bounded independently of the approximation accuracy, using the original uniform bounds, the bounded smooth multipliers, and \(\varepsilon\le1\). Take first \(\varepsilon<\varepsilon_*/2\), then \(\varepsilon_1\) sufficiently small to put this error below \(\varepsilon_*\). On the orthogonal complement in the terminal slots the tuple is just the corresponding compression of \(\widehat D^\circ\), and on other cells it is the full constant fibre tuple. These admit the Section 2 representation after division by \(1-\delta\), by the complement observation after (U4). The zero tuple is automatic since \(0\in\mathcal C\). This proves (U3) for the entire normalized slot action in this summand, with one common alphabet in \((1+2\delta)\mathcal C\).

After restoring the amplitudes and summing the groups, the total Gram cost is \(1-\delta\). The compression is
\[
               D^{\circ,p}_{jk}
                          +\langle w(j),w(k)\rangle B^{\circ,p}_{jk}.
\]
In particular no small bound on the main part of \(B^\circ\) was used. This is the purpose of the polar calculation.

## 5. Two independent corrections

The remaining off-diagonal blocks in probe \(p\) are
\[
             Z^p_{jk}=(\chi_{jk}-\langle w(j),w(k)\rangle)
                                                    B^{\circ,p}_{jk},
                                   \qquad j\ne k.
\]
They act from \(W'_k\) to \(W'_j\). All off-diagonal blocks of \(B^\circ\) are those of the original \(A\). Hence (RD8) holds with these blocks by the ratio estimate in Section 3. For each nonzero interaction use squared weight
\[
                     b^p_{jk}= (1+\varepsilon_1)^2
                                                \|Z^p_{jk}\|/\kappa .
\]
Choosing the primary angular width and \(T\) sufficiently large and then \(R\) sufficiently large gives \(\sum_{p,k\ne j}b^p_{jk}\le\delta/2\) at every shell. Apply the coisometric merging (RD6) to the tensor arrays \(Q_j\). The coisometries are scalar on the fibre copies, the displacements and norms remain bounded, and the partners have separate terminal sets by (RD7). At a matched terminal use the symmetric off-diagonal matrix with rectangle
\[
                 (b^p_{jk})^{-1} C_j Z^p_{jk}|_{W'_k} C_k^* .
\]
Its norm is at most \(\kappa\), so the signed coordinate values \(\pm\kappa e_p\) represent it. The two amplitude factors and (U6) give exactly the required \(Z^p_{jk}\). Crucially there is no block-diagonal background in these correction copies. The large part of the defect has already been treated in (U8).

Reserve a further Gram budget \(t=\delta/4\) for \(Y\). Shrink the initial \(\varepsilon\) if needed so that \(m b^2\varepsilon\le t\kappa\). For each fibre write \(Y_i/t\) as a convex combination of a fixed finite list of tuples. Use zero and the tuples with just one nonzero probe, given by a signed \(\kappa\) times a diagonal matrix unit or a symmetric pair of off-diagonal matrix units. Indeed expand each real symmetric matrix by its entries on and above the diagonal. The sum of the required absolute coefficients after division by \(t\kappa\) is at most \(m b^2\varepsilon/(t\kappa)\). Denote the convex coefficients by \(p_{i,l}\) and the corresponding templates by \(T_l\). Each \(T_l\) is representable by zero or the two signed coordinate values using the same two-effect argument as above.

Use a separate tensor FS array for each of the finitely many templates, in each class, scaling the inputs of fibre \(i\) by \(\sqrt{t p_{i,l}}\). On every slot use the constant fibre tuple \(T_l\). The required heat intertwining persists since the scaling is diagonal on the base coordinates. The compression is \(Y_i\) upon summation over \(l\), and the total Gram cost at every fibre is \(t\). In these copies take the initial seed space to include the image of \(X_{j\gamma}\) under the scalar diagonal weights \(\sqrt{p_{i,l}}\). Its dimension is uniformly bounded by \(\dim X_{j\gamma}\). Use an orthonormal basis and the previous supplementary eigenvalue seeds. This gives (RD5) on the needed inputs even if these weights vary arbitrarily with \(i\). There is no lower bound on the nonzero singular values of the weighting map involved. Fill the remaining diagonal Gram cost \(\delta-t-\sum_{p,k\ne j} b^p_{jk}\) by scalar multiples of the original tensor arrays \(Q_j\) with zero multipliers.

All unweighted and weighted group arrays use a bounded number of families independent of \(R\). The layout parameters in RD can accommodate their common upper bounds after choosing \(\varepsilon,\varepsilon_1\), finite classes, both widths and the uniform seed count. The localization proof of RD Section 6 applies to the main group, merged partners and filler by (U5)–(U6), and to the extra templates by the weighted seed choice. In the latter case the norm of each weighted input is bounded by the original one. In particular the cost of a far shell partner is still absorbed by its rapid weight decay. This gives the simultaneous analogues of (RD3)–(RD4) and (FE14).

Finally use the conditional covariance decomposition in RD Section 6. It uses only the common finite tuple alphabet (U3), the polynomial number of cell slots, and the small normalized cross coefficients. The common heat kernel minimum and exponentially small high norms ensure nonnegative stochasticity at one sufficiently large fixed \(R\). The isometry on the pair space intertwines each auxiliary step at \(\sigma_a\), kills the pair-product discrepancy after any first step, and compresses the measured multipliers as required. A listed time \(2\sum k_a\sigma_a\) is implemented by \(D^*D\), where \(D\) is a product of \(k_a\) copies of each auxiliary step. This supplies positivity, reversibility, exact cutoff and all fifth words with mixed gaps as in RD. Thus FU holds. \(\square\)

## 6. What is still needed for the unrestricted question

The hypothesis of a finite offset list has real content. For example if \(\mathcal H=L^2(Y)\) and the observed multiplier has a large number of independent couplings in each high shell between eigenfunctions whose energies differ by unbounded amounts, these cannot simply be put in the fixed offset blocks (U1). No claim is made that the finite-dimensional terminal correction of (U8) realizes an arbitrary such family. The argument produces an upper bound in a class distinct from the full-rank question. Section 7 below verifies a smooth example separating its hypotheses from those of RD.

## 7. A smooth four-dimensional example with large shell ranks

There are smooth metrics on \(S^3\times S^1\) with a complete finite band such that the active directions on a dyadic shell of scale \(E\) number \(\asymp E^{3/2}\), and the compressed observed multiplier by a circle mode has rank at least \(cE^{3/2}\) onto that shell. Nevertheless (U1)–(U2) hold. In particular FU covers records on genuine smooth manifolds for which the bounded shell rank test (RD1) on the whole multiplier tuple fails. The example has a nonzero infinite-rank fifth compression.

### An odd first eigenfunction on a free double cover

Use metrics on \(S^3\) invariant under the antipodal map. There is a nonempty open set of such metrics with a simple first positive eigenvalue \(\lambda\) and an odd first eigenfunction \(f\). To see this, perturb the unit round metric conformally by the factor \(1+s x_1^2\) in ambient coordinates \(x_i\) on the sphere. The first free level is spanned by \(x_1,\ldots,x_4\), all odd, at energy three. The splitting form in dimension three on these coordinates has entries
\[
 \int x_1^2\left(\tfrac12\langle dx_i,dx_j\rangle-
                                        \tfrac92 x_i x_j\right)
                 =\int x_1^2\left(\tfrac12\delta_{ij}-5x_ix_j\right).
\]
The normalization of coordinates is common. Cross terms vanish by the coordinate reflections. The first diagonal entry is strictly smallest since \(\int x_1^4>\int x_1^2 x_2^2\). For small positive \(s\) this gives the asserted simple first eigenvalue. The spectral separation from the next unperturbed cluster ensures it stays first.

One may choose the metric in this open set with simple even spectrum and
\[
               \int_{S^3} f^2\phi\ne0
           \quad\text{for every normalized even eigenfunction }\phi.   \tag{U9}
\]
Here are details of the generic argument. Even simplicity follows by taking the pullback of a generic metric on \(\mathbb{RP}^3\), using the ordinary simplicity assertion in [EC](../dimensions_20261227/generic_cyclicity.md). It suffices for each finite even prefix to exclude an open identity \(\int f^2\phi=0\) on its simple region. Use the three-term list \(f,f,\phi\) of positive eigenfunctions, the constant case being immediate. The variation proof in EC Sections 2–3 works on the free cover with the following changes.

* All variations are invariant. The reduced equation \((L-\alpha_i)u_i=P_i\), where \(P_i\) is the product of the other two factors, is solved in the parity of factor \(i\). Indeed the total product is even and the assumed vanishing gives orthogonality to its simple line in that parity. Coincidences with the opposite parity have no effect on this resolvent. The differentiated eigenfunctions have their prescribed parity as well.
* The tensor and scalar in (EC2) are invariant since each \(f_i,u_i\) pair has equal parity. In any box disjoint from its antipodal image one can take every transverse perturbation of EC and add its antipodal translate. The integral variations are then twice the box tests. The fixed-order estimates there persist by the same coefficient bounds, elliptic estimates and gaps on the parity spaces. The local oscillatory test again forces \(F=P+\sum\alpha_i f_i u_i=0\) on any such open identity set.
* Differentiating a pointwise polynomial identity by the derivation in EC is a local operation on the box. The transverse test giving that conclusion can be supported on the original box after the invariant perturbation has been made on the pair of boxes. Hence the iterates of \(F=0\) vanish just as in EC. For the list \((\lambda,\lambda,\mu)\), with \(\mu>0\) the energy of \(\phi\), the coefficient in (EC3) is
\[
       \mu^2(2\lambda-\mu)
         +2\lambda\mu(2\lambda-\mu)+\mu^3=4\lambda^2\mu>0.
\]
This contradicts nonvanishing of the product on a dense open set by unique continuation. This proves (U9) by countable intersection. The argument uses a free involution so arbitrary local test boxes with disjoint translates are available at every point.

### The complete band and the offset fibres

Take the product with a circle of first energy \(\eta>0\) and modes of energies \(\eta n^2\). Write \(Z_{\le k}\) here for the real span of circle phases of absolute frequency at most \(k\), including the constant. Choose
\[
                 0<\eta<\min(\lambda/4,\lambda_{\rm next}-\lambda)
\]
where \(\lambda_{\rm next}\) is the next distinct sphere energy, and use cutoff \(\Lambda=\lambda+\eta\). With \(p=\lfloor\sqrt{\Lambda/\eta}\rfloor\) the full band is exactly
\[
           (1\otimes Z_{\le p})\ \oplus\ (f\otimes Z_{\le1}).
\]
No higher sphere level can occur. Products of two \(f\)-type functions span \(f^2\otimes Z_{\le2}\). By (U9), projection to energy levels recovers \(\phi\otimes Z_{\le2}\) for every even eigenline \(\phi\), by projecting each circle phase separately. Degeneracies with another circle frequency do not prevent this calculation. Every other pair product lies in a fixed finite span of pure circle phases or \(f\) times circle phases. Hence outside a finite set the active space consists of the five-dimensional fibres
\[
                 H_\phi=\phi\otimes Z_{\le2},\qquad
                 \Delta=\operatorname{diag}(0,\eta,\eta,4\eta,4\eta).
\]
For each observed pure circle mode take \(D_\phi^p\) to be its compressed multiplication on \(Z_{\le2}\). For the \(f\)-type letters take \(D_\phi^p=0\), since the product with an even input is odd in the sphere coordinate. All high-high entries are exactly those of these tuples. The remaining defect from the finite initial directions has uniformly bounded rank onto each high shell. This gives (U1)–(U2).

The circle mode \(\cos\theta\) sends \(\phi\otimes1\) to \(\phi\otimes\cos\theta\) nontrivially for every even line. The Weyl count of these lines on \(\mathbb{RP}^3\) in a dyadic shell is \(\asymp E^{3/2}\), and distinct lines give independent outputs. The same bound holds on ordinary energy shells after discarding a fixed-width boundary strip, by using a smaller interval of fixed positive relative width. Thus the shell ranks of the true compressed multipliers are not bounded. This verifies the asserted separation from RD.

The example alone also admits a product-based argument using the finite circle phases. The theorem above does not assume any product decomposition of the smooth manifold or of the matrices across the fibres. The varying tuples, finite offset list and the defect in (U2) are tested on measured coefficient data.

## 8. Finite check of the terminal replacement

In a finite test I used nine base coordinates each with three additional fibre directions, a four-dimensional base subspace for the correction, and terminal contraction factors between \(0.995\) and \(0.999\). Four random symmetric defect matrices acted on the resulting twelve-dimensional terminal subspace. With \(O\) an \(18\)-by-\(9\) isometry, \(X\) an orthonormal base for the four directions and \(F\) diagonal, I used \(R=(OF)\otimes I_3\) and \(C=(OF^{-1}X)\otimes I_3\). The maximum residual across \(R^*C=X\otimes I_3\) and the four compression identities (including the complementary background on the nonterminal slots) was below \(4\cdot10^{-16}\). This checks the right inverse and exact replacement algebra. The infinite placement and positivity estimates use the proofs above.
