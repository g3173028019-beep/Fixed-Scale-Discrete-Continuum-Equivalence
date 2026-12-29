# Independent review of the current and lift estimates

**Verdict.** I find no blocking error in [NC, NC2 and NC3](next_currents.md) or [NS](next_spectra.md). The cubic conditioning bound applies to Laurent coefficient maps and the linear bound in NS concerns the actual restricted lift under a spectral-location hypothesis. They are consistent. The escape construction satisfies its advertised finite rank and isometry properties, with a nominal rank budget distinct from its actual zero boundary.

Three scope details are useful. All stacked presentations in NC use the **same** \(P,\pi,g_\nu,g_{-\nu}\) on the same finite set. When using a subfamily the space \(F\) must include the adjoint ranges of the maps being tested. The cubic estimate for a stack under (NC6) uses one common temporal weight \(\rho\), though the transverse Hilbert norm may mix the components and labels arbitrarily. Section 3 below gives a single approximation statement for a continuum of weights, and Section 5 gives a second conditioning estimate for physical frequency slabs.

## 1. Stacking and the common rank budget

Let \(\widehat P\) be the counting-coordinate step. On an interior coordinate vector, reversibility gives
\[
 \sum_z \sqrt{\pi_z}\,a_z\,\widehat P(z,y)
       =\sqrt{\pi_y}\sum_z P(y,z)a_z .
\]
Inserting \(g_\nu(z)\) or its conjugate gives the two other identities. The smooth summand uses the adjoint of the opposite-sign propagated identity, as stated. These are equalities on exactly the same coordinate subspace of codimension \(e\) for every map. After taking any finite direct sum each error still vanishes on that subspace, so its rank is at most \(e\), with no factor for the number of maps.

For any positive definite transverse inner product, the adjoint range in the site space is the orthogonal complement of the kernel of the map, since the domain is finite dimensional. Thus the common \(F\) is independent of all the chosen norms. Starting with the zero space and adding maps that increase the adjoint span constructs a finite generating subfamily in at most \(|S|\) choices. Its stack \(\mathscr H\) is injective on \(F\) and zero on \(F^\perp\). The space \(F\), the compression \(B\), and the projected boundary \(Z\) may now be kept fixed for all the maps, including ones omitted from this finite generating list.

Restricting the stacked heat equation to \(F^\perp\) shows that \(E_F P_S|_{F^\perp}\) has rank at most \(e\), by injectivity on \(F\). Hermiticity gives the other block. On \(F\), \(\mathscr H B-K_0\mathscr H\) has rank at most \(e\), so \(\dim\ker B\le e\). In the two phase equations the crossing block costs at most one further \(e\). Subtracting the shifted heat equation gives
\[
           \operatorname{rank}((\mathscr H A-T\mathscr H)B)
                  \le3e
\]
and the adjoint-phase analogue with \(A^*,T^{-1}\). Removing \(B\) costs its nullity, hence at most another \(e\). Composing the two identities gives \(\operatorname{rank}(A^*A-I)\le8e\). The extension of the isometry on its kernel of agreement to a unitary therefore costs at most \(8e\) ranks. The translated Laurent heat actions obey the required commuting and Gaussian identities on the polynomial space by the monomial multiplication rule. This is enough for [ED](extended_dispersion.md), whose spectral argument uses Hermiticity of the finite compression and unitarity of its corrected phase. Neither boundedness nor unitarity of the auxiliary Laurent phase on a completed weighted space is needed. If \(e=0\), (NC3) and the nullity bound force \(D=0\), so all nonzero-map conclusions with \(r/e\) occur only at \(e>0\).

## 2. Cubic dispersion and the central tilt

After regularizing \(B\) at its kernel, (NC4) still holds with \(c_0+1\). For \(C=B/\rho\), \(D_0=A_0/\rho\), the inverse defect is obtained by multiplying \(L_0 C-D_0 L_0\) by the respective inverses and a minus sign. The two squared identities therefore hold together off codimension \(4(c_0+1)e\). On a singular interval of log width \(w\), positivity of \(C^2+C^{-2}\) and the inequality \(\sigma\|\Pi_E y\|\le\|L_0 y\|\) give the factor \(2e^{2\delta+w}\) in (NC7)'s application. At log distance exceeding \(\delta+w/2+\log 2\) from \(\log\rho\), one of the two powers is at least \(4e^{2\delta+w}\). Thus each unit vector in the tested intersection carries at least half its squared norm inside the common \(B\)-projection. Summing over an orthonormal basis gives the trace inequality exactly as stated.

