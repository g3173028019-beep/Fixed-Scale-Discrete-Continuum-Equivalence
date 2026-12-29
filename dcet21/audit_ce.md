# AE. Arbitrary scalar marks on both sides, including resonance

**Verdict.** The finite and infinite spectrum arguments of [CE, CES and CE4](cubic_dual.md) pass for the absolute-bound and range conclusions stated there. The third moment need not vanish even for the stronger simultaneous range conclusion. The construction below resolves the opposite-sign issue in the finite resonant case. It uses the presence of one faster spectral component forced by smoothness on a closed manifold. All arguments keep the time list fixed and finite. This is a result about the freedom of observed marks across models, independent of the dimension-minimization question.

## 1. Exact scalar alternatives

Use the complete cutoff through a simple first positive Laplace eigenvalue \(\lambda\) on a smooth closed connected probability-volume manifold. Let \(f\) be real, centered and normalized, and put \(T=\int f^3\). Fix any finite nonempty list of positive times. Require one unital comparison including every nonempty mixed composition in each positive gap, bounded marks on each individual model, positive masses, reversible stochastic steps and the full closed cutoffs. Use arbitrary fixed positive separation with a finite jump bound that may depend on the model.

**Theorem AE.** Exactly one of the following holds.

* The square \(f^2\) has finite spectral support and every energy of this support other than \(0,\lambda\) exceeds \(2\lambda\). In this case every comparison through four has a common finite upper bound on the absolute observed mark, depending on the record and one given time.
* Otherwise **every finite subset of the real line** occurs among the observed marks of a single comparison through five, at the original list, with positive semidefinite steps. The dimension may be fixed independently of these requested marks. With finite square support a finite site set on a line suffices. With infinite support the construction of CE applies.

In particular there is no intermediate case of marks escaping in only one sign direction. The assertions include an arbitrary real third moment. There is no claim that a single model allows unbounded labels.

The bounded alternative follows by [CE4](cubic_dual.md). Indeed write \(g\) for the identified mark and \(b=e^{-t\lambda}\) at one positive step \(t\). The propagated pair action gives
\[
              P^j(g^2)(x)=1+T b^j g(x)
                              +\sum_{\mu>\lambda} e^{-\mu jt} B_\mu(x).
\]
For finite support the first finitely many \(j\)'s and the Vandermonde inverse bound every \(B_\mu\) by \(C_t(1+\|g\|_\infty^2)\), uniformly over the sites and comparisons. At sites with \(|g(x)|\ge\|g\|_\infty/2\), divide Jensen's bound \(P^j(g^2)(x)\ge b^{2j} g(x)^2\) by \(\|g\|_\infty^2\). If these suprema diverged, the constant and linear terms would vanish at every fixed \(j\). The limit after division by \(b^{2j}\) would be at least \(1/4\), yet the sum of terms with \(\mu>2\lambda\) tends uniformly to zero as \(j\to\infty\). This contradiction proves the bound. The infinite case is checked in Section 6. For the new part suppose henceforth that the square support is finite with some \(\mu\in(\lambda,2\lambda]\). By reversing the smooth eigenbasis and all desired marks if needed, take \(T\ge0\).

## 2. One slow mode and a compensating fast mode

Use the positive **half-times** of the prescribed list and let \(b\) range over the finitely many first-level multipliers at these half-times. Write
\[
              q(x)=x^2-Tx-1=(x-l)(x-d),\qquad l<0<d .
\]
In this chapter \(d\) denotes the positive root. For every selected additional energy \(\sigma\) in the support of \(f^2\), take a real eigenvector \(h_\sigma\) at that energy with \(\langle f^2,h_\sigma\rangle=1\). These vectors are not required to have unit norm. They specify **directions** in an orthonormal low-coordinate system containing the whole square support. The additional coefficients of a rare state will be real multiples of these directions. Its observed scalar is denoted by \(x\).

