# AC. Calibration, phase rank and polynomial first integrals

**Audit.** [RC](rf.md) passes, including the uniqueness of the calibrating forms, the smoothness argument at exceptional velocities, the lifted action and the smooth finite-cover splitting. The estimates in Sections 1 and 2 below explain the particularly sensitive steps. The argument gives a diffeomorphism of a finite cover with a product. It leaves the metric on that product to be determined.

**Further conclusions.** The same frequency hypothesis gives a complete algebra of polynomial first integrals of the geodesic flow, of dimension growth exactly \(L^{2d-s}\) through velocity degree \(L\), where \(s\) is the generic phase rank. Its Poisson center has growth exactly \(L^s\). One finite family of polynomial first integrals separates the full generic orbit tori. The proof uses frequency polynomials in all tangent fibers, including through collisions. Sections 3–7 contain the details. Sections 8–9 give a restriction on zero-drift periods and a sufficient condition for parallel representatives.

Use a smooth embedding \(F\) of the closed connected \(d\)-manifold \(M_0\) with finite trigonometric expansions along every geodesic. The uniform bound on the number of terms, Nash embedding and metric, and virtual abelian rank \(b\) come from [RF](../dcet2/review_frequency.md) and [DG](../dcet2/audit_geodesic.md). All assertions apply also to the connected finite Riemannian cover \(M\) in RC by pulling back the embedding as an immersion where specified. In particular a genuine embedding is available downstairs. The hypotheses giving these results from exact observations are those of [DR](../dcet2/duality_record.md) with an embedding, or its [immersion reduction IA](../dcet2/lead_aspherical.md) on the fully reached quotient. They include all orders and either infinitely many common steps with a uniform jump bound or a finite list of rational rank strictly above the candidate placement dimension.

## 1. Uniform drift and the minimizing field

The amplitude and phase data in RC §2 are globally bounded in amplitude, including near collisions, by time averaging on each fixed geodesic. A regular component has one torus given by the integer frequency relations holding identically. Its position maps extend at accidental resonances by closure. In the finite cover one integer \(p\) kills the entire permutation monodromy. Multiplication by \(p\) on the domain torus thus gives a lift from any chosen sheet, even for a nonnormal cover. The displacement estimate (RC2) follows by integrating each lifted torus map against a smooth integral coordinate map of the cover. Its derivative in phase is uniformly bounded on each component since the immersion has a uniform least singular value and the fixed character list is bounded. Its matrix on first homology is locally constant. Subtracting this matrix leaves a periodic displacement of uniformly bounded oscillation on a fundamental cube. The finitely many components and lifted sheets give one common error bound. In lifted Nash charts the homology matrix contributes just constants. The limit \(D\) is continuous, by the estimate and continuity at fixed times on the dense regular set, and locally semialgebraic, by closure of its regular graph. The recurrence argument for an individual state uses its actual numerical torus. Lifting its velocity-state map after multiplication by \(p\) gives recurrence of the entire lifted state, including at exceptional velocities.

For \(m(h)=1\), the infimum formula for \(u\) has lower bound \(-d(y,o)\) since \(h(k)\ge-d(o,ko)\). It is equivariant by changing the index \(k\). Its difference from \(h\widetilde A\) descends to a bounded continuous function. The equality \(hD=1\) is achieved over each point by choosing near-extremizing deck translations of unbounded lengths and taking a cluster velocity. Along a maximizing geodesic, any positive calibration loss on one segment would recur on disjoint translates by continuity and recurrence. Additivity and the uniform bound from (RC2) then give a contradiction. This applies to every equivariant 1-Lipschitz function.

The two distance supports have the same differential and uniform quadratic remainder, in local charts with the cover injective on the required small balls. For a direct Lipschitz-gradient estimate, let \(h_0=|x-y|\) in these coordinates. Write the remainders at \(x\) for \(y\) and \(y+h_0 e\), and the one at \(y\) for \(y+h_0 e\). Subtracting gives
\[
         |(du_x-du_y)e|\le 6C h_0
\]
for each coordinate unit vector, with \(C\) a uniform remainder constant. Thus the initial field \(V\) is Lipschitz. It is uniquely determined by the maximizing property, since the two supports force \(du_x\) to be the covector dual to any maximizing vector. Uniqueness of the extremal closed representative follows once it is smooth. Any other smooth closed representative of the same sup norm would lift to the differential of an equivariant 1-Lipschitz function with the same calibration.

## 2. Shear, regularity and splitting

At each initial point and velocity the line continuation of [RF1](../dcet2/review_frequency.md) gives (RC4). The argument at a velocity with fewer than the maximal number of terms only needs a basis of transverse directions whose affine lines meet the regular locus. A homogeneous polynomial detecting that locus has dense open nonzero set. The continuation argument is local through the initial parameter on each such line. Removable frequency poles also follow from the polynomial extension proved in Section 3 below. Bounded amplitudes give removable singularities on each line. Thus the derivative formula with powers at most one of time holds even there, with constants allowed to depend on the initial state.