The common projection depends on \(w,\delta,\rho\), not on the lower endpoints of the tested singular intervals. This permits summing its trace only once. The other loss is \(O(e(l+W/w))\), and \(w=\max(1,W^{2/3})\) gives the claimed exponent \(1/3\). In particular \(\sum_{j\ge Ce}\exp(-2c(j/e)^3)=O(e)\). This proves the Hilbert–Schmidt bound and positive condition-number bound of (NC8), even with an exact kernel. The weak \(L^{3/2}\) conclusion follows from the rescaled estimate \(\mu(I)\le C|I|^{1/3}\) for finite unions in any vague limit. Finite unions of bounded open intervals suffice by lower semicontinuity and outer regularity. No mass-tightness hypothesis is implicit.

For (NC6), the left time action shifts \(b\) by one with no change of the right transverse coefficient. Its weighted norm and inverse norm are \(\rho,\rho^{-1}\). It matters that the transverse inner product is the same at all times. Once that condition holds, the constants do not depend on its conditioning. The stronger coefficient estimates in NC Section 5 additionally use orthogonality of different **monomials**. They are not derived in a general mixed transverse metric.

On multiplying a label by \(T_\nu U\), the exponent changes by \((1,\nu,(b+1)\nu)\) and the scalar is
\[
                  \exp(-(b+1)Q(\nu)-2D_Q(\nu,w)).
\]
At step \(j\) this gives exactly \(-2D_Q(\nu,w)-Q(\nu)((2j-1)b+j^2)\) in the logarithm. Summing uses \(\sum_{j=1}^k(2j-1)=k^2\). After squaring, the two signs supply a term at least \(\exp(4k|D_Q(\nu,w)|)\) times the common heat factor. The physical bound \(G^{2k}E(A_k)\) for each sign is Jensen's inequality and stationarity after zero extension. A coefficient multiplier \(\exp(2D_Q(\zeta,v))\) changes the squared weight by \(\exp(4kD_Q(\zeta,\nu))\) on the positive path, yielding the center \(w-\zeta\) with the stated sign. The upper support cutoff beyond \(C_0R^2\) refers to the untilted center. The estimate with a moving center is asserted on \(CR\le M\le C_0R^2\), where the proof needs no upper bound on \(\|w-\zeta\|\).

Taking \(k\asymp M/R\) with a small fixed proportionality factor absorbs \(O(Rk^2+k^3)+2k\log G\) into the linear \(kM\) gain. Similarly \(k\asymp_\epsilon R\) works for time \(b\le-\epsilon R\). For an approximation in Hilbert–Schmidt norm one must take a square root of (NC13). Enlarging \(C'\) in \(M=C'(R+\sqrt{Rt})\) pays for this and the prefactor. If that threshold exceeds the untilted support, the exact chart suffices. The count \(O(R^{d+1}(R+\sqrt{Rt})^d)\) gives \(R^9,R^{11}\) in dimension four at \(t=R,R^2\), respectively. A right monomial recentering changes the coefficient norm, as the source states.

## 3. A common spatial projection, including changing weights

For each transverse functional \(\lambda\), the evaluation vector with entries \(\sqrt{\pi_y}\sum_b z^b\lambda(C_{y,b})\) has its **complex conjugate** in the adjoint range. This follows simply by testing the kernel, so even a functional initially specified only algebraically on transverse labels poses no difficulty. The heat identity and the common boundary imply (NC9) for that conjugate at \(\bar z\). For an arbitrary subfamily use the conjugate space for the unconjugated evaluations. With the full family \(F\) itself is conjugation invariant. Indeed conjugate the coefficients and send \((b,v,w)\) to \((b,-v,-w)\), which exchanges the two phase letters and preserves the real cocycle. This takes allowed presentations to allowed presentations. The smooth summand is real as well. One can include these reflected presentations in a selected subfamily if needed.

In (NC10) the strip extension has total width at most \(W+2lh\), and its spectral dimension is bounded by (NC3). The two exact Neumann expansions use \((B-z)\xi\in Z\), with inverse powers only above the upper cutoff. Their remainders are orthogonal, with total norm at most \(e^{-kh}\|\xi\|\). Since \(h=t^{2/3}\) and \(k=\lceil t^{1/3}\rceil\), this is at most \(e^{-t}\|\xi\|\). The extra dimension is at most \(2lke\), including zero modes via the low expansion. The proof works uniformly over the arguments of the complex time parameter and over all presentations. The physical heat-column bound (NC11) follows by Bessel's inequality with projection mass at least \(1-e^{-2}\).