If the support includes \(\lambda<\mu<2\lambda\), choose that mode with \(p=\mu/\lambda\). Use the unobserved vector \(r h_\mu\) where \(r>0\), and let the parameter \(\rho\) below equal zero. The desired mean of this vector after one step is \(b^p r h_\mu\).

Otherwise choose \(\mu=2\lambda\), \(p=2\). There must also be a support energy \(\nu>2\lambda\). Indeed if the entire square lay in energies \(0,\lambda,2\lambda\), then
\[
             2|\nabla f|^2=2\lambda f^2-L(f^2)=2\lambda+\lambda T f.
\]
At the distinct maximum and minimum of the nonconstant smooth function \(f\) the left side vanishes. The affine function on the right cannot vanish at both since its constant term is \(2\lambda>0\). Put \(s=\nu/\lambda>2\). Use the unobserved vector
\[
               Y(r,\rho)=\frac{r}{1-\rho}(h_\mu-\rho h_\nu).
\]
Choose \(0<\rho\le\rho_0<1\), with \(\rho_0\) small to be specified. Its contraction at multiplier \(b\) is
\[
              D_bY(r,\rho)=Y(\theta_b(\rho)r,\rho'),\qquad
              \theta_b(\rho)=\frac{b^p-\rho b^s}{1-\rho},
                       \quad \rho'=\rho b^{s-p}.                 \tag{AE1}
\]
Here \(D_b\) is diagonal smooth heat on all unobserved coordinates at this half-step. In the first case use \(Y(r,0)=r h_\mu\), \(\rho'=0,\ \theta_b(0)=b^p\). In both cases \(\langle f^2,Y(r,\rho)\rangle=r\). We also set \(Y(0,\rho)=0\).

The key strict inequalities at every permitted parameter are
\[
                        b^2<\theta_b(\rho)<b .                   \tag{AE2}
\]
In the first case they hold by \(1<p<2\). In the second case the lower inequality follows from \(\rho>0,\ b^s<b^2\), and the upper holds uniformly for \(\rho_0\) small since the list is finite. The updated \(\rho'\) remains positive and no larger than \(\rho_0\). There is no requirement that the first strict inequality have a uniform margin all the way to \(\rho=0\) in the resonant case. Each tree used below is finite.

## 3. Strictly attainable finite trees

We specify the following inductive property of a root \((x,Y)\), using the subspace \(E\) spanned by the one or two chosen additional directions. Its feature vector is
\[
                     \Phi(x,Y)=(x,Y,q(x))\in\mathbb R\oplus E\oplus\mathbb R .
\]
For a nonterminal root require that each half-step have a finite set of children, separately chosen for that step, each admitting the same property at a lower tree height, for which
\[
              \big(b x,\ D_bY,\ \langle f^2,D_bY\rangle\big)
                          \ \in\ \operatorname{int}\operatorname{conv}
                                \{\Phi(x_j,Y_j)\}.                \tag{AE3}
\]
The interior is in the full displayed real space. The output mean and last component prescribe exactly the needed low means and observed second moment. The residual of the observed square at the root itself is allowed to be nonzero. Only the mean of that residual among the children must vanish. Using strict interior will absorb the small reverse flows even when a parent has nonzero residual.

At height zero allow open neighborhoods of \((l,0),(d,0)\). Such rows can enter the common core, via two additional terminal states as in CE4. Section 5 verifies this precise assertion. The set of roots satisfying (AE3) with a finite tree is open. For a positive-height root the **same** children still work for a small perturbation, by strict interior for the finitely many steps. In particular any feasible child can be replaced by itself and finitely many nearby variants in each unobserved coordinate direction. An elementary way to verify (AE3) is to find a distribution with strictly positive weights on prescribed children and the target barycenter, whose \((x_j,q(x_j))\) span affinely the whole plane. Then add symmetric sufficiently small perturbations of each \(Y_j\) in every direction of a basis of \(E\), dividing some of its mass equally over these perturbations. The barycenter is unchanged. The affine span is now full dimensional and all weights are positive, which implies strict interior.

**Positive branch.** Every root \(x>d,\ Y=Y(q(x),\rho)\) has this property. Choose \(\theta\) strictly between \(\sup_{b,\rho}\theta_b(\rho)/b\) and 1. The supremum is strictly below one for the fixed finite list after fixing sufficiently small \(\rho_0\). For a given step put
\[
                m=bx,\quad c=\theta_b(\rho) q(x),\quad
                z=d+\theta(x-d).
\]
Then \(l<m<z,\ c>0\), and
\[
 \begin{aligned}
        c-q(m)&=(\theta_b-b^2)x^2+T(b-\theta_b)x+1-\theta_b>0,\\
        c&<(m-l)(z-d).
 \end{aligned}
\]
For the second inequality use \(m-l>b(x-l)\) and \(\theta>\theta_b/b\). The upper chord for \(q\) on \([l,z]\) at \(m\) has height \((m-l)(z-d)\). At \(m\le d\) the two roots give lower height zero. At \(m>d\) include \(m\) itself as a child abscissa to give lower height \(q(m)\). The target \((m,c)\) is therefore interior in the planar hull of \(l,d,z\) and, if needed, \(m\), lifted by \(q\). It admits strictly positive weights on all these points. Give each child the vector \(Y(q(x_j),\rho')\). Its weighted sum is \(Y(c,\rho')=D_bY(q(x),\rho)\) by (AE1). The planar-to-full thickening described above applies by induction, because every child is a root or has \(0<x_j-d\le\theta(x-d)\). The height-zero neighborhoods include all sufficiently small such excesses, uniformly in \(\rho\) since \(Y(q(x),\rho)\to0\) uniformly. This gives a finite induction in successive ranges of \(x-d\).

We need the following stronger positive branch. At each **fixed** allowed \(\rho\) there exists \(\epsilon_\rho>0\) such that the two roots
\[
                  \left(z,Y\!\left(\frac{q(z)}{1\pm\epsilon_\rho},\rho\right)\right)
                         \quad\text{are feasible for every }z>d . \tag{AE4}
\]
Choose \(\epsilon_\rho\) so that each \(\theta_b(\rho)/(1\pm\epsilon_\rho)\) is still strictly between \(b^2\) and \(b\), using (AE2). In the preceding construction replace the target \(c\) by \(\theta_b(\rho)q(z)/(1\pm\epsilon_\rho)\) and choose the contraction parameter a little closer to one if needed. The *children* then use the already proved positive branch at \(\rho'\) with their **unmodified** \(q(x_j)\) coefficients. Thus no infinite iteration with \(\epsilon_\rho\) bounded below is needed. The inequalities are strict for every \(z>d\). This proves (AE4).


## 4. The opposite sign and arbitrary finite sets

Here is the step that also works at the resonant energy \(2\lambda\). For every real \(x\) and every allowed parameter \(\rho\), there is a finite \(r\ge0\) such that \((x,Y(r,\rho))\) is feasible in the sense of Section 3.

Choose \(\theta_1\) with \(\max b<\theta_1<1\). Near and above the more negative threshold \(l\), as long as \(b x>l\) for all \(b\), we can use \(l\) as a lower child. Otherwise, at each given \(b\) with \(m=bx\le l\), choose a negative child \(x_-<m\) with
\[
                             |x_-|\le\theta_1 |x| .
\]
For example take \(x_-=\theta_1 x\) in this case. By induction on the magnitude of the negative abscissa it has a feasible coefficient \(r_-\) at the new parameter \(\rho'\). This induction starts in the whole interval where all \(b x>l\), and is finite for each prescribed \(x\), because the factor \(\theta_1\) is fixed. If \(m>l\), use \(x_-=l,\ r_-=0\). In both cases choose any \(x_+>\max(m,d)\), with \(r_+=q(x_+)\), feasible by the positive branch. These two children depend on the half-step, but are fixed before choosing the new root coefficient \(r\).

We must hit
\[
                  (m,c,c),\qquad c=\theta_b(\rho) r
\]
in the three coordinates of observed mean, coefficient in \(Y(\,\cdot\,,\rho')\), and mean of \(q\). Take \(r\) very large, common over the finite list of half-steps. For each step choose one additional abscissa \(z>x_+\) that can be arbitrarily large. If \(L_q(t)\) denotes the affine function joining \(q(x_-),q(x_+)\) on the line of abscissas, the weight
\[
             \omega=\frac{c-L_q(m)}{q(z)-L_q(z)}
                          =\frac{c-L_q(m)}{(z-x_-)(z-x_+)}
\]
on \(z\), together with the two weights \(\omega_\pm\) determined by total mass one and mean \(m\), gives observed \(q\)-moment exactly \(c\). For fixed large \(r\), as \(z\to\infty\), one has
\[
       \omega>0,\qquad \omega z\to0,\qquad
       \omega q(z)\to c-L_q(m),
\]
and \(\omega_\pm\) tend to the strictly positive interpolation weights of \(m\) between \(x_-,x_+\).

Choose the two additional states at \(z\) in (AE4) for \(\rho'\). By splitting \(\omega\) between them in positive proportions, the sum of unobserved coefficients can take every interior value in the interval with endpoints
\[
               \omega_- r_-+\omega_+ r_+
                     +\frac{\omega q(z)}{1\pm\epsilon_{\rho'}} .
\]
For all sufficiently large \(r\), the limiting endpoints as \(z\to\infty\) straddle \(c\) strictly. The first two contributions are bounded independently of \(r\) and the limiting last terms are \((c-L_q(m))/(1\pm\epsilon_{\rho'})\), with slopes respectively below and above one. This works for every half-step simultaneously because there are only finitely many of them and \(\rho'>0\) is fixed for each step in the resonant case. Choose one common \(r\) first, and then sufficiently large finite \(z\) for each step. This proves the desired equality with strictly positive weights. The unobserved vector component is exactly \(Y(c,\rho')\), as required by (AE1). The three distinct abscissas give affine rank two in the \((x,q(x))\)-plane by strict convexity. The thickening from Section 3 therefore gives (AE3) in the full feature space. This proves the induction.

Apply this to any finite collection of desired marks and combine the finite trees, retaining distinct copies of repeated states. The argument determines no single uniform upper bound on their hidden coordinates or on their sizes as a family of trees. Finiteness before the final choice of the core cutoff is all that will be needed.

## 5. Exact reversible realization of the finite trees

Choose a sufficiently large low cutoff \(R\) in [CL](cubic_law.md), including all the fixed spectral directions used above and every mode of \(f^2\). The finite tree and the neighborhoods allowed at height zero can be chosen **before** this cutoff, as follows. For a half-step \(b\) choose \(0<\alpha<b\) so small that \(1+\alpha uY_1\ge3/4\) throughout the unperturbed core for both \(u=l,d\). This uses the uniform bound on the observed core label alone. Put \(w=(b-\alpha)/(1-\alpha)\in(0,b)\). At a terminal state \((u,0)\) assign mass \(w\) to itself and mass \(1-w\) to the old core with that relative density. Then the observed mean is \(bu\), the other means vanish, and
\[
           \mathbb E_{\rm old}\,q(Y_1)=
           \mathbb E_{\rm old}\,Y_1 q(Y_1)=0
\]
by the first three moments with \(T=\int f^3\). The desired mean of \(q\) is thus zero. For a leaf near this terminal value, send mass \(w\) to that same terminal and use the same outgoing core density plus the linear correction
\[
             b(x-u)Y_1+\sum_{i>1}(D_b Y)_i Y_i .
\]
This is the additive change of the *unconditional* density on the core after multiplication by \(1-w\). Its observed and unobserved means are precisely the needed changes. Its \(q\)-moment is \(\langle f^2,D_b Y\rangle\) because the \(Y_1 q(Y_1)\) integral vanishes. It uses only finitely many fixed low modes with uniformly bounded core values. Choose the two neighborhoods small enough for a strict positive margin for every half-step, independent of the final \(R\). This validates the base case used above.

Give the rare states increasing masses through successive depths, with separate terminal states \(l,d\) at the largest rare mass, and add a small global strictly positive symmetric density as in CL. Correct the core by the polynomial moment procedure there. Interior rows need only the unit and the features in (AE3). The unobserved coordinates outside \(E\) are zero at rare sites, and their background means vanish. The latter is also true of all low residual columns by the corrected global moments. Each new reversal into a rare row has mass \(O(R^{-B})\) from each predecessor for the chosen exponent \(B\). The strict interior in (AE3) thus solves the normalized remaining equations exactly. This is where the full-dimensional perturbations of the unobserved labels are needed when children are allowed to have \(r\ne q(x)\). The CM1 and CE4 trees, which use a smaller affine space with all the rare residuals zero, do not require this thickening.

At leaves and terminals the core Gram correction of CL Section 5 restores the exact means and killed residual after the tiny incoming reversals, global background and core density change. For the terminals retain the loop \(w\) in addition to the background. Symmetric core repair by (CL7) is compatible because the global first, second and third moments are unchanged. In symmetric counting coordinates all terms touching a rare state are small in norm except for the two designated terminal loops. On the complement of the unit and the low modes the norm is bounded by \(w+o(1)<b\) at each half-step. This follows by comparison with the rank-\((1+|I|)\) low kernel on the **combined** law, exactly as in [CM1](cubic_cone.md). There are no primary or secondary slots here. All claims hold at one sufficiently large finite cutoff.

Every observed square lies in the specified low prefix on the smooth side. The difference between the atomic square and the corresponding low vector is killed by every half-step. The full cubic low data give the required compression for the middle letter in a fifth insertion. Squaring each half-step gives the required positive semidefinite reversible transition at the original time. The absolute complementary bound gives the whole closed cutoff, and the pair discrepancy remains killed. Thus every mixed positive-gap observation through five agrees. The finite site set can be placed on a line at arbitrary prescribed positive spacing with a finite jump cap. Finally undo the initial sign change of \(f\), if any. This proves the finite-support part of AE. \(\square\)


## 6. Independent checks of CE and the infinite-support case

Let \(\mathcal S_+\) be the additive semigroup of nonempty sums of the specified finite positive list. It has a positive smallest element and finitely many elements below every finite threshold. For a smooth conditional product matrix, the series over unobserved energies in [CE](cubic_dual.md) is absolutely and uniformly convergent on this semigroup by the Cauchy–Schwarz inequality applied to the two sequences of projection norms. The sum tends to zero at infinity. It lies in the closed subspace (CE1) of \(c_0\). For an actual comparison Jensen's inequality gives the necessary nonnegative conditional covariance at each state. Strict positivity at each time is equivalent to a positive uniform margin for a fixed site because that covariance matrix tends to the identity and the time set is locally finite. Separation in \(c_0\) is by a summable list of real symmetric matrices using the trace pairing. Positivity on individual positive rays forces this list to be positive semidefinite. Taking finitely many coordinates close to \(-I\) from above establishes the stated infimum. This proves (CE3) in both directions. Merely satisfying the single-site feasibility condition should not be substituted for the construction of successive rows.

The completeness condition in CE is sufficient. The following details address the two independent sizes in its construction.

* Choose an initial finite prefix \(I_0\) and a fixed noise size using the common positive lower bound for the finite working time list. The absolute heat tail and the additive bounds for the noisy coordinates ensure positivity of the mixed kernel through \(I_0\) when the second sample comes from *any later* core. The later cubature need not be a refinement of the earlier one. At one fixed sample and common sign the independent five-point noises span a product grid. A polynomial of degree at most two in the indicated features vanishing on the entire grid has zero coefficients. Thus the moment hull of the **linear coordinates and observed quadratic monomials** is full dimensional. Its target at a source \(w\) from the initial core has all old transition probabilities positive, so is an interior point. Take the minimum margin over this finite list, the working steps and the zero source.
* The first stopping time \(T\) is fixed using only the observed decay and that initial tolerance. Tail offsets \(D_s y\) can have coordinates both within the unobserved part of \(I_0\) and outside \(I_0\). At a first-stage transition, subtract this offset from the successor mean. Its observed component is zero and no cross terms with it appear in the observed second moment. Formula (CE5) now puts the desired central covariance within the chosen error of the small positive scalar covariance. Use the **positive** tail-ball radius \(\gamma\) described after (CE5) when arranging the eventual reverse probabilities. The zero-deviation observation in that paragraph applies to a deterministic forward offset alone. It is generally not safe to keep a fixed exact tail in all rare states after adding a background and reverse transitions. Taking \(\gamma\) small relative to the finitely many first-stage tolerances is independent of the dimension of the eventual \(y\) by the fixed norm bound on \(A\).
* For transitions into or inside the second stage, subtract the arriving offset from the mean again. The residual tail is \(D_t z\), strictly inside its prescribed ball by the gap to the first nonconstant energy. The observed second moment has error at most \(\epsilon_*+\|A\|\gamma\) in addition to the designated first-stage or core target. The interior tolerance at zero covers crossings from the first stage because \(T\) is larger than all working steps and the last first-stage observed means are small. The actual finite supports can now be chosen in the finite tail space after \(y\) is known, containing a ball strictly larger than the contracted one. These convex hulls therefore absorb all small reverse probabilities in the actual finite span.
* The second stopping time \(T'\) is chosen only **after** \(y\), and may depend on its weighted norm. A crossing past \(T'\) then has a core source in the initial finite list, plus the decayed offset and a small contracted tail. The latter two contributions to the density are uniformly small by the polynomially weighted smooth estimates of CL. The same linear density has the correct new second moment by the unperturbed core's cubic identities. Since all the rare supports and their vector values are now finite and fixed before the final \(R\), the positive perturbation and reversible correction of CL apply as proved in the [conditional-law audit](audit_cl.md).

When \(f^2\) has infinite spectral support the scalar annihilator of (CE1) necessarily vanishes: after dividing by the exponential of the earliest nonzero coefficient and taking \(\mu\to\infty\) through the unbounded support, all later terms tend to zero by domination by the summable absolute coefficients. This gives completeness at every finite list of generators or half-times. No third-moment hypothesis was used here. In the finite-spectrum argument originally given in CE4 the favorable sign follows from the displayed identity for \(c-q(m)\) even at \(p=2\), and its upper chord is strict. At the two terminal states the unequal roots \(l,d\) indeed give zero \(q\)-mean on the prescribed row since \(\mathbb E Y_1 q(Y_1)=0\). The reverse flows in that original tree alone satisfy the affine relation between its two active features. The larger branch construction in this note explicitly adds the extra freedom needed to allow all the signs.


## 7. Placement checks and quantitative bounds

For infinite support, the dimension \((r+1)\lceil d_M/2\rceil\) given by CE uses the actual manifold dimension \(d_M\) and the rational rank \(r\) of the original time list. Choose common positive half-generators. Completeness holds at this auxiliary finite list by the scalar annihilator argument. The two effects for \(F^{-1} B F^{-1}\) are positive semidefinite since \(\|F^{-1}\|\le2\) and \(\|B\|\le L_0\). Their sum is the identity and weighting their difference by \(4L_0\) gives the exact specified operator. The adapted output basis in each effect gives the uniform prefix bounds independent of the effect values, so the path length and terminal estimates of [FMU](../equivalence_20261227b/five_mixed_upper.md) still hold after the choice of \(F\). The marked points requested for the final model are separate rare outcomes in the common conditional law. They need not be among the very large internal roots used to implement the effects. The only mark bound used to estimate \(D_{\rm pr}\) is the unperturbed core bound since all primary variables vanish on the rare states. The ordering and cross terms are exactly those checked in [CA](audit_cl.md). This gives the asserted dimension uniformity in the requested marks.

In dimension four and \(r\ge2\), the two effects admit the same ordered coordinate choice on the packet list of [MD, Section 3](../equivalence_20261227b/mixed_device.md), since the support estimate there depends only on the fixed number of effects. At rank one here are details for the modification of [FP, Section 5](../equivalence_20261227b/five_max_plane.md). Set the primary support to its first fast block \(H_0\), with the positive mask there equal to the fixed \(\cos\theta_0\). All other primary multipliers vanish. For the high target \(B\) in CL8, each diagonal block has a common finite norm bound \(L_1\), and all nonadjacent cross blocks against an earlier prefix have the same rapid decay at the upper energy as in FP, by the separated-energy estimate. This follows since the arbitrary \(D_{\rm pr}\) term is entirely inside \(H_0\). The adjacent blocks may have norm up to a fixed \(L_1\) as well, without any smallness requirement.

Use a separate diagonal device on each \(H_j\) costing one half of its ordinary Gram. If \(P_j\) is the invertible unrotated terminal of that device before this scaling, \(\|P_j^{-1}\|\le2\) by (P6). The two effects
\[
         \tfrac12\left(I\pm
                 2P_j^{-\mathsf T} B_{jj} P_j^{-1}/K_0\right)
\]
with a fixed \(K_0\ge8L_1\) give the required exact diagonal compression by weighting with \(\pm K_0\) after the scaling \(1/\sqrt2\). Triangular factors of the effects, interleaved by row, preserve the prefix bound of FP. Use its two-block paths and the same fixed amplitude bound \(\kappa\), enlarged for example to \(64(1+L_1)\), on all rectangular interactions. Take \(\omega=8\|B_{jk}\|/\kappa\) in the two-block costs and likewise on a whole earlier prefix in a distant interaction. The overlap contractions \(P_j^{-\mathsf T}B_{jk}P_k^{-1}/(\omega\kappa)\) then have norm at most one half. Each adjacent cost is at most \(1/8\), with at most two per input. All other costs together are less than \(1/8\) for large \(R\) by the summable fast-block estimates of FP. Fill the unused diagonal Gram with its zero-mark paths. Placement and localization are unchanged, because the support and width bounds have the same fixed constants up to absolute enlargement and the far interaction amplitudes still decay rapidly. This verifies the two-coordinate claim in the scalar rank-one case.

For the bounded case one can also give an explicit upper constant. At one listed time \(t\), let \(b=e^{-t\lambda}\), let \(b_i=e^{-t\mu_i}\) denote the \(h\) distinct remaining multipliers, and let \(D\) be a row-sum norm bound on the inverse matrix \((b_i^j)_{1\le j,i\le h}\). Write \(D=0\) when this list is empty. For \(M=\|g\|_\infty\),
\[
      |B_i(x)|\le D(M^2+1+|T|M).
\]
For \(h>0\) fix \(j\) so large that \(hD\max_i(b_i/b^2)^j\le1/4\), possible by the strict inequality in the bounded case. For \(h=0\) take \(j=1\). Taking the supremum in Jensen without assuming its attainment yields
\[
       \tfrac34 M^2\le b^{-2j}+\tfrac14+
                        |T|(b^{-j}+\tfrac14)M .
\]
The larger positive root of the resulting quadratic is a comparison-independent upper bound. All its inputs use the measured square support and the given time, with no spatial constants. This also gives a direct proof of the bounded half of AE, avoiding any subsequence selection.

The new finite trees in Sections 2–5 solve a realizability question at fixed positive times. Their existence does not imply uniform bounds on the number of rare outcomes, jump radius or the reciprocal of a small probability as the prescribed list of marks grows. Each output model itself is bounded and uses positive probabilities.