On the smooth cells of the semialgebraic maximizing graph, \(Y(t)=d\phi_t\) is a Jacobi tensor, invertible at every fixed time by the bi-Lipschitz flow property. The identity \(Y^\top Y'=Y'^\top Y\) follows by differentiating the difference and using symmetry of the Jacobi curvature operator, together with symmetry at time zero. The integrated exterior norm of \(dF\,Y\) is bounded by change of variables, using the Lipschitz images of the exceptional null set. A nonzero leading positive power in its exterior expansion forces the long-time average of the exterior norm to diverge at that point. Indeed on the final half of each long interval a nonzero finite trigonometric sum has positive lower mean absolute value by its boundedness and its positive mean square. The preceding powers have lower order in this estimate. Fatou's lemma applied to integer averaging lengths suffices to exclude all these leading coefficients almost everywhere. This yields a determinant bound uniform in time at each of almost all initial points.

Let \(P(t)=\int_0^t Y^{-1}Y^{-\top}\) and \(J=YP\) in a parallel frame. The symmetry identity cancels the two cross terms after differentiating twice, and \(J(0)=0,\ J'(0)=I\). For \(a(t)=\operatorname{tr}P(t)\), one has
\[
    a(t)=\operatorname{tr}(Y^{-1}J)
       \le C(1+t)\sqrt{a'(t)},\qquad
    \frac{1}{a(t)}-\frac{1}{a(T)}
       \ge C^{-2}\left(\frac1{1+t}-\frac1{1+T}\right)
                        \quad (0<t<T).
\]
Thus \(a(t)\le C^2(1+t)\), with no assumption on the limit of \(a(T)\). A linear-size singular value on a set of fixed positive time fraction would force inverse squared norm at least a constant times \(t^{2/(d-1)}\) there for \(d>1\), by the determinant bound, contradicting the last estimate. For \(d=1\) the determinant bound suffices. Hence the linear-in-time coefficient in \(dF\,Y\) vanishes almost everywhere. The derivatives of the distinct frequencies are zero on each smooth open cell. This yields one finite frequency list on the graph by finiteness of the cells and interpolation at fixed times.

A technical detail in using interpolation is to adjoin opposite frequencies **before** choosing the interpolation times. One can use distinct powers of a common phase step with no collisions in that enlarged finite list. The real cardinal functions are then obtained by conjugation and uniqueness. The amplitudes have a common Lipschitz bound by that finite interpolation. Passing from \(F\phi_t\) to \(\phi_t\) uses lengths of curves, valid for an immersion on a finite cover. The same bound for the inverse at negative time forces \(P(t)\ge c t I\) and \(|J(t)w|\ge c't|w|\) on the smooth cells. Each fixed-time inequality for the vertical tensor passes by continuity to every graph point. This rules out a common vertical kernel of the interpolation errors at any graph point. Finitely many scalar component equations with independent vertical differentials suffice by finite dimension. Their unique local implicit solution is \(V\) by continuity. This verifies the transition from Lipschitz to smooth, and in fact analytic, graphs.

For the torus action the product-domain lifting criterion in RC §7 uses that the identity-phase slice is exactly the covering map and the phase loops have been raised to the \(p\)-th power. On the dense one-parameter subgroup the lift agrees with the graph flow by uniqueness. The action identity and smoothness then follow. The invariance of \(V^\flat\) uses its closedness and constant norm. No isometry statement about the original metric is required.

For each unit stable direction \(z\), approximate it by large lattice multiples on rational rays. The uniform error in (RC2) forces a velocity above every point with drift \(z\). A supporting functional selects it uniquely. Thus two points of one exposed face would be the drift of the same field, and two normalized supporting functionals at one point would have the same smooth representative. A direction with rationally independent coordinates forces the torus action to have a full-rank evaluation matrix by taking the drift along its one-parameter subgroup. Averaging the closed integral forms over a complementary subtorus obtained from independent columns preserves their periods. The resulting map to \(\mathbb T^b\) induces an isomorphism on fundamental groups, and the prescribed finite covering pulls it back to a product. The pulled-back space is connected since the initial map is onto on fundamental groups. Its map to the new base induces an isomorphism on fundamental groups, so its fiber is connected and simply connected. This verifies (RC1) including possible twisting before the final finite cover.


## 3. Polynomial constants of the geodesic motion

Use \(TM_0=T^*M_0\) by the metric, with canonical one-form \(\alpha=p\,dq\), symplectic form \(\Omega=-d\alpha\) and \(i_{X_H}\Omega=dH\) for \(H=|v|^2/2\). Let \(\mathcal I\) be the algebra of smooth real first integrals of the geodesic flow which are polynomial in velocities with a finite degree bound. Equivalently these are polynomials in momenta. Write \(\mathcal Z\) for its Poisson center, and use a subscript \(\le L\) for the subspace of degree at most \(L\).

**Theorem AC1.** Assume the frequency property of RC. Let \(s\) be the dimension of the orbit closure of a generic state in \(TM_0\). This integer is the same on all generic regular components, and \(1\le s\le d\). Then
\[
 \begin{split}
 \dim\mathcal I_{\le L}&\asymp(1+L)^{2d-s},&
          \operatorname{trdeg}_{\mathbb R}\mathcal I&=2d-s,\\
 \dim\mathcal Z_{\le L}&\asymp(1+L)^s,&
          \operatorname{trdeg}_{\mathbb R}\mathcal Z&=s.
 \end{split}                                                     \tag{AC1}
\]
Here transcendence degree means the largest size of an algebraically independent family. There are finite lists of homogeneous elements attaining the corresponding differential ranks on dense open sets. A finite list in \(\mathcal I\) separates generic orbit closures. Every element of \(\mathcal I\) has Nash coefficients in the embedding charts. The same dimensions, transcendence degrees and Nash conclusion hold on every connected finite Riemannian cover. Separation on a finite cover by the lifted list alone is not asserted.

In particular the geodesic flow has a complete algebra of polynomial first integrals in the sense of noncommutative integrability. The generic rank of their Poisson matrix is \(2(d-s)\). Together the differential dimension and the differential index sum to \(2d\). For background on this notion and other sources of integrable geodesic flows see [Bolsinov and Jovanović](https://arxiv.org/abs/math-ph/0109031). The proof below produces polynomial central elements with independent differentials as well as the index count. In particular \(s=d\) forces ordinary Liouville integrability by polynomial integrals. For lower \(s\) we have not used an assertion that all the integrals commute.

### The frequency polynomial has no denominators

Use the Nash atlas of DG and the uniform term bound of RF. Take the actual maximum \(k\) of the number of vector terms on \(TM_0\), and a scalar linear combination \(f\) of \(F\) detecting all \(k\) terms at a maximizing velocity. For \(w=(x,v)\) and \(j\ge0\) put
\[
 a_j(w)=i^{-j}\left.\frac{d^j}{dt^j}f(\exp_x(tv))\right|_{t=0},
 \qquad D(w)=\det(a_{r+j}(w))_{0\le r,j<k},
\]
with \(i^2=-1\). Each \(a_j\) is Nash in local coordinates and polynomial homogeneous of degree \(j\) in \(v\), by repeated geodesic differentiation. The same assertions hold for vector jets of \(F\). The manifold \(TM_0\) is connected. By analyticity \(D\ne0\) on a dense open set \(O\). Here the characteristic polynomial with simple real roots the \(k\) frequencies satisfies
\[
 p(X)=X^k+c_1 X^{k-1}+\cdots+c_k,\qquad
           a_{j+k}+c_1a_{j+k-1}+\cdots+c_k a_j=0\quad(j\ge0).
\]
Its coefficients are rational expressions in the jets by Cramer's rule. They are symmetric in the frequencies, constant along the motion, and homogeneous of degree \(l\) in the velocity for \(c_l\). The open set \(O\) is invariant, since translation in time multiplies each scalar amplitude by a nonzero factor.

Each \(c_l\) extends analytically over **every** state, including the zero section. To see this, take the local ring \(R\) of complex-valued real analytic germs at the state, a convergent complex power series ring in \(2d\) variables. This ring is Noetherian and integrally closed by Weierstrass preparation and division, as in [the proof of unique factorization and Noetherianity in Lamel, pp. 12–13](https://complex.univie.ac.at/fileadmin/user_upload/p_complex_analysis/skriptenlamel/CRGeometry_2013.pdf#page=12). In \(\operatorname{Frac}(R)^k\) the companion matrix shifts the vectors
\[
                     (a_j,\ldots,a_{j+k-1})^\top
\]
forward by one. The module they generate over \(R\) is a submodule of \(R^k\), hence finitely generated, and has full rank by the nonzero germ \(D\). The matrix preserves this module. Writing its action on a finite generating set and applying the characteristic polynomial of that finite matrix gives a monic annihilator over \(R\), since the module spans over the fraction field. All roots of \(p\) are therefore integral over \(R\). Each coefficient \(c_l\) is integral and lies in the fraction field, so belongs to \(R\). The local extensions agree by uniqueness. Homogeneity at the zero section forces each extension to be polynomial of degree \(l\) in velocities by taking its Taylor expansion. These functions are Nash since their graphs are closures of semialgebraic graphs on dense open sets in Nash coordinate balls.

Write \(\Delta\) for the discriminant of \(p\), equal on \(O\) to \(\prod_{j<l}(\omega_j-\omega_l)^2\), where \(\omega_j\) are the real frequencies. This is a homogeneous Nash polynomial in velocities and a first integral. The extension shows in particular that all unit-speed frequencies are uniformly bounded, including at exceptional directions. Indeed the identity \(p(i^{-1}d/dt)F(\exp_x(tv))=0\), with the coefficients evaluated at the initial state, extends from \(O\) by continuity. At a missing frequency its nonzero amplitude would contradict the linear independence of distinct exponentials. Thus every actual frequency at every state occurs among the roots of its extended \(p\).


## 4. The local torus action and its moment map

Over \(O\), order the simple real roots \(\omega_j\) on a small connected open chart. The vector amplitudes \(A_j\) are determined by the first \(k\) vector jets via Vandermonde inversion. Use unit-modulus coordinates for phases with \(e^{it\omega_j}\), and additive real angular velocities. Put
\[
 \mathcal L=\{m\in\mathbb Z^k:m\cdot\omega\equiv0\},\qquad
 T=\{z\in(S^1)^k:z^m=1\ \text{for all }m\in\mathcal L\},\qquad
 \mathfrak t=\mathcal L^\perp\subset\mathbb R^k.
\]
Numerical relations outside \(\mathcal L\) hold only in a countable union of proper analytic zero sets. Call the remaining states generic. The torus \(T\) is connected by saturation of the lattice. Its dimension \(s\) and its character data agree on all such charts up to permutations. Here is a field argument which we will also use for descending first integrals. Let \(K\) be the field of fractions of complex-valued global analytic functions on \(TM_0\) polynomial in the velocities. Since the total space is connected and analytic, \(K\) embeds by restriction into the fraction field of analytic functions on every connected open chart. Adjoining all the roots on each chart gives a splitting field of the **same** separable polynomial over \(K\). A \(K\)-isomorphism between two such fields permutes roots and carries their relation lattices with them. A field automorphism fixing \(K\) likewise permutes roots and preserves the relation lattice. In particular \(\mathfrak t\) is carried to the corresponding subspace, and the orthogonal projection matrix \(Q\) onto \(\mathfrak t\) is carried into the other such matrix by simultaneous row and column permutation. This last statement concerns relabeling the entries, which themselves are rational constants.

Over the whole corresponding regular component the phase map is given in velocity-embedding coordinates by
\[
       \Phi_z(w)=\left(\sum_j z_j A_j(w),\
                        \sum_j i\omega_j(w)z_j A_j(w)\right).
                                                                    \tag{AC2}
\]
The map \((x,v)\mapsto(F(x),dF_xv)\) is a proper embedding, since \(dF\) has a uniform lower bound on unit vectors. At generic states (AC2) is in its image by density of the linear trajectory in \(T\). The same is true for all states there by closure. Acting by the geodesic flow \(G^t\) on (AC2) is the same as multiplying phases by \(e^{it\omega}\), first by closure on a generic orbit, then by continuity in the initial state. The expansion thus still uses all \(k\) frequencies detected by \(f\), so the output stays in \(O\) and in the same regular component by connectedness of \(T\). The phases on that component therefore define a smooth free action, with identity, composition and faithfulness following directly from the transformed amplitudes. For freeness use that every scalar detecting amplitude is nonzero. DG2 gives isotropy of each generic orbit by invariance and exactness of the symplectic form restricted to it. The same holds for all orbits in the component by continuity.

This action preserves \(\alpha\), a stronger property than isotropy. For fixed \(z\in T\), \(\Phi_z\) commutes with \(G^t\) and preserves \(H\), by orbit closure. For generic \(w\), a tangent vector \(b_0\) at \(w\) and \(z_t=e^{it\omega(w)}\), Cartan's formula gives
\[
 \begin{split}
       (G^t)^*\alpha &=\alpha+t\,dH,\\
 \alpha(d_w\Phi_{z_t}\,b_0)
   +t\,\alpha\big(d_z\Phi_{z_t}\,d\omega(w)b_0\big)
       &=\alpha(b_0)+t\,dH(b_0).
 \end{split}
\]
The first term on the left stays bounded. Take returns with \(t\to+\infty,\ z_t\to z\) and divide by \(t\). The coefficient of \(t\) equals \(dH(b_0)\) at **every** phase \(z\). Substitution into the identity and passage to the phase closure gives \(\Phi_z^*\alpha=\alpha\). Continuity removes the generic restriction.

For \(\eta\in\mathfrak t\), let \(X_\eta\) generate its action and define \(I\in\mathfrak t\) by \(\langle I,\eta\rangle=\alpha(X_\eta)\). Cartan's identity gives \(i_{X_\eta}\Omega=d\langle I,\eta\rangle\). Thus \(dI\) has rank \(s\) by freeness. Moreover
\[
        X_H=\sum_j\omega_j X_{\eta_j},\qquad
          dH=\sum_j\omega_j\,dI_j,\qquad
                 0=\sum_j d\omega_j\wedge dI_j,                  \tag{AC3}
\]
where \(\eta_j=Qe_j\) and \(I_j\) are the ambient coordinates. Evaluating the last identity with one argument in \(\ker dI\) and using surjectivity of \(dI\) onto \(\mathfrak t\) shows \(d\omega|_{\ker dI}=0\). Here \(d\omega\) itself has image in \(\mathfrak t\). Every smooth first integral is invariant under this torus action by orbit closure and density. Thus every smooth function of \(I\) and \(\omega\) on this component Poisson commutes with every first integral. All these conclusions hold locally on the lifted charts of a finite cover. For invariance of a first integral there, use the lifted torus map after multiplication by the fixed integer killing the monodromy, and the dense one-parameter subgroup with divided frequencies. Its infinitesimal orbit directions are still the same after projection.


## 5. Descending the integrals to global polynomials

There is a Nash family of linear maps \(C_x:T_xM_0\to\mathbb R^m\) with
\[
             \langle C_xv,dF_x w\rangle_{\mathbb R^m}=g_x(v,w),
                        \qquad C_xv\in\operatorname{im}dF_x .
\]
For instance use the inverse of the Euclidean Gram matrix of the coordinate derivatives of \(F\). The differential of (AC2) now gives
\[
         I_j=\sum_l Q_{lj}\,\langle C_xv,i A_l\rangle .          \tag{AC4}
\]
Use the complex bilinear extension of the real pairing. In these formulas \(A_l\) has velocity degree zero under positive scalings, \(C_xv\) and \(I_j\) have degree one, and the frequencies have degree one.

We spell out a descent observation. Any finite sum of products of frequencies, vector amplitudes and global analytic polynomial-in-velocity coefficients, with complex constants and fixed combinatorial index data, defines an element of the splitting field. Suppose it is invariant under every relabeling arising from \(K\)-automorphisms. It then belongs to \(K\). Multiplication by a sufficiently high power of \(\Delta\) makes this element analytic everywhere. Indeed each amplitude is expressed with a Vandermonde denominator, whose square is \(\Delta\), times a polynomial in the frequencies and initial jets. After clearing denominators, the resulting expression is integral over every local analytic ring since the roots of the monic \(p\) are integral over that ring. As a member of the local fraction field it lies in the ring by integral closedness. This reasoning is algebraic. At an exceptional point use an algebraic closure of the local fraction field to embed the splitting field, with no need to order numerical roots there. If the resulting expression is homogeneous of a nonnegative integer degree under velocity scaling, it is polynomial in velocities by the Taylor argument at the zero section. Its coefficients are Nash when the input coefficients are, by closure of graphs in charts. To compare different regular components the same construction is carried by any splitting-field isomorphism, with a corresponding permutation of the combinatorial index data.

For the center apply this observation to
\[
                  \Delta^N\sum_{j=1}^k \omega_j^l I_j,
                          \qquad 0\le l<k ,
                                                                   \tag{AC5}
\]
for a common sufficiently large \(N\). The permutation rule for \(Q\) in Section 4 and (AC4) establish precisely the required invariance. The result is real and belongs to the Poisson center by (AC3) and continuity of the vanishing brackets from \(O\). Include the coefficients \(c_j\), themselves central by the same argument. The frequencies are smoothly determined locally by \(c_j\) on the simple-root set. Vandermonde inversion then recovers all of \(I\) from the displayed list on \(O\). Its differential rank is \(s\) there by (AC3).

To separate the phase orbits, identify one scalar amplitude coordinate \(a_j^*\) using the fixed detecting combination of \(F\). This is nonzero at each \(j\) on \(O\). The frequency list is already known locally by its root order. Take the following finite family of phase-invariant data indexed by frequencies.
\[
 \overline{a_j^*}\,A_j,\qquad
       \prod_{j=1}^k(a_j^*)^{m_j^+}(\overline{a_j^*})^{m_j^-},
                  \quad m\in\mathcal E .                         \tag{AC6}
\]
Here \(\mathcal E\) consists of an integral basis of \(\mathcal L\) and its images under the finite permutation group preserving \(\mathcal L\), and \(m_j^\pm\) are the positive and negative parts. The overline denotes conjugation of the numerical values. For algebraic descent it means use the amplitude at the opposite root, which always exists since \(F\) is real. The operation sending a root to its negative is preserved by all root permutations induced by field isomorphisms. The first datum determines \(|a_j^*|\) and \(A_j/a_j^*\). The remaining data determine the phases up to a common action of \(T\), because these are precisely its defining integer equations. Thus (AC6) separates the orbits once the frequencies and their labeling are specified.

For completeness the data (AC6) can be descended without choosing a global ordering of the frequencies. For the first datum take its sums over \(j\), weighted by \(\omega_j^l\) for \(0\le l<k\). For each permutation orbit of patterns \(m\) in \(\mathcal E\), let \(r_1,\ldots,r_t\) be its distinct signed integer entries, including zero when present. For each pattern \(m'\) in that orbit form the vector
\[
       S(m')=\left(\sum_{j:m'_j=r_i}\omega_j^l
                         \right)_{1\le i\le t,\ 0\le l<k}.
\]
At a given simple frequency list the vectors \(S(m')\) are pairwise distinct by Vandermonde inversion. Sum the associated scalar datum in (AC6) over \(m'\) in this orbit, using as weights every monomial in \(S(m')\) of degree at most the orbit size minus one. These sums are invariant under the required permutations since they just permute the patterns and corresponding entries. They recover the individually labeled data at fixed frequencies by polynomial interpolation on distinct points. For an explicit interpolant separating one point, take a product over the other points of affine linear factors, each vanishing at the other point and equal to one at the chosen point. This recovers the entries smoothly on a neighborhood of the fixed frequency list. Each weight is homogeneous in the frequencies. Clear all Vandermonde denominators by powers of \(\Delta\) and use real and imaginary parts. The resulting family consists of homogeneous global polynomial first integrals.

On the generic set, the numerical frequencies determine the entire relation lattice, so these data separate generic orbit tori even on different regular components by labeling the common numerical roots the same way. Indeed on either component the transported pattern set is independent of the choice of identifying permutation, since all the permutations preserving the lattice were included. Within each component the recovery is smooth on \(O\) and the rank calculation is direct. A tangent vector annihilating all these integrals gives zero variation of every frequency. The first family in (AC6) then forces \(\delta A_j=i\eta_j' A_j\) for real numbers \(\eta_j'\), by the fixed detecting combination. The second forces \(\eta'\in\mathfrak t\). Thus the variation coincides with the infinitesimal phase motion, by evaluating the position and velocity expansions at zero and using that the velocity embedding is immersive. Conversely those \(s\) directions annihilate every integral. The resulting rank is exactly \(2d-s\).

The polynomial family and its central subfamily pull back to every connected finite Riemannian cover. The local phase invariance of all smooth first integrals upstairs ensures that (AC5) is central there as well. At a regular state let \(B\) denote the \(s\)-dimensional tangent space to the phase orbit. The span of differentials of the full displayed family is \(B^\circ\), its annihilator. Since \(B\) is isotropic, the kernel of the Poisson form on this annihilator has dimension \(s\), generated by the differentials of the central subfamily. This proves all asserted differential ranks.


## 6. Dimension growth and algebraic independence

There is an elementary jet bound for smooth polynomial first integrals. Let \(P\) have velocity degree at most \(L\). The homogeneous-degree components of \(P\) are individually first integrals, because the geodesic vector field raises each velocity degree by one. In a local chart that field is
\[
        v_i\partial_{x_i}-\Gamma^i_{jl}(x)v_jv_l\partial_{v_i}.
\]
For the terms of base order \(L+1\) in the differentiated first-integral equation, use the map \(\delta=\sum v_i\partial_{y_i}\) on polynomials of bidegree \((L+1,l)\) in base increments \(y\) and velocities \(v\), where \(l\le L\). This map has zero kernel. In the Fischer inner product with squared monomial norms the products of the multi-index factorials, its adjoint is \(\epsilon=\sum y_i\partial_{v_i}\), and
\[
       \|\delta p\|^2-\|\epsilon p\|^2
        =\langle p,(\epsilon\delta-\delta\epsilon)p\rangle
        =(L+1-l)\|p\|^2 .
\]
Taking the order \(L\) base Taylor coefficients of the geodesic equation thus expresses every base derivative of order \(L+1\) of the polynomial coefficients in terms of their base jets through order \(L\), with smooth coefficients. Indeed the displayed injective map has a fixed left inverse and all terms involving Christoffel symbols use base derivative order at most \(L\). These finite jets satisfy a linear first-order connection along paths. They determine \(P\) on the whole connected manifold. The coefficients are analytic in Nash coordinates, by analytic dependence in the linear system along local straight lines from one fixed point. Here the connection matrices are analytic since they use only finitely many derivatives of the metric. This argument also applies in finite covers.

The total jet through order \(2L\) at **one state** in the tangent bundle therefore determines the integral. It includes every derivative through order \(L\) in \(x\) followed by at most \(L\) velocity derivatives, and these determine the entire corresponding velocity polynomials.

Fix a regular state. Every smooth integral near it is constant on local plaques of the free \(s\)-torus action of Section 4. Choose a transverse submanifold of dimension \(2d-s\). A jet vanishing through order \(2L\) there vanishes also through order \(2L\) in the full tangent bundle, by smooth product coordinates with the orbit. For a central integral its differential lies everywhere on the regular set in the span of the \(s\) independent differentials \(dI\), by the last paragraph of Section 5. Hence it is locally a function of the \(s\) independent components of \(I\). A section transverse to those level sets has dimension \(s\) and the same jet argument applies. Thus
\[
          \dim\mathcal I_{\le L}\le {2L+2d-s\choose 2d-s},
          \qquad
          \dim\mathcal Z_{\le L}\le {2L+s\choose s}.
\]
The differential ranks give algebraic independence by open image. Taking monomials in the corresponding finite lists through degree proportional to \(L\) gives matching lower powers. Any larger algebraically independent family would give a strictly larger power, proving (AC1).

## 7. Every polynomial first integral is Nash

Here polynomiality of the input integral in the velocities is essential. Fix a base point \(x_0\) where \(O\) meets the tangent fiber. In a chart of a finite cover, work in the local lift of the regular component. For a small real parameter \(\tau\) construct a Nash phase change \(R_\tau\) preserving every smooth first integral, with
\[
            R_0=\operatorname{id},\qquad
                  \partial_\tau R_\tau|_{\tau=0}=X_H .
\]
Choose integral angular coordinates on the component's phase torus. In those coordinates \(\omega\) has a Nash coordinate vector \(\gamma(w)\). Use in the \(j\)-th circle the phase
\[
               \frac{1+i\tau\gamma_j(w)/2}
                    {1-i\tau\gamma_j(w)/2}
\]
in (AC2). At identity the derivative is the prescribed phase velocity. The real and imaginary parts are Nash, and the velocity embedding has a Nash local inverse. Lifting locally for small \(\tau\) preserves all integrals by the lifted phase invariance in Section 4.

Fix a velocity-degree bound \(L\). Choose as many regular velocities \(v_j\) above \(x_0\) as the dimension of polynomials of degree at most \(L\) in \(d\) variables, with invertible evaluation matrix for the monomial basis. This is possible in any open subset by independence of the restrictions of the monomials. For each chosen state use \(R_\tau\) as above. For one sufficiently small fixed \(\tau\ne0\), the base component of \(R_\tau(x,v)\) has vertical differential \(\tau I+O(\tau^2)\) at all these states. Set \(y_j=\pi R_\tau(x_0,v_j)\). The implicit equation
\[
                \pi R_\tau(x,v_j(x))=y_j,\qquad v_j(x_0)=v_j
\]
has a Nash solution near \(x_0\) by the inverse function theorem and semialgebraicity of the local graph. Both \(v_j(x)\) and the final velocity \(w_j(x)\) at \(y_j\) are Nash. For any polynomial first integral \(P\) of degree at most \(L\),
\[
                      P(x,v_j(x))=P(y_j,w_j(x)).
\]
Each right side is Nash since the base point is fixed. Inverting the evaluation matrix gives Nash coefficients on a neighborhood of \(x_0\).

The regular locus projects to a dense open subset in the base. On any connected coordinate ball the coefficients are analytic by Section 6. A nonzero polynomial relation holding on a nonempty open subball therefore persists on that ball. An analytic function satisfying a polynomial equation on a sufficiently small coordinate ball is Nash there, as recalled in [DG, Section 3](../dcet2/audit_geodesic.md). This proves the coefficient statement. Nothing in this argument requires the map at a fixed nonzero geodesic time itself to be semialgebraic.


## 8. Zero drift at phase rank one above the deck rank

Let \(M\) be the connected cover with \(\pi_1(M)=\mathbb Z^b\) used in RC. The unit bundle downstairs can be used to compute \(s\), since positive velocity scaling leaves integer relations unchanged. Write \(D_{\rm dr}\) for the drift of RC to distinguish it from the Hankel determinant \(D\).

**Theorem AC2.** If \(s=b+1\), every unit state with zero drift lies on a periodic geodesic. There is a **finite list** of positive periods covering all those states, with no assertion of a shared multiple across distinct connected pieces.

On each lifted regular component the displacement formula of RC reads
\[
                D_{\rm dr}(w)=B\,\omega(w)/(2\pi p)
\]
in compatible integral angular coordinates on the generic phase torus. Its matrix \(B\) has rank \(b\). Indeed one can choose a state with all and only the generic relations in that component. The scalar determinant there is nonzero, so its maximum term count is attained at that origin. A velocity generic in the component is generic at its own fixed origin as in RF, since no relation outside the component lattice holds even numerically at that state. The induced phase image has finite index in \(\pi_1(M_0)\) by RF §3. After multiplying the phase torus by \(p\), its image still has finite index in \(\pi_1(M_0)\) and lies in the given covering subgroup. This proves the rank assertion.

Approximate any zero-drift unit state by regular states in one chosen lifted component with that point in its closure. The ordered simple frequencies have a limit given by the real roots of \(p(X)\) counted with multiplicity. All limiting frequencies satisfy the same integral relations, and the corresponding vector of angular frequencies is in \(\ker B\). This is a one-dimensional rational subspace since \(s=b+1\). Thus the limiting frequencies in the original \(k\) coordinates are \(c m_j\) for a fixed nonzero integer vector \(m\) on this component and a real scalar \(c\). The actual frequencies belong to the list of limiting roots by the extended recurrence in Section 3. The scalar \(c\) cannot vanish, since the resulting observed velocity would be zero despite an immersion evaluated on a unit vector. A return time on the cover is therefore \(2\pi p/|c|\), where \(p\) kills the finite permutation monodromy. The return of the position and first derivative downstairs follows from the embedding. Lifting repeated returns gives a return of the whole state upstairs.

The compact zero-drift locus is semialgebraic in a finite family of lifted charts. Intersect with the closures of the finitely many regular components, and refine into connected smooth semialgebraic pieces on which the indicated scalar \(c\), obtained from an ordered root, is smooth. On each such piece the period \(\tau(w)=2\pi p/|c(w)|\) is smooth. A smooth curve \(w(u)\) of initial states gives a family of closed geodesics \(t\mapsto\gamma_{w(u)}(t\tau(w(u)))\) for \(0\le t\le1\). Their energies are \(\tau(w(u))^2/2\) and constant by first variation. The interior term vanishes by the geodesic equation and the two boundary terms agree by return of both position and velocity. Thus \(\tau\) is constant on each connected smooth piece. Finiteness proves the claim.

## 9. A criterion for a parallel factor in the original metric

The splitting of RC is smooth. Here is a separate algebraic test for when the lifted original metric already has all the corresponding parallel forms. At a point \(x\in M\) where the global maximum term count is attained and the detecting determinant is nonzero in some direction, use the frequency polynomial \(p_x\) over the rational field \(\mathbb C(v)\) in \(d\) linear velocity coordinates. The coefficients are polynomials by Section 3. Pick an open regular velocity piece meeting a generic relation set of the global regular locus, order the roots there, and form the drift linear combinations of these roots with the integral matrix \(B\) of RC. Take the splitting field realized by the analytic root germs on this piece.

**Proposition AC3.** The following are equivalent.

1. Every real degree-one cohomology class on \(M\) has a parallel representative in the original metric.
2. The drift is linear on every tangent fiber.
3. On a dense set of base points as above there is one regular open velocity piece at each point on which all \(b\) drift combinations are fixed by the Galois group of \(p_x\) over \(\mathbb C(v)\).

For a parallel representative its evaluation on the geodesic velocity is constant along the geodesic. The average displacement therefore gives its evaluation, since changing the representative adds a bounded difference of endpoint values. This proves \(1\Rightarrow2\). Linear drift at a base point gives drift functions in \(\mathbb C(v)\) there, proving \(2\Rightarrow3\). Suitable regular pieces exist on a dense set since the regular locus is dense open in the total space, and states with all and only the generic integer relations form a full-measure set there. In particular almost every base point has such a piece.

For \(3\Rightarrow2\) the fixed combinations belong to \(\mathbb C(v)\) by separability and the splitting-field fixed-field theorem. They are integral over \(\mathbb C[v]\), hence polynomial, and positive homogeneity on their open piece makes them real linear forms. To extend these forms to the other velocities at the same point, join a generic velocity of the piece to any fixed-origin generic velocity by a line. Use the labels continued analytically along the line by RF1. All relations holding on the first piece continue along that line, and no new relations hold identically by genericity of the endpoints. The based phase homotopy RF2 identifies the phase maps on the two sides up to this ordering of the roots. Its lift after the common \(p\)-fold multiplication is based at the chosen lift of \(x\). Thus the integral matrices on homology remain the **same in the continued labels**. The linear formula at the first endpoint holds on an initial subinterval and therefore all along the segment by analyticity. At the other generic endpoint this gives exactly the displacement formula for that state. Continuity extends linearity to the entire fiber and then to every fiber by density of the chosen base points.

Finally normalize a nonzero class \(h\) by \(m(h)=1\). By RC §3 the linear functional \(hD_{\rm dr}(x,\cdot)\) has unit dual norm and attains one on \(V_h(x)\). Thus it is \(V_h^\flat\), the smooth closed extremal form. Its evaluation is invariant along every geodesic, making the symmetric part of its covariant derivative zero. Closedness makes the alternating part zero too, so it is parallel. This proves \(2\Rightarrow1\).

The test does not require all frequencies to be rational functions. Only the indicated linear combinations have to be fixed. No general automatic invariance of those combinations under complex algebraic continuation is claimed. In particular continuation on real line segments alone would not establish that condition.