**Additional consequence.** Let \(\Pi\) project onto the single \(W_*\) of (NC10), and let \(V_b:\mathbb C^S\to E\) be the coefficient matrices of any finite stack, with \(V_b e_y=\sqrt{\pi_y}C_{y,b}\). The transverse space \(E\) may use any fixed Hilbert structure on the finite coefficient span. For every \(\rho\) with \(\log\rho\in I\) one has the simultaneous positive matrix inequality
\[
     \sum_b\rho^{2b} V_b(I-\Pi)V_b^*
                \ \le\ e^{-2t}\sum_b\rho^{2b} V_b V_b^* .       \tag{RS1}
\]
Indeed apply (NC10) to \((\sum_b z^b V_b)^*u\) for arbitrary \(u\in E\) and \(z=\rho e^{i\theta}\), square and integrate over \(\theta\). Orthogonality of the scalar exponentials gives (RS1). In particular
\[
                  \|L(I-\Pi)\|_{\rm HS}\le e^{-t}\|L\|_{\rm HS}
\]
for every such weighted stack, with **one** physical projection. The common projection also works for a direct sum of separately weighted stacks with different \(\rho\)'s in the interval union, by summing the squared bounds. For mixed weights within one application of (NC5), a direct sum of temporal shifts at distinct moduli has (NC4) with \(\delta=\max_i|\log\rho_i-\log\rho|\). The zero-\(\delta\) assertion does not automatically apply to that direct sum.

Finally, the critical rank lower bound uses a nonzero center and all signed basis letters on the required neighborhood. Translates of a nonzero component are independent by the formal domain property. One good shell with \(e=O(R^{m-1})\) and \(r\gtrsim R^m\) gives the cubic condition lower bound. Choosing \(t=c_\eta R^3\) in (NC10) for a singleton gives the common spatial approximation. In the pointed transfer one fixes a finite support and a finite radius before taking representatives. The common inequalities are uniform in every ordinary choice of the coefficients and reversing weights. This reasoning does not assume a nonzero standard part for an infinitesimal singular value.

## 4. Joint spectral location and conditioning of the true lift

In NS, write \(C=H^*H\) on the reached restriction \(F\). The intertwining rank estimate for \(H X_i-\mathcal X_i H\) follows on unrestricted sequences from the regularized heat and its inverse, followed by the bounded-rank corrections making \(X_i\) Hermitian and invertible. The commutator bound \([C,X_i]\) can instead be obtained from the bounded equations for \(H B-KH\) and \(HV_i^{\pm1}-T_i^{\pm1}H\) and their adjoints. These give \([C,B]\) and \([C,V_i]\) of rank \(O(e)\). Inverses and products of the finite matrices and bounded-rank corrections preserve the estimate. One never needs an adjoint of an unrestricted-sequence map. Constants in the finite rank estimates are uniform over a directly measured basis. If a different fixed basis is built from products of the measured shifts, its fixed word lengths enter those constants.

Selecting each dyadic scale once bounds the count by \(C(L+w)\), including degenerate intervals. The term \(2s\sigma/(\sigma^2+s^2)\) is at least \(4/5\) for \(s\le\sigma\le2s\), and the sum over all selected \(s\) is bounded by 8 by geometric summation. Hence there is one well-normalized map \(Y\) on the entire targeted set of singular directions. The commutator rank of the sum of resolvents costs the number of scales, while the dimension of the smooth frequency target is charged only once. The bounded rational filters in (N3) may first be applied on unrestricted sequences since their denominators are nonzero at the smooth diagonal values. The resulting maps land in the actual Hilbert space and are bounded. Telescoping products against the identity on the input subspace uses the contraction norm of the preceding factors and does not require exact joint diagonalization. If every targeted projection misses at most \(\epsilon\) in norm on that subspace, the per-factor error is at most \(2\epsilon\), and the lower bound for \(Y\) loses only \(\sqrt{1-\epsilon^2}\). This proves the stated stable version.

In the trace estimate, \(\|Y Z\|_{\rm HS}^2\ge(4/5)^2\operatorname{tr}(E_H(J_0) Z Z^*)\). The difference in (N3) has norm at most \(2C_Y\), so the squared Hilbert–Schmidt loss is \(O_d((L+w)e)\). On the smooth side the product of the scalar filters has squared modulus bounded by a fixed constant times the exponential in (N4). Positive and negative finite eigenvalues are both allowed. Lattice packing after the independent affine forms \(x_i\) gives \(O_Q(\prod_i(1+W_i))\), uniformly over the centers. For the energy shell the enlarged radial thickness adds \(O(\sqrt{1+u+v})\) to the squared-radius difference, yielding exactly the stated \(d\ge2\) estimate after summing the geometric tails.

The term \(C_Q(1+U)^{d/2}\) in (N6) is \(o(D)\) for \(U=o(D^{2/d})\). At fixed small \(c_{\eta,Q}\) and \(U=c_{\eta,Q}D^{2/d}\) it is at most the required small fraction of \(D\). The loss \(O(e)\) from zero modes is lower order on the critical balls. At \(d=4\) the resulting scale is at least order \(R^{13/2}\). Conversely a fraction \(\beta\) at energy \(O(R^2)\) has smooth count \(O(R^d)=o(D)\). Omitting at most \(\beta D/2\) singular directions forces \(L+w\gtrsim_\beta R\) as \(e=O(D/R)\). One interval containing the middle fraction gives the claimed exponential condition lower bound. These deductions concern \(B\) on \(F\). They do not require all the spectrum of the principal matrix on the full site set to belong to \(F\).

## 5. Conditioning after restricting the smooth frequencies

There is a direct additional use of the NC argument on the actual \(H\). Let \(\Pi_{\mathcal J}\) be the smooth coordinate projection onto a slab \(x_i(p)\in\mathcal J\), for one ratio and a finite interval of width \(v\), with arbitrary center \(a\). Put \(H_{\mathcal J}=\Pi_{\mathcal J}H\). For any union of \(L\ge1\) log-singular windows of total width \(w\),
\[
  \#\{j:s_j(H_{\mathcal J})>0,\ 
                \log s_j(H_{\mathcal J})\text{ in the union}\}
                               \le C_Q e(L+v+\sqrt w).          \tag{RS2}
\]
Indeed \(H_{\mathcal J} X_i-\mathcal X_i H_{\mathcal J}\) has rank \(O(e)\) by (N2), now with a bounded invertible target on the slab. Its norm and inverse norm fit (NC4) at \(\rho=e^a,\delta=v/2\). The singular-interval proof of NC applies with \(X_i\) in place of \(B\). By (ED4) and the one-step dilation count, a log interval of length \(h\) for \(|X_i|\) costs at most \(C_Q e(1+h)\) dimensions. Thus the total estimate before choosing the subdivision width \(u\ge1\) is
\[
                      C_Q e(L+w/u+1+v+u).
\]
Taking \(u=\max(1,\sqrt w)\) gives (RS2). This controls a single ratio slab even when its smooth lattice count is infinite. If its rank is comparable to \(R^m\) on the critical balls and \(v=o(R)\), its positive condition number is at least \(\exp(c R^2)\). For a heat slab \(-Q(p)\in\mathcal J\) the same reasoning uses (NC5) itself and gives \(C_Q e(L+\sqrt v+w^{1/3})\), with the corresponding cubic condition lower bound if the rank is comparable to \(R^m\) and \(v=o(R^2)\). These results use singular values **after** smooth frequency projection, which need not equal those of \(H\) in (N1).

## 6. Escape example

The finite grids in NS have disjoint low and high slots for large \(R\), and the translated high source cubes can be chosen pairwise disjoint and symmetric. The positive lower bound on the fixed low heat polynomial dominates the high contribution \(2(2R+1)^d e^{-R^4}\). The Fourier multipliers are real, even and nonnegative with value one at zero. This gives a strictly positive stochastic kernel on each block and a positive semidefinite step.

The added operator \(E\) has orthogonal columns with squared norms \(\beta\) on the fixed low modes and \(\rho_R\) on each assigned high cube. Since each cube list at a fixed \(R\) is finite and \(\rho_R\to0\), \(E\) and \((I-E^*E)^{1/2}-I\) are compact. The constant and the measured low phase columns have the mass scaling of the new probability law on every component. The original phase errors remain compact after the diagonal input change, by adding the commutator of the phase shift with that compact correction. The added errors are compact because both terms factor through \(E\). The prescribed heat intertwining holds on every assigned frequency.

On \(S_R\), the common low slot across blocks has norm \(\sqrt{\rho_R}\), as does each separate high column. Thus the restricted lift has condition number one. There are \(O(|\Omega|+N_R R^{d-1})=O(R^{m-1})\) possible face or low exceptions for each cyclic shift and for its inverse. Choosing the source centers on a ray transverse to every one of the finitely many forms gives simultaneous escape of the ratio coordinates on all interior high slots. The exceptional faces have vanishing relative size. The actual boundary of \(S_R\) is empty, and the rank budget here is only nominal. The construction does not meet the exact phase propagation, bounded degree or complete cutoff assumptions of a genuine critical comparison. This is precisely the limitation stated in NS.
