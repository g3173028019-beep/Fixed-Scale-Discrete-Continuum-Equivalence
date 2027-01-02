# Polar and equatorial crossings in the reflected three-sphere

Use the notation of [the mirror descent and rigidity note](spheres.md), with the invariant moment conventions of [CV](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-vertex.md). This is a separate argument in the scalar-twist cases. Scale the moment coordinates so \(2H=|I|^2\) and use the finite ambiguity group \(G_0\) over mirror-invariant coefficients. Reversal fixes the orbit label when \(-1\in G_0\), as is the case for the full signed permutation group and for \(D_4,D_6\).

**Result.** No nonperiodic scalar-twist case in the residual list of the mirror note occurs. For full phase rank, §§1–5 reduce the problem to four frames and [NA–ND](signed-full.md) exclude them, with the checks in §6 below. For two-dimensional dihedral action, §§2–3 give the split by axial lengths. For a unique longest axis, §§3 and 7 give the periodic mirror metric and its complete normal label, and [NW–NE](signed-full.md) finish the exclusion. For two equal longer axes, §8 gives a Killing field nonzero at the vertices, which is impossible. The separate two-sign case uses [TA–TS](sphere-resolution.md). Combining these results with [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/higher-sphere.md) forces roundness up to scale and equivariant isometry of the original standard torus six-sphere under the stated full-rank complete-band hypotheses. No intrinsic finite Laplace support is assumed on a mirror.

## 1. A mixed conormal theorem

Let the \(i\)-axis be a meridian in each of its two incident coordinate sections, both of which are nonperiodic. For each other index \(j\), put \(j\in E\) if the \(j\)-axis is an equator on the \((i,j)\)-section. Otherwise both axes in that section are meridians. Let \(B_E\) be the coordinate sphere retaining coordinate zero and the axes in \(E\), with just the original vertex used if \(E\) is empty.

**Theorem XC.** Every unit conormal to \(B_E\) has the same moment orbit as the unit \(i\)-axis, and all these geodesics have a common period. In codimension one the assertion includes both normal signs. Thus the conclusion concerns all rays at a vertex, normal rays from an axis, or normal rays to an entire mirror, according to \(|E|=0,1,2\).

### 1.1. Normal form at an axial state

At the positive axial covector over the original vertex let \(b\) be a unit moment lift. On a small conic neighborhood of this orbit the squared distance of a lift from the line of \(b\),
\[
                  P=|I|^2-\langle b,I\rangle^2 ,
\]
is analytic by the local fixed-space formula of MO2. It is a nonnegative central first integral. The mirror restriction formula of SO makes \(P\) a positive constant times the rotation momentum squared in each incident section, near this meridian. Along the \(P\)-flow every fixed expression of the original invariant gradient algebra, also after composition with any fixed original geodesic time, has a recurrence with a bounded number of real frequencies of size at most \(C\sqrt P\). This is the same local angular argument as in [SW](spheres.md), using \(2P_{b^\perp}I\) as the velocity and all local ambiguity transforms.


Choose normal coordinates \(x,\xi\) at the vertex with the three independent signs. On the transversal \(x_i=0\), use canonical transverse pairs \(q_j=x_j,p_j=\xi_j\) if \(j\notin E\) and \(q_j=\xi_j,p_j=-x_j\) if \(j\in E\). The axial pair is \(x_i,\xi_i\). Simultaneous spatial inversion followed by momentum reversal and by the signs in \(E\) negates \(x_i,q\) while fixing \(\xi_i,p\). Thus \(P\) is even under that operation.

Its quadratic term in \(q\) at \(x_i=0,\xi_i=1,p=0\) is \(q^\mathsf T A q\) with \(A>0\) diagonal. For a polar vertex in the section the rotation momentum has nonzero linear position term transverse to the axial velocity. For an equatorial one it has nonzero linear momentum term along the equator. The parity and the individual signs remove all other quadratic normal terms. Indeed \(P(0,1,0,p)\) vanishes on each of the two transverse \(p\)-axes. In a polar section those covectors lie over the pole. In an equatorial section the basepoint lies on the equator and the covector annihilates its tangent. In both cases the corresponding rotation momentum is zero. These are statements on the actual sectional cotangent spaces, with the omitted coordinate and momentum zero by the reflection chart.

If \(P(0,1,0,p)\) does not vanish identically, let \(g(p)\) be its first nonzero homogeneous term, of even degree \(m\ge4\). It is nonnegative and vanishes on both coordinate axes. Homogeneity in the original momenta now needs care because some of the \(p_j\) are spatial variables. For fixed nonzero \(\xi_i=\rho\) homogeneity gives the restriction by replacing each unswapped momentum by its ratio to \(\rho\), retaining the swapped position variables, and multiplying by \(\rho^2\). Thus the same vanishing orders hold locally uniformly in \(\rho\).

Scale the \(P\)-motion by
\[
             q=\epsilon^{m/2}Q,\quad p=\epsilon V,\quad
             x_i=\epsilon^{m/2}u,\quad \xi_i=\rho,\quad
             t=\epsilon^{1-m/2}\tau .
\]
The Hamiltonian divided by \(\epsilon^m\) converges analytically on bounded local boxes at \(\rho=1\) to
\[
                            Q^\mathsf T A Q+g(V).
\]
Indeed the pure axial and axial-mixed quadratic terms in \(x_i,q\) vanish at \(p=0\) by vanishing on the axial geodesic and nonnegativity. Odd total orders in these variables vanish by parity. The initial axial parameters can be taken as \(u=0,\rho=1\). Their rescaled equations have an extra factor \(\epsilon\) from the symplectic scaling, so they freeze. The limiting transverse motion satisfies
\[
                       V'=-2 A Q,\qquad Q'=\nabla g(V).
                                                               \tag{XC1}
\]


### 1.2. A test that vanishes in every escape direction

Take the gradient Gram determinant of a generically independent position tuple. It vanishes on every mirror and is not identically zero. Let \(l>0\) be its first transverse order along a short open arc of the axial circle. Choose a small positive original geodesic time \(s\) from the vertex where this order is attained. At the endpoint its first transverse polynomial \(h\) has degree \(l\) and vanishes on both coordinate lines. The corresponding first polynomial of its gradient square is \(h_* = |\nabla h|^2\) in the transverse metric there, of degree \(2l-2\). Axial differentiation contributes only higher orders because the lower transverse coefficients vanish along the whole arc.

After this original geodesic translation the leading transverse position in the scaled variables is \(\epsilon BV\) for an invertible matrix \(B\). Indeed for unswapped indices the corresponding Jacobi coefficient is \(s+O(s^2)\), while for swapped ones it is \(-1+O(s)\). The transverse signs separate the two directions, and the variables of order \(\epsilon^{m/2}\) are negligible. Thus the limits of the two tests divided by their respective leading powers of \(\epsilon\) are \(h(BV)\) and \(h_*(BV)\). The convergence holds in all time jets on compact intervals of the scaled system. The recurrence in \(\tau\) has bounded order with all roots \(O(\epsilon)\). Hence the limiting signals are polynomials in \(\tau\), for every initial condition of (XC1). The same holds for homogeneous polynomial combinations.

The two homogeneous polynomials \(h_1(V)=h(BV)\) and \(h_2(V)=h_*(BV)\) have nonconstant degree-zero ratio \(h_2^l/h_1^{2l-2}\). Indeed along a real linear factor of \(h\) of multiplicity \(a\) one has \(0<a<l\) since there are two different such lines. Its multiplicity in \(h_*\) is exactly \(2a-2\) by positive definiteness, incompatible with a constant ratio. For every real null line of \(g\) choose a nonzero homogeneous polynomial in \(h_1,h_2\) vanishing on that line. Use \(h_1\) when it vanishes there, and otherwise subtract the appropriate constant multiple of \(h_1^{2l-2}\) from \(h_2^l\). The product over the finitely many null lines is a nonzero homogeneous polynomial \(F(V)\) of some degree \(L>0\).

Conservation of the limiting Hamiltonian bounds \(Q\) and hence \(V'\), so the limiting solution exists on the whole line. Every limit point of \(V(\tau)/\tau\) as \(\tau\to+\infty\) is a zero of \(g\) by homogeneity. Consequently the polynomial \(F(V(\tau))\) is \(o(\tau^L)\) and has degree less than \(L\). But take \(V(0)=0\) and choose \(Q(0)\) so \(F(-2A Q(0))\ne0\). The coefficient at order \(L\) at time zero is exactly this nonzero number. This contradiction proves \(P(0,1,0,p)\equiv0\).

By homogeneity this is an open set of conormal directions of \(B_E\). Indeed the zero conditions prescribe position only in the coordinates outside \(E\), and prescribe vanishing tangential momenta in \(E\). Analyticity of the invariant polynomials and connectedness continue equality of unit orbit labels to the whole conormal family. For a hypersurface use reversal for the opposite component. The axial direction is periodic and its orbital label has rational velocity in the common lattice convention by VL. The local torus formula MO2 gives the common conormal period. This proves XC.


## 2. At an original vertex a positive twisted section must be equatorial

There is a restriction from the **total** Laplace hypothesis that applies before making a periodicity assumption on the whole reflected flow.

**Theorem XI.** At any original vertex, a coordinate two-sphere with cometric \(d(r^2+\kappa L^2)\), \(d>0,\ \kappa>0\), cannot have that vertex as a rotation pole. Here \(r^2\) is the unit round squared speed and \(L\) the primitive axial momentum. Thus each positive twisted mirror has one meridian and one equatorial axis.

**Imaginary polar comparison.** We detail why [GI §§3–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_inertia.md) applies here, since that note primarily used an additional periodic model. At a total fixed point \(o\) the simultaneous half-turn of the original torus is the geodesic symmetry in normal coordinates. The metric continued in imaginary normal coordinates and negated after pullback is real positive definite near the origin. The original gradient-expression recurrences have coefficients analytic in the initial basepoint and polynomial in the momentum variables. The time signals and their initial derivatives continue to entire functions of complex time, jointly holomorphic locally in the initial variables by matrix exponentiation, as in GI §3. No commensurability of the original frequencies is involved. Use even and odd combinations under the simultaneous half-turn with a constant imaginary multiplier in the odd case to obtain real tests on this real slice.

The Jacobi-plane argument of GI §§4–5 in total dimension \(D=2m\) gives positive semidefiniteness of its continued derivative form at every regular chart value on a generic real-slice geodesic. The Jacobi data have dimension \(2(D-1)\), and \(D-1\) independent derivative rows replace the three rows there. The analytic minors of the differentiated signals specify the vanishing Jacobi plane on a short regular segment. Their exterior product continues it projectively. Cancelling common local factors leaves an indeterminacy set of complex codimension at least two, missed for a whole compact time interval by generic full initial data. The symplectic derivative form in a transverse graph chart equals the angular cometric of the corresponding normal congruence. At a first sign change, perturbing the geodesic inside such charts reduces to a generic real zero divisor transverse to time by the Weierstrass argument of GI §5. The conormal is nonisotropic because the time coefficient is one and the tangential cometric is then positive semidefinite. The original finite spectral identities give equal inertia on the two sides by [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md). This is the contradiction. These steps use only the original total metric, its simultaneous inversion and finite spectral gradient hypotheses.


For a generic real direction \(v\) at \(o\), the polar angular cometric \(G(s,v)\) of the original metric is meromorphic in complex meridian distance \(s\), locally jointly in directions. Indeed the angular derivative rows of the entire tests are generically independent along short real rays, and the Gram identity, including radial derivatives, gives the cometric by matrix inversion. These rays have full rank also on short imaginary segments at generic times by analytic continuation. The transversality argument of GI §6, approximating by full initial states in a fixed Jacobi graph chart at a regular time, gives
\[
                            -G(it,v)\ \succeq\ 0                  \tag{XI1}
\]
at generic real \(t\).

**Restriction without a choice of connection.** Write a generic total initial unit vector as \((v_j e^{i\theta_j})_{j=1}^m\) in the rotation planes at \(o\), with real signed moduli \(v_j\) on the direction sphere. The \(v_j\) refer to components in a local orthonormal frame, on a chosen sign chart. In a real polar collar where all moduli are positive, the projected geodesic is the signed-base geodesic with initial direction \(v\), since all angular momenta vanish at the fixed point. The map is torus-equivariant and the phases in the initial vector are orbit coordinates for the total polar chart. Consequently the cometric of the reflected polar directions is precisely the **contravariant submatrix** of \(G\) obtained on covectors in the moduli variables. This uses pullback of functions under the Riemannian quotient. There is no inversion of a possibly indefinite continued metric block. In particular the statement does not require flatness of the torus connection.

Choose a real analytic curve of directions \(v(\epsilon)\) tending to a given initial two-section direction with both retained components positive, and constant phases, generic for small positive \(\epsilon\). Such a choice is possible by moving toward an ordinary full-rank short-collar direction, choosing also the phases generically if needed. Coordinates on the signed direction sphere near this point can be chosen regular at \(\epsilon=0\), with one the relative angle of the two retained components. For the scalar diagonal entry of \(G\) evaluated on the differential of this angle, use the aforementioned Gram-inverse numerator and denominator. They are holomorphic in \(\epsilon\) and entire in \(s\), even at \(\epsilon=0\) before division. At generic small positive real \(s\) this quotient has a finite limit as \(\epsilon\to0\), by smoothness of the signed-base polar cometric. Its value there is the two-section polar cometric, because reflections in the omitted axes fix this section and kill the mixed normal terms. Thus in the two Taylor expansions in \(\epsilon\) the numerator order is at least the denominator order, using coefficients that are entire functions of \(s\). The first nonzero denominator coefficient determines the same limit at every generic complex \(s\). This specialization avoids any joint indeterminacy on the exact section. A sequence of generic positive \(\epsilon\)'s in (XI1) and continuity off the discrete exceptional times give the nonnegative sign after negation on the imaginary meridian of the section.

At a rotation pole the two-section polar angular cometric is \(d(\csc^2(\sqrt d\,s)+\kappa)\). Its negated value on \(s=it\) is \(d(\operatorname{csch}^2(\sqrt d\,t)-\kappa)\), strictly negative for all large real \(t\). This proves XI.


## 3. What is left by the axial lengths

In the scalar-twist cases a nonperiodic section has positive rotation correction by SO. The proof of SO uses only the fixed Euclidean angular form and the full nonperiodic torus *in the section* for this step, so it includes the two-dimensional dihedral action. Write \(T_i\) for the length of the \(i\)-axis as a simple closed geodesic. On a nonperiodic \((i,j)\)-section, XI shows the lengths are unequal. If \(T_i>T_j\) the \(i\)-axis is a meridian and the \(j\)-axis an equator, with
\[
               d_{ij}=(2\pi/T_i)^2,\qquad
                          \kappa_{ij}=T_i^2/T_j^2-1 .           \tag{XI2}
\]
Conversely a periodic section has equal lengths by the common prime geodesic period theorem on even-dimensional spheres used in [HR-A](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-higher.md). Its two embedded axes are prime geodesics. Thus the section type in the scalar case is **exactly** detected by equality of the two lengths.

At full phase rank the only representation still in question in [SE3](spheres.md) is the full signed permutation group, and every coordinate section is nonperiodic. Hence the three lengths must be pairwise distinct. After relabeling use \(T_1>T_2>T_3\). The double meridian 1 gives \(E=\{2,3\}\) in XC. Consequently all unit normals to the shortest-pair section have the common orbit label of the longest axis.

In phase dimension two with dihedral group there is at least one nonperiodic section by SC1. There cannot be just one since the other two equalities would give equality of all lengths. Suppose the longest axis is unique. Then the same common normal conclusion holds, with \(E=\{2,3\}\). We next show that the other two lengths must be equal in this case.


### 3.1. The metric of normal directions

Normalize \(T_1=2\pi\). Set \(N=B_{\{2,3\}}\) and let \(\nu\) be its positive unit normal. The previous \(P\) vanishes on its whole conormal bundle. Use signed normal distance \(r\) to \(N\) and tangential momenta \(\eta\). In a small collar at positive normal momentum \(p_r\) we have
\[
                 P=K(y,\eta)+O(|\eta|^3),\qquad y\in N .
\]
Indeed \(P\) vanishes along all normal trajectories, so the first possible order in \(\eta\) is two. Homogeneity makes the coefficient independent of \(p_r>0\), and commutation with \(H\) makes it independent of \(r\) by the order-two equation as in SW. The form \(K\) is nonnegative. Its restrictions to the two original axes in \(N\), in the primitive angular coordinates of their equators, are exactly \(\kappa_{12}\eta_2^2\) and \(\kappa_{13}\eta_3^2\), by the two nonperiodic meridian sections. In particular \(K\) is positive definite at the original vertex by signs.

In phase dimension two \(b\) is a dihedral reflection wall. This follows by changing the sign of the equatorial angular momentum in either incident section. Its linear orbit formula on an open arc supplies one group element fixing \(b\) and reversing the perpendicular line. Hence \(\sqrt P\) has a common period on its positive locus in the local conic neighborhood, since the line is rational. The completeness and no-rank-drop argument of SW for the direction sphere applies to \(K\) here. In detail, scale \(\eta=\epsilon\zeta\), and the \(\sqrt P\) equations converge to the \(\sqrt K\) equations on \(K>0\) with frozen \(r,p_r\). Completeness in the limit follows from the two semidefinite derivative bounds of SW. The common period and finite frequency equations pass to the limit on compact time intervals. The position functions \(y\mapsto f(\exp_y(r\nu))\) at small fixed \(r\) have rank two somewhere, since a full-rank position patch meets the small open collar. Thus the conormal transport argument of [SC1 in signs §2](signs.md) applies to this full-rank component. It is complete, has bounded diameter by periodicity and is open, hence is the whole two-sphere. The resulting metric has cometric \(K\).

There is a free isometric involution on this sphere. Let \(\alpha=\langle b,I\rangle\) on the chosen neighborhood. This is well defined under the local ambiguity, and generates a compact circle since the axial label is rational. Its flow at \(2\pi\) is identity. At the axial state it restricts on both incident mirrors to the unit round meridian motion through a whole open meridian family, since \(\alpha\) is the round norm there. Therefore its derivative fixes the tangent spaces of the two phase mirrors, which span the ambient tangent space. An invariant auxiliary metric gives identity throughout the component as in SP2. On \(P=0\) the flow is the unit geodesic translation. Now \(R_1\iota\) for momentum reversal \(\iota\) fixes exactly the conormal states to \(N\) on the slit bundle. It reverses the \(\alpha\)-motion. Thus the half-period preserves this fixed locus, switches the two unit normal components as checked on the first axis, and
\[
                           S=R_1\Phi_\alpha^\pi
\]
induces an involution \(\sigma\) on \(N\). It has no fixed point, since a fixed point would give a geodesic returning to the same position with reversed velocity.

To verify the isometry assertion, the full positive conormal is Lagrangian. The Hessian of \(P\) there defines a form on the normal quotient, canonically its cotangent bundle by symplectic pairing. In the coordinates above this form is \(2K\) on the covectors in \(y\), ignoring the radial covector. The symplectic map \(S\) preserves this Hessian and acts on the conormal as \((y,p_r)\mapsto(\sigma y,p_r)\). Thus \(\sigma\) preserves \(K\).

Every geodesic in the projective-plane quotient closes. The projective-plane theorem used in [R+ §10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-nonperiodic.md) makes the metric round. The two original sign circles are fixed by reflections, hence are great circles. Their lengths for this metric must be equal, giving \(\kappa_{12}=\kappa_{13}\) and hence \(T_2=T_3\). Thus for two-dimensional dihedral action there are precisely two distinct lengths, one repeated. The only periodic mirror is the one on that repeated pair.


### 3.2. A checkerboard period restriction in the unique-longest case

Continue in the two-dimensional dihedral case, normalizing \(T_1=2\pi\), and put \(\kappa=\kappa_{12}=\kappa_{13}>0\). On the angular chart meeting the positive conormals define \(\beta=\sqrt{P/\kappa}\), positive where defined. The limiting \(\beta\)-flow at small tangential momentum is the unit geodesic motion of the round metric with cometric \(K/\kappa\) on \(N\). Its great circles have length \(2\pi\) by §3.1. The involution \(\sigma\) there is precisely its antipodal map, since the only free isometric involution of a round two-sphere is the antipodal map.

The scaled period argument of SP2 proves
\[
              \Phi_\alpha^{2\pi}=\Phi_\beta^{2\pi}=1,\qquad
                    \Phi_\alpha^\pi\Phi_\beta^\pi=R_1             \tag{XI3}
\]
on the connected positive component meeting this small-momentum family. For the second identity, \(S=R_1\Phi_\alpha^\pi\) preserves the positive conormal, and its action on the scaled normal variables converges to the cotangent lift of \(\sigma\). More explicitly with \(r\) fixed near zero, the family \(p_r>0,\eta=0\) is also preserved, with \(r,p_r\) unchanged. This follows by commuting with the ordinary geodesic flow along that family. Its derivative on the \(\eta\)-quotient is the dual inverse by symplectic pairing, so the scaled limit is valid in \(C^1\). The limiting \(\beta\)-flow at half-period is the same cotangent map. The product gives a finite-order transformation tending to the identity in \(C^1\). Averaging the iterates and then using analyticity yields (XI3).

The joint time shifts fixing all invariant tests are contained in \(\pi\mathbb Z^2\). As in SP2 let \((a,b')\) be such a shift. Take the small-momentum limit in the collar, initially moving by \(\beta\), then by \(\alpha\). The two positions
\[
                    \exp_y(r\nu_y),\qquad
                         \exp_{y'}((r+a)\nu_{y'})
\]
must agree up to the finite chamber group and signs, with \(y'\) any point at round time \(b'\) from \(y\) in the angular metric. Indeed generic small \(r,y\) give regular evaluations and the same finite orbit argument as in SP2 applies. In the limit \(r\to0\), the first point is on the labeled mirror \(N\), so the second must also be on that mirror. Every \(y'\) occurs. In particular take an original axial starting point, for which return to \(N\) requires \(a\in\pi\mathbb Z\). The half-period description in §3.1 now gives a diffeomorphism of \(N\) followed by a short regular normal exponential. For \(b'\notin\pi\mathbb Z\), varying the angular initial direction at fixed \(y\) produces a whole circle and contradicts finite ambiguity. This proves the claimed inclusion.


Together with (XI3), this leaves exactly \(\pi\mathbb Z^2\) or its index-two sublattice of pairs with equal parity in units of \(\pi\). In Euclidean action units the corresponding periods are \((a,b'/\sqrt\kappa)\). The active-root argument of SP2 makes this lattice invariant under \(D_h\). In the rectangular case \(h=4\) and \(\kappa=1\). For the equal-parity lattice, a quarter-turn likewise forces equality of the primitive axial lengths, giving \(\kappa=1\). A sixth-turn takes the primitive first axis to \((1,\sqrt{3\kappa})\) and the primitive second axis to \((-\sqrt{3/\kappa},1)\) in units of the original time coordinates divided by \(\pi\). The second and first entries in question must be odd integers with product three in absolute value. Thus
\[
         (h,\kappa)\ \in\ \{(4,1),(6,3),(6,1/3)\}.               \tag{XI4}
\]

### 3.3. A pointwise extremal polynomial determines the periodic mirror

Consider the cases \((h,\kappa)=(4,1)\) and \((6,3)\). The periodic mirror \(N\) is necessarily round, with its actual cometric determined by \(K\). In fact
\[
                  2H_N=\frac{1+\kappa}{\kappa}\, K .
                                                               \tag{XI5}
\]

To prove this use the normalized dihedral invariant \(C=\cos(h\theta)\), choosing a reflection axis at the unit conormal label \(b\) and measuring \(\theta\) from it. Its product with \((2H)^{h/2}\) is a global polynomial integral in momenta by VI. At fixed \(y\in N\), fix a tangential covector \(\eta\ne0\) and vary the normal momentum \(p_r\). Put \(\ell=2H_N(y,\eta)\) and \(x=\ell/(p_r^2+\ell)\). Reflection invariance makes \(C\) an ordinary polynomial \(f(x)\) of degree at most \(h/2\) with \(|f|\le1\) on \([0,1]\). Its initial value and slope are
\[
                f(0)=1,\qquad -f'(0)=\frac{h^2 K(y,\eta)}{2\ell}.
\]
This follows from the small-momentum expansion of \(P\) in §3.1. At \(x=1\) the value is constant on the unit cotangent of the periodic section by VL, and evaluation along a shorter equator gives \(f(1)=\cos(h\arctan\sqrt\kappa)\).


For \(h=4,\kappa=1\), the endpoint is \(-1\). Write \(f=1-cx+(c-2)x^2\). Then \(f'(1)\le0\) gives \(c\le4\). For \(h=6,\kappa=3\), the endpoint is \(+1\). Write \(f=1-x(1-x)(c+d x)\). Since \(c+d\ge0\), evaluation at \(1/3\) gives \(4c/27\le2\), or \(c\le27/2\). In both cases
\[
                  K\ \le\ \frac{\kappa}{1+\kappa}\,2H_N.
\]
The metric with the candidate cometric on the right of (XI5) is round with the same prime geodesic length as \(N\), since the lengths along the two axes agree by §3.1.

For clarity the area equality for these two metrics follows from the free unit geodesic circle actions. For a metric on \(S^2\) of common prime geodesic length \(L\), the total space of the circle bundle is the unit cotangent bundle, with fundamental group of order two. The orbit surface is oriented and simply connected by the homotopy sequence and finiteness of its fundamental group. Its Euler number therefore has absolute value two. The contact volume \(\int\alpha\wedge d\alpha\) has absolute value \(2L^2\), by using \((2\pi/L)\alpha\) as the normalized connection form. It is also \(2\pi\) times the metric area by fiber integration. Thus the pointwise metric inequality is equality by total area, proving (XI5).

We obtain more than a tangential identity. The extremal polynomial is unique in both cases. In the cubic case equality also forces \(d=-c\) by the middle evaluation. Hence on **all** covectors over the periodic mirror the dihedral label is the orbit of
\[
               \left(\sqrt{p_r^2+\ell/(1+\kappa)},
                      \ \sqrt{\kappa\ell/(1+\kappa)}\right).
\]
Indeed this pair has squared norm \(p_r^2+\ell\) and gives the extremal polynomial, and the angular invariant on the unit circle separates dihedral orbits. This conclusion does not assume that a branch of either coordinate extends globally.


## 4. The direction sphere at full phase rank

Return to \(s=3\), full signed permutations, and \(T_1=2\pi>T_2>T_3\). The formal construction of \(K\) in §3.1 still works. In particular it is positive at the vertex in \(N\). The perpendicular space has dimension two. We justify completeness, compactness and angular rank without a preassigned period for \(\sqrt P\).

**The angular label.** Project the lift near \(b\) onto \(b^\perp\), writing \(w\) for this projection and \(W_b\) for the stabilizer of \(b\). The axial periodicity gives rationality of the line of \(b\) by VL. Every homogeneous \(W_b\)-invariant polynomial \(F(w)\) of degree \(m\) is analytic downstairs by the local contour argument of MO2. At the conormal it is \(O(|\eta|^m)\) by \(P=O(|\eta|^2)\). Its term of degree \(m\) in \(\eta\) is independent of \(p_r>0\) and \(r\) by homogeneity and the first-integral equation. These leading terms give a continuous orbit label
\[
                   \nu:T^*N\longrightarrow b^\perp/W_b,
                               \qquad |\nu|^2=K.
\]
Indeed \(w/\epsilon\) at \(\epsilon\eta\) is bounded, and all its invariant polynomials have the indicated limits. Any two subsequential limits are therefore in the same orbit. The resulting homogeneous polynomial representatives commute on \(T^*N\), by taking the leading degree of the original Poisson identity.

This label has rank two somewhere. Otherwise on a compact small angular box near the vertex in \(N\), with \(K>0\), its lifted image has area zero. This follows by Sard on the free part and the finite list of fixed lines on the rest. Take a short interval of \(r\), a compact positive interval of \(p_r\), and scale angular momenta by \(\epsilon\) on this box. The phase volume is comparable to \(\epsilon^2\), but the ambient action image has volume \(o(\epsilon^2)\). Indeed the rescaled perpendicular components uniformly approach that compact null image, and the remaining axial coordinate is bounded. This contradicts the bounded density at full phase rank in SV.


**Completeness and the test algebra.** Use the angular position functions
\[
                        f_r(y)=f(\exp_y(r\nu_y))
\]
for the original invariant gradient expressions \(f\) and all sufficiently small positive \(r\), writing \(\nu_y\) here for the unit normal vector. They have full rank somewhere. They have finite trigonometric signals along \(K\), with bounded term count and frequencies \(O(\sqrt K)\). Indeed run \(P\) at time \(t/\epsilon\) from angular momentum \(\epsilon\eta\). The equations converge to those of \(K\) with \(r,p_r\) frozen. Completeness of the limiting motion follows from the two semidefinite bounds of SW. Frequencies remain bounded in the scaled variable, and each grouped coefficient is bounded by time averaging on the original compact level. Subselection gives pure trigonometric limits.

The angular cometric is elliptic everywhere. By [the conormal transport calculation](signs.md) a regular component from a full-rank starting point is complete. If noncompact it would have a minimizing ray from that point. Choose the point so that the angular tests at a fixed small \(r>0\) include a rank-two tuple obtained by restricting a regular original tuple. Returns of this finite tuple can be imposed simultaneously with returns of any countable collection of other angular tests, by diagonal selection of arbitrarily late times for finite trigonometric lists. In particular for the real identification below use all invariant polynomials of finite torus-stable expression lists from the countably generated differential algebra, taking bases in each finite polynomial degree. Include also the nonnegative invariant full total Gram test from SD. A subsequential limit of the returning positions on the compact sphere has identical evaluations and is regular in the original tests by the Gram condition. By the AQ identification of [SD](spheres.md), its position at distance \(r\) is a labeled chamber transform of the first one, allowing the sign reflections. In a small tubular neighborhood the basepoints on \(N\) are therefore related by the same reflected isometry. Here one may compose with the reflection of \(N\) to preserve the chosen normal side.

Such a transform preserves \(K\). Indeed the original isometry preserves all invariant expression values, so also their trajectory frequencies and the invariant orbit label by the generic splitting formulas and continuation. It preserves the selected conormal label and the local squared distance \(P\), and therefore its leading angular cometric. Equivalently the test algebra of all normal translates with the selected signs is invariant under this finite group. Thus the returning limit is a regular point of \(K\). A complete minimizing ray in a regular component cannot accumulate at any regular point, since in a small chart about that point it would have a converging subsequence in the intrinsic metric. This proves compactness and hence ellipticity on the entire connected sphere.

The same argument about tubular coordinates gives the required generic real identification for the angular tests. The induced finite group preserves the two labeled mirrors individually and acts by isometries of \(K\). The angular algebra can be closed under products and \(K\)-gradient pairings with finite trigonometric signals by the intrinsic bracket proof of SD.


**Individual angular orbits.** At any nonzero angular label \(z\), local projections of \(\nu\) onto the stabilizer-fixed directions are analytic by the MO2 contour formula applied to the leading invariant functions. Their Hamiltonian fields generate compact tori with the inherited periods. To see this directly, use the ambient local angular functions of \(w\) on the region approaching the ray \(z\) in \(b^\perp\). Set \(\eta=\epsilon\zeta\) and divide their values by \(\epsilon\). The invariant coefficients of \(w/\epsilon\) extend analytically to \(\epsilon=0\) by the leading-term argument above. The same contour projection then gives analytic convergence to the corresponding local linear moments of \(\nu\), uniformly near the entire angular fiber. For a lattice generator the ambient time equations in the scaled variables have frozen radial limit and converge to these angular equations. The limiting flow is complete on the local fiber since \(K\) is elliptic and conserved. The ambient period identity passes to the limit over a whole period, by ordinary dependence on each fixed trajectory segment. The required ambient generators exist by MO2 because the stabilizer near the fixed ray of \(b\) acts through \(W_b\) and the directions used are rational. At the central label itself \(dK\) equals the differential of the corresponding linear moment with coefficient \(2z\), by the nonnegative quadratic remainder in MO2. Consequently every angular geodesic closure is a compact torus orbit of dimension at most two, with minimal translation. This also covers all singular angular labels.

The same argument as in §3.1 gives a free isometric involution on \(N\) for \(K\). Indeed \(\alpha\) is a periodic linear action along the rational common axial ray, and its period \(2\pi\) follows from the two incident sections as there. The two great-circle lengths in the periodic alternative would agree by the projective-plane theorem. Since \(\kappa_{12}\ne\kappa_{13}\), the angular metric is nonperiodic.


**Applying the intrinsic two-sphere argument.** We have the precise inputs used in ST after descent. Namely the analytic metric, two commuting signs of a bigon, the full-rank invariant gradient algebra with finite geodesic signals, the generic evaluation ambiguity by a finite group of isometries preserving the labeled sides, and the preceding individual torus closures. The last property replaces the total geodesic lift used only for the first step of [NSF §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/geo_singular.md). For the coarea estimate of NSF one can use the actual angular action at regular labels, or its original proof with the finite test tuple and its gradient determinant. Thus [FL §§4–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/rf_final.md) gives the pole or exceptional-mirror alternative. The two reductions in ST after that alternative use precisely these intrinsic tests and their generic real identifications. In particular the replacement for the odd-order coalescence test in ST applies to this algebra. It follows that \(K\) is a rotation correction of a round norm.

The correction is positive by the linear label argument of SO now applied to \(\nu\). Indeed on the dense irrational ordinary rotation tori every invariant is constant. On a generic open set the lifted labels are thus functions of the round norm and signed axial momentum, and the flows of the two independent linear label generators have fixed periods there. Their angular gradients belong to fixed discrete lattices and are constant. Homogeneity gives the linear formula. Comparing squared norms forces positive coefficients and orthogonal columns. Hence the two unequal mirror lengths distinguish the meridian and the equator in the angular model. Use dimensionless round norm \(r'\), primitive angular momentum \(L'\), and put
\[
        \rho^2=\kappa_{12},\qquad \sigma_0^2=\kappa_{13}-\kappa_{12}>0 .
\]
Then for a suitable orthonormal pair \(w_2,w_3\) in \(b^\perp\),
\[
                    K=\rho^2 (r')^2+\sigma_0^2(L')^2,\qquad
                    \nu=\rho r'w_2+\sigma_0 L'w_3
                         \pmod{W_b}.                            \tag{XK}
\]
The invariant identities extend globally by analyticity. The axis 2 is a meridian and 3 the equator. The axial isometry \(\sigma\) of §3.1 is the ordinary antipodal map in this model. Indeed the nonround rotation correction has a unique axial Killing line, since two independent fields would give constant curvature. Its isometries preserve that line, acting in the usual polar chart by a fixed azimuthal isometry and possibly reversal of latitude. The only free involution is the ordinary antipode.


## 5. Only four Euclidean frames remain at full rank

Use (XK) and retain the orthonormal coordinates \((b,w_2,w_3)\). On a connected angular chamber approaching generic labels of the normal family put
\[
       \alpha=\langle b,I\rangle,\qquad
       \beta=\langle w_2,I\rangle/\rho,\qquad
       \gamma=\langle w_3,I\rangle/\sigma_0 .
\]
Choose an open interval of ratios \(L'/r'\) avoiding the finitely many stabilizer lines, with a continuous choice of branch in (XK). These actions have common periods individually. Indeed \(\alpha\) does by §3.1. The other two vectors in action-generator coordinates are rational in period units since (XK) takes a full-rank angular lattice of periodic generators to periodic generators on the ordinary round tori. The matrix in lattice coordinates has rational inverse, so the corresponding generators have periods on the ambient chamber after finite multiplication.

The scaling in §4 gives the limiting \(\beta,\gamma\) motions of the ordinary round and axial angles. A branch at a fixed free angular label stays on the corresponding free orbit under the flows. The limiting coordinates on an entire regular round torus are the ones in (XK), since the label is constant and one chooses its lift near that fixed value. The finite-iterate argument of (XI3) proves
\[
 \Phi_\alpha^{2\pi}=\Phi_\beta^{2\pi}=\Phi_\gamma^{2\pi}=1,\qquad
 \Phi_\alpha^\pi\Phi_\beta^\pi=R_1,\qquad
 \Phi_\beta^\pi\Phi_\gamma^\pi=R_2 .                            \tag{XL1}
\]
For the last equality the limiting angular motion is the antipode followed by an axial half-turn, precisely the reflection in the equator, the restriction of \(R_2\). This reflection preserves the normal side. For the preceding equality use \(S\) from §3.1. The limiting identifications hold on both positions and momenta since the lifts are cotangent maps. For each identity the composition with its purported inverse is of bounded finite order and tends to identity in \(C^1\) on an open scaled box. Averaging iterates proves the identity on a smaller open box, then use analytic continuation. Reflections preserve the local label since it uses the mirror-invariant group.

The shifts fixing every original invariant test in these angles lie in \(\pi\mathbb Z^3\). The limiting comparison of §3.2 for a shift \((a,b',c')\) gives finite labeled equivalence of the positions \(\exp_y(r\nu_y),\ \exp_{y'}((r+a)\nu_{y'})\), where \(y'\) is obtained by a round displacement of time \(b'\) in an open interval of initial directions and a fixed rotation by \(c'\). If \(\sin b'\ne0\), varying direction varies \(y'\) nontrivially. Choose \(r\) with injective tangential differential of the final normal map at a point of this arc. Its Jacobian is nonzero at \(r=-a\) and analytic, so only discrete radii are excluded. This contradicts finite ambiguity. Taking \(r\to0\) on an open patch and continuing analytically shows the normal map at time \(a\) takes all of \(N\) into \(N\). On an axial normal this gives \(a\in\pi\mathbb Z\). The half-period formula now makes the rotation by \(c'\), up to antipode, a fixed labeled chamber transform on an open set. It preserves the meridian mirror, so \(c'\in\pi\mathbb Z\).


As in SP2 the dual period lattice in Euclidean units is invariant by the full signed permutation group. By (XL1) it is
\[
      \pi\operatorname{diag}(1,1/\rho,1/\sigma_0)\,\Lambda,
\]
in the indicated orthonormal frame, with \(\Lambda\) either \(\mathbb Z^3\) or its even-sum sublattice. The shortest nonzero shell has scalar second moment matrix by signed permutations. The rectangular case therefore has equal edge lengths. For the even-sum case order the three lengths \(a\le b'\le c'\). The shortest squared length is \(\min(4a^2,a^2+(b')^2)\). Spanning requires \(b'=c'\). If \(a<b'\) and \((b')^2=3a^2\), the shell of ten vectors has diagonal second moments \(16a^2,12a^2,12a^2\), impossible. If \((b')^2>3a^2\) the shell does not span. Otherwise the eight shortest vectors have moments \(8a^2,4(b')^2,4(b')^2\), so \(b'=\sqrt2a\). For equal lengths the shell consists of the six axial points or the twelve face diagonals. Their orthogonal groups are precisely the signed permutations, since the latter shell has six square faces whose normals are the coordinate directions. For the unequal lengths it consists of the eight cube vertices after a \(45\)-degree rotation in the plane of the two longer axes. The symmetry group again has order \(48\), so its three cube axes are the original coordinate axes up to signs and order.

Consequently the list, with \(e_\pm=(e_1\pm e_2)/\sqrt2\) and up to signed permutations, is
\[
 \begin{array}{c|ccc|cc}
       &b&w_2&w_3&\rho^2&\sigma_0^2\\\hline
  1&e_1&e_2&e_3&1&1\\
  2&e_3&e_+&e_-&1/2&1/2\\
  3&e_+&e_3&e_-&2&1\\
  4&e_+&e_-&e_3&1&2
 \end{array} .
\]
The second through fourth rows require the even-sum sublattice. The line labels of the two shorter axes at the original vertex are represented in unnormalized angular units by \(b+\rho w_2\) and \(b+\rho w_2+\sigma_0 w_3\). Indeed the two incident sections determine the perpendicular vectors by their restrictions along the equators at the normal family, exactly the leading angular labels from (XK). Independent choices of a representative in \(W_b\) leave the orbit identities unchanged.


## 6. Checks of the mirror and profile reductions

The local arguments of [the mirror note §§3–11](spheres.md) use different ranks in distinct ways. Here are the points checked in using them.

* In SC the squared bilinear form at a crossing uses both single-pair Hessian rank bounds. Its Hamiltonian generator squares to \(-\det B\) times the identity, so both zero and negative determinant contradict the period. The exact half-turn follows on a box whose entire finite limiting orbit stays in the nonzero part. No estimate uniform as the bilinear factor tends to zero is needed. The later approach to the mirror uses the separate \(O(a^2\epsilon^6)\) estimate. The mirror with one axis removed is connected, and the closure argument uses the rank-one splitting only away from that axis.
* In SL the regular rank test reaches a compact leaf by completeness of its exponential from one point. The case of a curve uses compactness of the universal cover in rank two, excluding a torus leaf. In §6.4 of SR3 the frozen linear action fixes the state and has nilpotent linearization as the difference of **commuting** nilpotents. The compact torus then forces triviality by the isometry one-jet argument. The last two-minima alternative uses recurrence of the central \(B\)-flow on the full phase space. Its lack of recurrence already follows from the projected monotone \(s\)-coordinate approaching but never revisiting an interior starting value.
* The volume tests SV and SO need the degree-zero density at \(s=d\). SV gives a transverse lower mass of order \(\epsilon^{3/2}\), while SO uses a two-dimensional flow transversal in the base variables and loss of a further power in angular image width. Neither estimate was used at \(s=2\) here. The fractional-angle step in SE3 uses a simple nonreal linear pair only over basepoints where the other kernel line differs. At fixed \(s,l\) the first bracket is indeed the plaque bracket of the leading quadratic and cubic. The other derivatives cost one more order. The time-scaled coordinate translations therefore give ordinary plane waves, incompatible with the fractional angular rates. The cube extension uses interpolation after transport across exceptional basepoints, including when all transported values at the point vanish.
* The monodromy formulas for nonperiodic mirrors follow from fixed periodic angular generators on a generic arc, then analytic continuation of the invariant polynomial identities. Their restriction controls angular **vectors**, not merely the orbit of the axial endpoint. At the original vertex and at the equators, measuring the leading transverse component on a normal-plus-tangential covector fixes the \(W_b\)-orbit of the entire second vector. That is why \(b+\rho w_2\) and \(b+\rho w_2+\sigma_0 w_3\) in §5 have the specified coefficients. The period-lattice proof uses the symmetry of the **active character list**, not invariance of a chosen actual angle lift under an arbitrary field conjugation.


**Check of [NA–ND](signed-full.md).** In NA the nonnegativity at a splitting double root gives the sign of \((a-A)(a-C)\). Root counting across either fixed value \(A,C\) is valid because the pencil evaluated there is independent of \(s\). In NB, the vanishing normal Hessian follows from invariance under the entire nontrivial normal circle, not just a reflection. The angular coefficient identification then uses the reflection reversing the sign of \(L'\), and the fixed-energy Poisson restriction is valid on the ordinary transversal \(p>0\). With \(k=p_\theta\) the sign in \(a=-f_\theta/f_\phi\) gives \((b_0)_\theta=b_0a_\phi-a(b_0)_\phi\). The coefficient at order \(L^2\) of the reduced commutator is proportional to \(A_\theta+t a A_\phi-2t a_\phi A\), giving the asserted Taylor contradiction.

In NC the trial roots have \(e_2=S^2/4+s(r^2-L^2)\). The two positive discriminant parameters give opposite allowed signs for the residual constant perturbation. In ND, once \(L=0\), the sum-product inequality yields \(r'^2\le(r-|L'|)^2\). Since \(r'\ge |L'|\) and \(r>0\), the alternative \(|L'|>r\) cannot occur. The next test at \(s=4|L|\) is two-sided. Its sum coefficient is \(4-4a\operatorname{sgn}L\) and twice the square-root product coefficient is \(4b_0\), so the required bound is \(b_0+|a|\le1\). The longitude map has degree one after fixing orientation, forcing equality. In each row NF is applied at ordinary tangent momenta giving the relevant separated roots. The first integral there is analytic in the full normal momentum variable, essential for comparing the coefficients at \(p=0\). Thus the four rows of §5 are excluded by those profile computations.


## 7. The sixth-order endpoint with \(\kappa=1/3\)

This section proves (XI5) also in the third case of (XI4). Assume \(h=6,\ \kappa=1/3\). At \(T^*N\) the unit label is the wall at angle \(\pi/6\) from the positive conormal label. Let \(P_*\) denote the squared component perpendicular to this wall in a small conic neighborhood. Put \(E=2H\), \(\ell=2H_N\). Then
\[
                    (1+C)E^3=2P_*(3E-4P_*)^2                   \tag{XD1}
\]
by the triple-angle formula. The function \(P_*\) is nonnegative analytic, vanishes on \(T^*N\), and its square root has a fixed period on the positive part there. Its Hessian on the two-dimensional normal symplectic plane of \(T^*N\) has rank at most one by the square-zero linearization argument of SV. At a state on either equator of the two nonperiodic sections, the normal quadratic term is zero and the normal quartic is the square of a positive definite quadratic. Indeed the normal plane to \(T^*N\) there lies in that section's cotangent space. In the unit round frame \(P_*\) there is a positive constant times \((r-|L|)^2\) near the equator, and \(r-|L|\) has a positive definite transverse quadratic term at nonzero equatorial momentum.

### 7.1. The missing quadratic term propagates

Use canonical pairs near a positive equatorial state on the second axis, centered in the two transverse pairs. Denote the longitudinal pair by \(A\), the transverse pair inside \(T^*N\) by \(U\), and the symplectic normal pair by \(V\). Each transverse pair has its independent sign. The normal quadratic term of \(P_*\) vanishes identically along \(U=0\), for an open longitudinal interval. If it does not vanish identically near these states, choose generic \(A\) where its first nonzero order in \(U\) is \(2m\ge2\), uniformly on a small interval in the longitudinal variables. Scale \(U=\epsilon u,\ V=\epsilon^m v\). Then \(\epsilon^{-4m}P_*\) converges on bounded boxes to
\[
                     k(v)^2+Q(u,v),
\]
where \(k\) is a positive definite quadratic and \(Q\) is nonzero, homogeneous of degrees \((2m,2)\), and has nonnegative rank at most one as a quadratic in \(v\) at each \(u\). On \(v\ne0\) the unrescaled time equations of the root converge to those of
\[
                         F=\sqrt{k(v)^2+Q(u,v)}
\]
with \(A\) frozen. The \(u\)-equation is frozen when \(m>1\) and canonical when \(m=1\). These follow from the transverse symplectic factors \(\epsilon^2,\epsilon^{2m}\). The common period passes to every limiting trajectory staying in a compact subset of \(v\ne0\) over that interval.


For \(m>1\) fix \(u\) with \(Q(u,v)=\lambda(v)^2\) for a nonzero linear form. The planar Hamiltonian \(F(v)\) has smooth positive ovals on small positive levels with sublevel area \(O(t^{3/2})\) at level \(t\), since \(|v|\le C\sqrt t,\ |\lambda(v)|\le t\). The derivative of the enclosed symplectic area is the orbit period by the planar Hamilton equations. A continuous positive period dividing one fixed time must be constant on the whole interval, contrary to that area estimate.

If \(m=1\), a nonnegative biquadratic of rank one in the \(v\)-slices has one of the forms
\[
                      Q=a(u)\lambda(v)^2
                      \quad\text{or}\quad Q=(u^\mathsf T B v)^2
                                  \ \text{with }B\text{ invertible}.
\]
Indeed the three coefficients \(A_0,B_0,C_0\) of the \(v\)-form, using twice the mixed entry, satisfy \(A_0 C_0=B_0^2\). A square-free quadratic diagonal coefficient divides the mixed coefficient and forces proportionality. Otherwise the nonzero positive diagonal coefficients are linear squares up to scaling, giving the bilinear square by factorization. A rank-one bilinear matrix belongs to the first case. In that case \(a(u)\) is conserved, so one again obtains the planar contradiction. The \(u\)-equation is linear on a fixed positive \(v\)-oval, so the full solution exists on every bounded time interval.

In the invertible case use separate determinant-one real changes of the two pairs to write \(k(v)=c|v|^2\) and \(u^\mathsf TBv=d(u_1v_1+\delta u_2v_2)\), where \(c,d>0\) and \(\delta=\operatorname{sgn}\det B\). The simultaneous rotation moment \(S=(|u|^2+\delta|v|^2)/2\) is conserved. Reduce at \(S=s>0\) near \(v=0\), using the slice \(u_2=0,\ u_1>0\). The reduced symplectic form is the ordinary \(v\)-plane form and
\[
                   F^2=c^2|v|^4+d^2(2s-\delta|v|^2)v_1^2 .
\]
The radial derivative of the right side is positive off zero on a small disk. Thus small levels are again single smooth ovals of areas \(O(t^{3/2})\). Their lifts stay in compact subsets of the limiting domain at each positive level and inherit the common period. This is the same contradiction. The normal quadratic term vanishes identically near the axial states and hence everywhere on the connected slit \(T^*N\).


### 7.2. The quartic transverse oscillator is a square

At generic nearby tangential states the leading normal quartic \(Q_4\) of \(P_*\) is positive definite, by its value at the equatorial states and continuity. Scale the normal pair by \(\epsilon\), using time \(t/\epsilon^2\) for the \(P_*\)-flow. The limit is the \(Q_4\)-flow on the normal plane with the tangent state frozen. On a positive oval it is complete.

There are finite trigonometric signals for all homogeneous powers of one fixed degree in the two normal variables. Indeed choose an invariant expression of finite positive normal order \(j\) along \(N\), such as the full gradient Gram determinant. At a generic nearby basepoint its leading coefficient is nonzero. Compose with the original geodesic flow at any sufficiently small fixed time \(s\). The degree-\(j\) term in the normal plane is a nonzero scalar times the \(j\)-th power of a linear form whose direction varies with \(s\), by the ordinary initial position and velocity Jacobi data. The scaled time recurrence has bounded frequencies since the \(P_*\)-frequencies are \(O(\sqrt{P_*})\). Divide by \(\epsilon^j\) and take the limit of this constant-coefficient equation in time. Repeated roots can allow polynomial amplitudes, but the limiting signal on the oval is periodic, hence a pure trigonometric polynomial. The \(j\)-th powers of these varying linear forms span all binary forms of degree \(j\).

Thus the slope \(z=v_2/v_1\) on \(Q_4(v)=1\) is a rational function of the time exponential in period units, by taking the quotient \(v_1^{j-1}v_2/v_1^j\). It is nonconstant. The Hamilton equations and homogeneity give
\[
                             \dot z^2=16 Q_4(1,z).
\]
If this positive binary quartic were not a square, it would have four distinct nonreal roots by conjugation. At every preimage of a simple root the rational map \(z\) has even local degree by the squared derivative identity, including over zero and infinity of the time variable. A rational map of degree \(D\) would thus have ramification at least \(4D/2\), exceeding \(2D-2\). Therefore \(Q_4\) is the square of a positive quadratic on the open set. This argument needs no continuation of the square root of the *whole* angular invariant.

### 7.3. Equating the two metrics

Use signed normal coordinates \(r,p\) for \(N\) and its dual momentum. The vanishing normal Hessian implies \(f'(1)=0\) in §3.3. The cubic \(f\) has \(f(1)=-1,\ f(0)=1,\ f'(0)=-18K/\ell\). Consequently
\[
       (1+C)E^3=2p^4(p^2+D),\qquad D=3\ell-9K
                       \qquad (r=0).
\]
By (XD1) the leading normal quadratic of the root \(\sqrt{P_*}\) is therefore
\[
                     U r^2+2 B r p+T p^2,\qquad T=\sqrt D/(3\ell).
\]
Its determinant \(c=UT-B^2\) is positive and constant locally, since the linear oscillator obtained by rescaling the root has frequency \(2\sqrt c\) and a common period. The coefficients are analytic on the positive patch, by the positive quadratic square just proved.


Let a prime denote differentiation by the intrinsic Hamiltonian \(\ell/2\), and \(\mathcal R_\nu(y,\eta)\) the ambient curvature pairing of the unit normal and the velocity of that Hamiltonian. This is a quadratic form in \(\eta\). The leading square root is conserved under the normal Jacobi equation \(r'=p,\ p'=-\mathcal R_\nu\,r\), since the original energy commutes with \(P_*\) and \(N\) is totally geodesic. Comparing gives \(T'=-2B,\ U=\mathcal R_\nu T+T''/2\). Substituting into the determinant yields
\[
               9c\,\ell^2=\mathcal R_\nu D+
                       \tfrac14 D''-\frac{3(D')^2}{16D}.        \tag{XD2}
\]
The identity holds on the tangent momentum open patch and hence as a polynomial identity after multiplication by \(D\). At the vertex \(D\) is positive definite since the two axial values of \(K/\ell\) equal \(1/4\) and the signs kill the mixed entries. Thus over a base patch near the vertex it is irreducible in real momentum variables. Equation (XD2) gives \(D\mid D'\). Write \(D'=D a\) with \(a\) a fiber-linear polynomial, analytic in the base locally by ordinary coefficient division. Then \(D\mid D''\) as well. Substitution back gives \(D\mid\ell^2\), so \(D=\psi\,\ell\) for a positive scalar function on the patch.

This proportionality continues globally by analyticity, taking \(\psi\) from the metric trace. Along unit geodesics \(\psi\) stays positive. If it reached zero from the positive locus at finite time, its vanishing order \(m\) would be even and the derivative terms in (XD2) would have leading factor \(m(m-4)/16\) times a positive coefficient and the power \(m-2\) of the distance to the zero. The resulting limit is nonpositive, contradicting \(c>0\). On unit tangent states (XD2) now says that \(u=\psi^{1/4}\) satisfies
\[
                       u''+\mathcal R_\nu u=9c\,u^{-3}.
\]
The remaining step uses the normal return and equal area, an argument supplied by the author of [the companion sphere resolution](sphere-resolution.md). In the normal Jacobi equation the complex solution \(u\exp(i\varphi)\) has \(\varphi'=3\sqrt c/u^2\), as follows by differentiation. Thus the rotation increment over the common prime period \(T\) of the section is \(3\sqrt c\int_0^T\psi^{-1/2}\,dt\). The two normal multipliers are roots of unity by [VL and VF](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/vertex.md), since the ambient twist is scalar. The increment is therefore a rational multiple of \(2\pi\), hence constant by continuity and connectedness. On a coordinate circle \(\psi=\psi_0=3/4\) by the axial values. Averaging over normalized Liouville measure gives the area average \(\mathbb E(\psi^{-1/2})=\psi_0^{-1/2}\).

Also \(K=(3-\psi)\ell/9\) with \(0<\psi<3\). The round metric of cometric \(4K\) and the original section have equal prime length by the axes, hence equal areas by §3.3. The conformal area formula gives \(\mathbb E((3-\psi)^{-1})=(3-\psi_0)^{-1}\). The two functions are strictly convex with opposite monotonicities, so Jensen gives both inequalities on the mean, hence equality and \(\psi=\psi_0\) identically. This proves (XI5) in the remaining case. The entire dihedral label over the mirror is again the round formula at the end of §3.3, since the cubic is determined by its endpoint data and the tangent derivative.


## 8. The case of two equal longer axes

Now \(T_1=T_2=2\pi>T_3\), with \(N\) the periodic \((1,2)\)-section and \(E_3\) the closed third axis. Both other sections have positive correction \(\kappa=(2\pi/T_3)^2-1\). The unit label \(b\) on \(N\) is constant. It is a dihedral wall from either meridian. Use \(P\) as in §1.

**All normals to \(E_3\) have label \(b\).** At the positive first axis repeat the mixed transversal of XC with \(q=(x_2,\xi_3)\), \(p=(\xi_2,-x_3)\). Parity and coordinate-axis vanishing at \(x_1=q=0\) hold exactly as before, using the entire periodic \(N\) for the \(\xi_2\)-axis. The leading \(q\)-quadratic is \(a q_2^2\), \(a>0\), since the other pair lies in \(T^*N\). If there is a nonzero first polynomial \(g(p)\), the scaled limit in (XC1) has \(V_1\) constant. For fixed generic nonzero \(V_1\), \(g(V_1,V_2)\) is a nonconstant nonnegative polynomial in \(V_2\), tending to infinity with \(|V_2|\). Take a regular positive energy oval of this one-dimensional oscillator. The nonzero Gram determinant test of §1.2 has a leading polynomial in \(V\) vanishing on both coordinate lines, hence varies on this oval for generic fixed \(V_1\). The unused \(Q_1\) variable can drift but has no effect on the polynomial in \(V\), and the solution exists on each bounded interval. This contradicts polynomial time dependence as in §1. Therefore \(P\) vanishes on the mixed transversal \(q=0\), hence on the entire conormal by analytic continuation.


### 8.1. The circle of normal directions

Use the unit conormal torus \(\mathcal T\) of \(E_3\), with its primitive angle \(\theta\) and angle \(\phi\) of the unit normal measured from the first coordinate plane. The two transverse mirror directions give a global orthonormal framing, using the labeled coorientations. In Fermi coordinates trade the two normal momenta for their modulus \(k>0\) and direction angle \(\phi\), with dual variables \(-x_\perp\cdot n(\phi)\) and \(-k x_\perp\cdot n'(\phi)\) by the canonical swap. Together with \(\theta,p_\theta\) these are canonical coordinates. The positive conormal is the zero section in these variables over \((\theta,\phi,k)\). The leading quadratic of \(P\) there ignores the dual of \(k\), because the Hamiltonian field of \(H\) is in that direction at the zero section and commutes with \(P\). Homogeneity removes \(k\) from the remaining coefficients. This gives a nonnegative analytic quadratic \(K\) on \(T^*\mathcal T\). Equivalently it is the transverse quadratic in small positive distance coordinates along the normal congruence, independent of that distance by commutation. In particular the same scaling proof as in §3.1 gives periodicity of \(\sqrt K\) and the finite signal estimates for the position functions on a small regular normal tube.

This tensor has maximum rank one. If two, the maximal-component argument of §3.1 would make it an elliptic metric on the whole torus with periodic geodesics and compact universal cover, impossible. Along the circle \(\phi=0\) the two-section restriction gives coefficient \(\kappa\) in the \(\theta\)-direction, and reflection kills the mixed entry. Thus \(K/\kappa\) is the square of an analytic vector field \(Z\) near this circle with \(Z=\partial_\theta\) on it. The time-\(2\pi\) map of \(Z\) fixes a neighborhood of the circle pointwise. Indeed \(Z\) has a fixed period there by the lifted period of \(\sqrt{K/\kappa}\), first following the motion on a small tube for that finite time. The period is an integer multiple of \(2\pi\) on the central circle. The time-\(2\pi\) map has positive transverse derivative there by orientation and is the identity on the circle. Its finite order forces its differential to be the identity, so the local isometry argument for an averaged metric applies.


Set \(\alpha=\langle b,I\rangle,\ \beta=\sqrt{P/\kappa}\). The time \(2\pi\) of \(\alpha\) is a return time. At the first axis, on one incident mirror its flow is the ordinary meridian motion. On the other it is geodesic flow on the periodic \(N\), of prime period \(2\pi\). The spanning one-jet argument of §3.1 applies. The half-period preserves \(\mathcal T\), by commuting with \(R_1R_2\iota\). It induces an involution \(S\) on \(\mathcal T\). Along \(\phi=0\) it takes \((\theta,0)\) to \((\theta+\pi,\pi)\) by the meridian formula. On the entire fiber \(\theta=0\) it takes initial directions at one vertex in \(N\) to directions at the other vertex. Indeed the two vertices are the only fixed points on \(N\) of \(R_1R_2\). This half-turn reverses geodesics from a vertex, so the half-period endpoint is a fixed point. Connectedness and the axial example select the opposite vertex. The transfer is a circle diffeomorphism since applying the half-period twice is identity. It sends both signed coordinate pairs to their opposite pairs by the axial formulas, so preserves orientation.

The same scaling and averaging as in (XL1) give on an open angular component
\[
                   \Phi_\beta^{2\pi}=1,\qquad
                   \Phi_\alpha^\pi\Phi_\beta^\pi=R_1R_2.        \tag{XE1}
\]
Near the first direction the limiting positive signed branch of \(\beta\) acts by the cotangent lift of \(Z\), on the half of scaled covectors where their evaluation on \(Z\) is positive. The half-period \(\alpha\)-map acts in the limit by the cotangent lift of \(S\), since it preserves the positive conormal and satisfies the normal symplectic pairing formula. The composite \(R_1R_2 S\) fixes the circle \(\phi=0\) setwise, translating by \(\pi\), and preserves the local signed field \(Z\), by invariance of the quadratic and its orientation on the circle. It has order two. Composing with \(Z\)-time \(\pi\) therefore gives a finite-order map fixing that circle pointwise with positive transverse derivative at \(\theta=0\), by the orientation check. This derivative stays positive throughout. As above this finite-order map is identity locally, so the limiting identity lifts to the exact second identity in (XE1).


As in §3.2 the test periods lie in \(\pi\mathbb Z^2\). Compare in a small regular normal tube, letting the angular covector tend to zero along the signed branch near \(\phi=0\). Taking the tube distance to zero forces the shifted endpoint to belong to \(E_3\), since the finite comparison maps preserve the labeled mirrors. On \(\phi=0\) the limiting \(\beta\)-motion translates the starting angle by its time. Return of the normal geodesic to \(E_3\) then forces the \(\alpha\)-shift to be an integral multiple of \(\pi\). Starting at a vertex now forces the \(\beta\)-shift also to be an integral multiple of \(\pi\). The comparison on these special directions follows by continuity from ordinary regular tube points as in SP2. Thus (XE1) and the same lattice calculation give exactly the list (XI4) as necessary possibilities here too.

### 8.2. The sixth-order mixed coefficient vanishes

Take the Fermi coordinates along \(E_3\) with \(\theta\) its primitive angular parameter, \(m=p_\theta\), and \(p_1,p_2\) the transverse normal momenta. The frame is parallel along the geodesic by its two distinct sign characters. Therefore over \(E_3\)
\[
                   2H=p_1^2+p_2^2+(1+\kappa)m^2 .
\]
Use \(C=\cos(h\theta_{\rm act})\) with angle measured from the wall of the normal label \(b\). Set \(F=(1-C)(2H)^{h/2}\). Its restrictions at \(p_1=0\) and \(p_2=0\) are given by the two section laws and its restriction at \(m=0\) vanishes. Both transverse signs and overall momentum reversal preserve it, so only even powers of the three variables occur. At \(h=4\) we have immediately
\[
                  F=8\kappa m^2(2H-\kappa m^2).
\]
At \(h=6\) the only possible additional term is
\[
           F=2\kappa m^2(6H-4\kappa m^2)^2
                           +a(\theta)m^2p_1^2p_2^2 .             \tag{XE2}
\]
We prove \(a=0\), without having to assume a sign for it.


At \(m=0,x_\perp=0\), \(F\) has zero value and first derivatives. Its normal quadratic part in \((x_\perp,m)\) kills the direction \((p_\perp,0)\), by conservation along the ordinary geodesic and nonnegativity. Thus as a polynomial it takes the form
\[
             A(p)m^2+2B(p)mJ+D(p)J^2,\qquad
             J=x_1p_2-x_2p_1 ,
\]
where \(A,B,D\) have degree \(h-2\) in \(p=(p_1,p_2)\). Indeed a polynomial row annihilating \(p\) is divisible as a row by \((p_2,-p_1)\) since the two coordinates are coprime, and the symmetric quadratic block uses this argument twice. In the canonical swap \(J\) is the angular covector dual to \(\phi\). At \(k=1\) the quadratic is \((h^2/2)K\). Hence every entry of the two-by-two angular matrix \(K/\kappa\) is Laurent in \(e^{i\phi}\) of degree at most \(h-2\) in both directions.

In the sixth-order case the \(\theta\theta\) entry is \(1+f(\theta)\sin^2(2\phi)\), with \(f\) a fixed nonzero multiple of \(a\) by (XE2). If \(f\ne0,-1\) on an interval, this Laurent polynomial has eight distinct roots in \(\mathbb C^*\) and exponents \(\pm4\). Since the determinant is zero, it divides the mixed entry by square-freeness. The common degree bound makes the quotient constant in \(\phi\), which must be zero by the transverse reflection. Thus the mixed entry vanishes identically by analyticity, and so does the second diagonal entry. On the band about \(\phi=0\) the resulting field \(Z\) has speed \(\sqrt{1+f(\theta)\sin^2(2\phi)}\) along \(\theta\) only. Its time \(2\pi\) return with winding one gives
\[
                 \int_0^{2\pi}(1+tf(\theta))^{-1/2}\,d\theta=2\pi
\]
for every small \(t=\sin^2(2\phi)\). Differentiating twice at zero gives \(\int f^2=0\), impossible on the chosen interval. The remaining alternative \(f\equiv-1\) is excluded because the absolute \(\theta\)-speed is bounded by one everywhere and is strictly smaller at nonzero small \(\phi\), contradicting unit winding in time \(2\pi\). This proves (XE2) with \(a=0\) in all cases.

Consequently the dihedral orbit over the entire shortest axis is exactly that of
\[
              \big(\sqrt{p_1^2+p_2^2+m^2},\ \sqrt\kappa\,m\big).
                                                               \tag{XE3}
\]
Moreover in the quartic case \(Z=\partial_\theta\), since the off-diagonal entry now has square of degree at most two and simultaneous sign symmetry leaves no nonconstant frequency of absolute size at most one.


### 8.3. No twist of the conormal direction circle

In fact \(Z=\partial_\theta\) in the sixth-order cases too. Work at the shortest axis in the Fermi coordinates of §8.2. The frame is parallel and the metric has zero first derivatives there. At a fixed point write \(p=(p_1,p_2)\), \(J=x_1p_2-x_2p_1\). The coefficient linear in \(x_\perp\) of \(F\) has form
\[
             J m p_1p_2\big(A(\theta)|p|^2+B(\theta)m^2\big).
                                                               \tag{XE4}
\]
Indeed (XE3) makes the axial derivative zero, and conservation makes the spatial term divisible by \(J\). Parity requires the other factor to be odd in each momentum. Its remaining quadratic part initially allows different coefficients of \(p_1^2,p_2^2\). But the mixed entry of \(K/\kappa\), whose square has Laurent degree at most four by rank one and the constant first entry, has degree at most two. Thus the coefficient multiplying \(p_1p_2\) at \(m=0\) after division by \(m\) is independent of the transverse angle.

First \(B=0\). At an equatorial tangent state of \(E_3\) the nonnegative angular invariant vanishing there, \(F\) or \(2(2H)^3-F\), has zero Hessian in the four normal directions. Indeed on each incident cotangent mirror its first nonzero transverse order is four, and the two mirror signs kill mixed entries. Its fourth normal term is transported by the linearized geodesic flow, by taking the fourth-order terms of the conservation identity. The two normal Jacobi equations are identical. Their coefficient for a unit velocity is \(1/(1+\kappa)\), the Gaussian curvature of the twisted round equator, by differentiating the inverse warp. The signs kill the off-diagonal curvature and the normal frame is parallel. In \(\theta\)-time the normal oscillator frequency is \(1/(1+\kappa)\), since the axial unit speed in that angle is \(\sqrt{1+\kappa}\).


The restriction of the transported fourth-order form to \(x_\perp=0\) is a fixed multiple of \(|p|^4\) by (XE3), independent of \(\theta\). After subtracting the square of the isotropic oscillator energy with that normalization, the remainder therefore vanishes when \(x_\perp\) and \(p\) are proportional. Indeed the oscillator flow rotates the whole momentum plane through precisely these slopes. At the vertex the simultaneous sign and reversal make the remaining form even in \(x_\perp\) at fixed momenta. It is divisible by \(J\), hence has form \(J(a x_1p_2+b x_2p_1)\) there by the individual transverse signs. The part symmetric in \(x_1p_2,x_2p_1\) rotates at twice the oscillator frequency, whereas the antisymmetric part gives a constant multiple of \(J^2\). For \(\kappa=3\) or \(1/3\) twice the frequency is \(1/2\) or \(3/2\), forbidden by \(2\pi\)-periodicity in \(\theta\). Thus only \(J^2\) remains. There is no term linear in \(x_\perp\) in this normal quartic. In (XE4) that proves \(B=0\).

When \(\kappa=3\), take \(m\ne0,\ |p|^2=(3\kappa-1)m^2\). Here \(F=2(2H)^3\), so the derivative in (XE4) vanishes by the upper bound and the zero first metric derivatives. This proves \(A=0\).

For \(\kappa=1/3\) instead take \(p=i\lambda n\) with \(n\) a real unit two-vector and \(\lambda^2=(1-\kappa/3)m^2\). The complexified polynomial \(3(2H)-4\kappa m^2\) is zero over this point of the shortest axis, while \(2H\ne0\). By (XE2) with \(a=0\), the entire differential in the momentum and the axial position vanishes for \(F\). Its complex Hamiltonian motion here keeps the position and \(m\) fixed. On the imaginary circle of \(p\)'s the remaining velocity is a real constant times \(A(\theta)n_1n_2\) in angular coordinates, by (XE4). Thus, if \(A(\theta)\ne0\), each open quadrant contains an orbit tending to one of the endpoint axes.

Along this circle the recurrence of every measured expression and each of its fixed original time derivatives under \(X_F\) has only zero frequencies. Indeed the roots are the corresponding finite linear forms in \(\nabla_I F\), enlarged by ambiguity transforms, whose symmetric coefficients are invariant polynomials. These identities hold at the complex covectors by polynomial continuation. The two invariants \(2H,F\) there agree with a real wall value, where \(\nabla_I F=0\). Hence every such time signal is polynomial. Choose the gradient Gram determinant and its first nonzero normal order along a generic arc of \(E_3\). Its original geodesic derivative of that order at the circle of momenta equals a nonzero homogeneous polynomial in \(p\) vanishing at the two axes by mirror symmetry. It is bounded along the imaginary-circle orbit and varies on an open arc, impossible for a polynomial time signal. Thus \(A=0\) on the generic arc and everywhere. This proves \(Z=\partial_\theta\) for both sixth-order alternatives.


### 8.4. A square-root criterion from complex oscillator rays

Let \(P_*\) be squared distance to the short equatorial label line, which is a reflection wall in each of (XI4). Work near the positive axial states in the four normal phase variables \(z=(x_\perp,p)\) and longitudinal variables \(\theta,m\). Its leading quartic is a positive multiple of the square of the isotropic oscillator energy.

To verify this assertion, in the sixth-order cases §8.3 allows additionally a constant multiple of \(J^2\). In the fourth-order case the same divisibility by \(J\) and transport argument apply. No spatially linear term is possible at any point of the equator, since \(K\) has zero mixed entry and now the analogue of (XE4) is just \(A(\theta)Jmp_1p_2\). Thus the coefficient multiplying the symmetric product \(x_1p_2+x_2p_1\) must vanish, since its oscillator transport would give a term \(p_1p_2\) in that factor. This leaves the same possibility of a \(J^2\) addition. On scaling \(z=\epsilon Z\), the normalized root \(\sqrt{P_*}\) has limiting flow of \(\sqrt{aH_2^2+bJ^2}\) with \(a>0\) and \(H_2\) the positive isotropic oscillator quadratic. The two commuting angular flows of \(H_2,J\) are periodic with independent generators on an open set. A common period of this limit implies the two velocity coefficients are constant there by discreteness of the period lattice, so \(b=0\). The limiting period is valid on whole trajectories with positive leading quartic because the two oscillator integrals stay fixed, hence the orbits stay in compact subsets of that domain.

**Lemma XO.** In this situation \(P_*\) is the square of a real analytic germ near the axial states.

Write \(Q_2\) for the positive oscillator square root of the leading quartic. Complete the square in successive degrees in \(z\). If this fails there is an analytic polynomial in the transverse variables \(Q=Q_2+O(|z|^3)\), with analytic longitudinal coefficients, such that
\[
                    P_*=Q^2+D_n(z)+O(|z|^{n+1}),\qquad n>4 ,
\]
and the first residual homogeneous form \(D_n\) is not divisible by \(Q_2\). The longitudinal arguments are suppressed. At each degree the test is division by \(2Q_2\), with analytic dependence whenever divisible, by coefficient comparison with a nonzero leading coefficient. Work at generic real longitudinal parameters where divisibility fails.


Take a generic complex point \(Z_0\ne0\) on the irreducible quadric \(Q_2=0\) with \(D_n(Z_0)\ne0\). Put \(z=\epsilon Z\), \(c=Q/\epsilon^{n/2}\), and take initial points on the exact complex wall \(P_*=0\) approaching
\[
                     Z=Z_0,\qquad c^2=-D_n(Z_0).
\]
The equations for the scaled initial points are \(\epsilon^{-2}Q(\epsilon Z)-\epsilon^{n/2-2}c=0\) and \(c^2+D_n(Z)+O(\epsilon)=0\); the implicit function theorem applies in \(\sqrt\epsilon\) since \(dQ_2\ne0\) and \(c\ne0\). Use time \(t=\tau/\epsilon^{n/2}\) of the \(P_*\)-flow. In the enlarged variables \((Z,c)\) the analytic equations converge locally to
\[
        Z'=2c X_{Q_2}(Z),\qquad c'=\{Q_2,D_n\}(Z),
                     \qquad c^2=-D_n(Z).
\]
Indeed the remaining transverse term in the first equation has order \(\epsilon^{n/2-2}\), the second follows from \(\{Q,Q^2\}=0\), and all longitudinal velocities are \(O(\epsilon^2)\) or smaller. Thus convergence of all finite time jets is legitimate even though the initial points are complex.

For the original invariant gradient tests the \(P_*\)-recurrence has only zero frequencies on this complex wall near the axial state. The coefficients are analytic functions of local invariant polynomials and the roots are linear forms in the perpendicular component of the two-dimensional action vector. The squared component vanishes here and the action line has a one-dimensional normal, so every root is zero. The recurrence thus reduces to a fixed pure time derivative by holomorphic continuation. Use the gradient Gram determinant at a generic point of the equatorial axis with nonzero leading normal polynomial \(h(x_\perp)\) of degree \(j\). Divide by \(\epsilon^j\). The limit \(h(X_\perp(\tau))\) must be a polynomial in the scaled time, by the uniform order of this pure derivative.


On the complex oscillator orbit write \(X_\perp=a\zeta+b/\zeta\), with momentum the corresponding constant times \(i(a\zeta-b/\zeta)\). Here \(\zeta\in\mathbb C^*\) is the ordinary exponential angle and \(a\cdot b=0\) by \(Q_2=0\). At a generic starting point both \(h(a)\) and \(h(b)\) are nonzero. Indeed either vector ranges over an open set, with the other constrained to its perpendicular line. These two open conditions and \(D_n(Z_0)\ne0\) are simultaneous on the irreducible quadric. Thus \(h(X_\perp)\) has a pole at each of \(\zeta=0,\infty\).

The function \(D_n\) on this orbit is a nonzero Laurent polynomial \(D(\zeta)\), and the time differential is a nonzero constant times
\[
                         \frac{d\zeta}{\zeta\sqrt{-D(\zeta)}} .
\]
If \(D\) is nonconstant, approach one of its poles at zero or infinity by a path avoiding the finitely many zeros. The time integral converges at that end. The identity saying that \(h(a\zeta+b/\zeta)\) is a polynomial of this time integral continues along the path by ordinary analytic continuation of both sides. One side diverges and the other has finite limit. If \(D\) is constant, \(\zeta\) is a nonconstant exponential in time and the Laurent polynomial with both extremes nonzero cannot be polynomial in time. Both alternatives are impossible. This proves divisibility in every degree.

For convergence use Weierstrass preparation of \(P_*\) in one transverse momentum variable about zero. Its order there is four, since \(Q_2\) is positive. In the formal power series ring the prepared monic quartic is the square of the prepared monic quadratic of the formal square root by uniqueness. The two coefficients of the latter are analytic, obtained successively from the cubic and quadratic coefficients of the former. A local analytic root of the unit now proves XO.


The scaled time equations in detail are as follows. On the complex oscillator orbit one may choose arbitrary independent complex transverse amplitudes \(a,b\) with \(a\cdot b=0\). Their use in XO requires only the normal coefficients of the ordinary tests, and the initial Hamiltonian recurrences extend across their complexified covectors. Thus the proof works also when the corresponding line is the same dihedral wall as the normal label but is approached on a different ray.

### 8.5. A square near ordinary wall crossings of the shortest axis

We need a second square-root argument, now at nonzero transverse velocity. Write
\[
                F=(1-C)E^{h/2},\qquad G=(1+C)E^{h/2},
                                \qquad E=2H .
\]
On the shortest axis (XE3) gives \(F\) an exact quadratic zero at \(m=0\). At \(h=6,\kappa=3\) it also gives \(G\) a quadratic zero at \(|p|^2=8m^2\), with \(p\) the two transverse momenta. In both cases the local angular invariant \(P_0\) of squared distance to the corresponding label line differs from the chosen \(F\) or \(G\) by a nonvanishing positive analytic factor. In particular the positive root of \(P_0\) has a common return time. We show that the chosen invariant has a local analytic square root.

Use the canonical swap of §8.1 with coordinates \((\theta,\phi,k;m,l,v)\), \(v=-x_\perp\cdot n,\ l=-k x_\perp\cdot n'\). Work on \(v=0\) at a fixed positive energy, solving for \(k>0\). This is a transversal as \(\partial_k H=k\ne0\) at \(v=l=0\). The transverse symplectic form has the two ordinary pairs \((\theta,m),(\phi,l)\). At the wall \(l=0,\ m=m_0\), the value \(m_0\) is constant on this torus at fixed energy. On the transversal, \(P_0\) has a positive quadratic coefficient in \(m-m_0\), independent of \(\theta,\phi\), by the explicit axial formula. Real analytic completion of the square gives
\[
          P_0=A(\theta,\phi,m,l)(m-M(\theta,\phi,l))^2+
                                  g(\theta,\phi,l),
\]
with \(A>0,\ M(\theta,\phi,0)=m_0,\ g\ge0\). These functions and the following calculations can also be taken analytic in energy. The minimizing \(M\) is uniquely defined near \(m_0\), so the formula is global in the two angle variables. There is no linear term of \(M-m_0\) in \(l\). Indeed all spatial derivatives of the invariant vanish on the axis for all momenta by §§8.2–8.3, as do the spatial derivatives of energy in the Fermi frame. These identities hold also for \(P_0\) by the local inverse at the angular wall. Thus the mixed derivative is zero. The possible \(l^2\) coefficient of \(g\) requires a return argument, since the linear momenta \(m,l\) commute.


If \(g\) is not identically zero, use its first nonzero \(l\)-term \(l^{2j}g_0(\theta,\phi)\) at a generic fixed energy with \(j\ge1\). Set \(l=\epsilon u,\ m-M=\epsilon^j w\). For \(j\ge2\) the positive-root equation for \(\sqrt{P_0}\), in ordinary time on the transversal, tends on the positive branch \(w>0\) to the one-degree-of-freedom Hamiltonian motion
\[
                   \sqrt{A_0 w^2+u^{2j}g_0(\theta,\phi)},
\]
where \(A_0>0\) is constant and \(\phi,u\) stay fixed. To verify this, in the variable \(m-M\) the bracket with \(\theta\) is canonical. The extra terms in its derivative use \(M_\phi=O(\epsilon^2)\), \(M_l=O(\epsilon)\) against derivatives of the root at fixed \(m-M\), of orders \(O(\epsilon^{j-1}),O(\epsilon^j)\), respectively. After division by \(\epsilon^j\) they tend to zero. The \(l\)-equation divided by \(\epsilon\) and the \(\phi\)-equation are both \(o(1)\).

We justify the return test without assuming that a flow tangent to the energy level preserves a chosen transversal. On the coordinates of the transversal with energy variable included, the restricted symplectic form is independent of the energy, since \(v=0\). Flowing by the original \(H\)-time gives the usual product symplectic form with an extra canonical time-energy pair. This product parametrization can be used with unwrapped time on the whole real line, since each real time map is symplectic and the transversality persists under transport. The pullback of \(P_0\) is independent of this time by commutation. Thus the transversal equations above are exact for the transported coordinates. The extra time variable integrates the energy derivative of the root, which stays bounded and has a continuous limit on compact sets with \(w>0\). Indeed in the completion of the square the only term not of positive order in \(\epsilon\) comes from differentiating \(M\), and \(g_E=O(\epsilon^{2j})\) by taking the first nonzero degree on an open energy patch.


Choose \(\theta,\phi\) with \(g_0>0\). In any continuous family of limiting motions over the common return time \(T\) with these initial angles, all scaled starts have the same limiting ambient state. The limiting terminal point in the transversal must lie on the original geodesic of that one state, by the exact return of \(\sqrt{P_0}\) and the continuous limit of the extra time. The terminal section points have \(l=0,m=m_0\), hence are over \(E_3\). A geodesic starting transversally to \(E_3\) meets it at only discrete times, by analyticity and nonzero transverse velocity. Thus both terminal angles belong to a fixed countable set.

For \(j\ge2\), fix initial \(u=1\) and vary the initial \(w\) over a sufficiently large positive interval extending to infinity, so the limiting motion stays on this branch up to \(T\). At each finite large initial \(w\) the limiting \(\theta\)-speed is at most \(\sqrt{A_0}\) and strictly smaller at the start, whereas its advance tends continuously to \(T\sqrt{A_0}\) at infinity. This contradicts countability.

For \(j=1\) the same scaling instead gives the full canonical flow of \(\sqrt{A_0w^2+u^2g_0(\theta,\phi)}\) in the two pairs \((\theta,w),(\phi,u)\). The correction from \(M-m_0\) is now of order two in \(l\) and disappears. Start at \(u=0,\ w>0\). This solution has \(\theta(t)=\theta(0)+\sqrt{A_0}t\) and the other three variables constant. Nearby initial \(u\) stay in the regular positive chart over the fixed time. The derivative of the terminal \(\phi\) with respect to initial \(u\) at zero is
\[
        (\sqrt{A_0}w)^{-1}\int_0^T
               g_0(\theta(0)+\sqrt{A_0}t,\phi(0))\,dt>0
\]
by direct linearization. This again contradicts countability. Hence \(g=0\). By propagation in the extra time and variation of energy the desired local square holds in full ambient coordinates.

In particular at the axis and for a generic transverse \(p\), the polynomial \(F\) has a double root \(m=0\), with all other roots separated from zero. On every nearby fiber the local square gives a repeated root near that one. Its factor degree is settled next.


### 8.6. Fiber polynomials and the repeated plane

By the elementary trigonometric formulas, over \(E_3\) we have
\[
 \begin{array}{c|cc}
     &F/2&G/2\\\hline
 h=4 &4\kappa m^2(E-\kappa m^2)&(E-2\kappa m^2)^2\\
 h=6 &\kappa m^2(3E-4\kappa m^2)^2&
                      (E-\kappa m^2)(E-4\kappa m^2)^2 .
 \end{array}                                                    \tag{XE5}
\]
In particular in degree four \(G/2=D^2\) on nearby momentum fibers for a quadratic \(D\). Indeed XO gives the analytic square near a pure tangential momentum. Fix \(m=1\) and vary small \(p_2\). All four roots as a polynomial in \(p_1\) are in the square-root neighborhood by continuity from the axis, and all have even multiplicity. The polynomial identity for a square follows by comparing the top two lower coefficients of the monic quartic with those of the candidate square, then continuing in \(p_2\) and homogenizing. The same argument in degree six gives
\[
                           G/2=D^2 V                            \tag{XE6}
\]
on nearby fibers, with \(D,V\) quadratic and close to \(E-4\kappa m^2,E-\kappa m^2\), respectively. For \(\kappa=1/3\) the repeated roots of \(G\) on the axis at \(m=1\) and small \(p_2\) are near zero. Use XO again. For \(\kappa=3\) the two repeated roots are near \(\pm\sqrt8\), and use the second square in §8.5 around both real directions instead. For either value take a generic small nonzero \(p_2\). The two distinct double roots remain double and the two simple roots remain simple for all nearby parameters. In the variable \(p_1\) over the rational function field of \(p_2,m\), the monic gcd with the derivative has degree two and its square divides \(G\), by polynomial division on this open set. Gauss's lemma gives homogeneous polynomial factors over the real momentum space since the leading \(p_1\)-coefficient is a nonzero scalar. Their coefficients are analytic locally, either by taking the unique monic gcd on a fixed nonzero minor patch and interpolating its coefficients, or by the local inverse of the multiplication map in (XE6) with \(D\) monic. The derivative of that map is injective since \(D,V\) are coprime at the axis. In particular \(V\) is positive definite nearby.

We justify the repeated **linear** factor of \(F\), including the possible cubic ambiguity in degree six. At the axis and near \(m=0\) the repeated root persists by §8.5. Thus on nearby fibers a repeated irreducible factor occurs whose zero set contains this local sheet. To see the factor choice, work at a fixed nearby basepoint. The analytic root in \(m\) on an open patch of transverse momenta defines a graph on which \(F\) and its \(m\)-derivative vanish. Polynomial factorization and the resultant test in \(m\) show that one irreducible factor of positive \(m\)-degree containing an open piece of this graph occurs at least twice. It is real up to scale since distinct conjugate factors cannot contain the same open graph. On that piece it has nonzero \(m\)-derivative since the multiplicity of \(F\) there is exactly two.


Such a factor cannot have degree two on arbitrarily nearby fibers. Pass to a sequence and take limits of normalized factors in the compact real projective coefficient spaces. Its limiting factor must contain the linear \(m\) at the axis, by persistence of the chosen graph tending to \(m=0\). It cannot contain it twice, since the original multiplicity is two. The remaining axis factor in \(F\) has no other real linear divisor by (XE5), including when it is the square of a binary positive quadratic. This excludes degree two.

In degree six there remains the possibility \(F/2=U^2\) for an irreducible real cubic \(U\). The exact identity is then
\[
                              U^2+D^2 V=E^3 .
\]
On the smooth complex projective conic \(V=0\), the quotient \(U/E\) is a section of degree one whose square equals the restriction of \(E\). It has no poles by that identity. Here \(E\) does not vanish identically on the conic, since \(E,V\) are nonproportional already at the axis. The section is the restriction of a linear form \(L\). Indeed a conic parametrized by binary quadratics identifies the sections with binary quadratics, spanned by the three coordinates. Thus \(E=L^2+\lambda V,\ U=LE+V M_0\) for a nonzero constant \(\lambda\) and a linear form \(M_0\). Put \(M=M_0/\lambda,\ V_1=\lambda V\), and choose \(D_1=D/\sqrt\lambda\) over the complex numbers. Then
\[
               D_1^2=E^2-2LEM-V_1 M^2,\qquad V_1=E-L^2 .
\]
Reducing modulo the irreducible \(E\) gives \(D_1=\pm LM+aE\). Comparing squares now yields
\[
                    (a^2-1)E+2(1\pm a)LM+M^2=0 .
\]
The last two terms have rank at most two, while \(E\) has rank three, hence \(a^2=1\). It follows that \(M\) is proportional to \(L\), so \(U\) has a linear factor. In fact \(L\) is real since it is the unique extension of \(U/E\) on the real-defined conic, by complex conjugation. This contradicts the assumed irreducibility.

Thus the local repeated sheet of \(F\) is a real momentum plane. The constructions hold around every point of the compact shortest axis. On a small positive normal tube take coordinates \((r,\theta,\phi)\) of its normal rays and momenta \((p_r,m,l)\). At every radial momentum with \(p_r>0\) this is precisely the sheet above, since those covectors have \(F=0\) and approach the ordinary double sheet as \(r\to0\). Its fiber tangent plane is the kernel of the normal quadratic of \(P\), given by \(m=0\) since \(K=\kappa m^2\) in these coordinates. Thus \(m^2\) divides \(F\) throughout the tube. This assertion is invariant under the choice of the normal coordinate frame, once the angles have been fixed as in §8.1.


### 8.7. The angular speed test forces a Killing field

Since \(m^2\) divides \(F\) and its complementary factor is nonzero at a radial covector, \(\{F,H\}=0\) implies \(m\mid\{m,H\}\) by comparison on the momentum plane. Write
\[
               E=p_r^2+A m^2+2Bml+Wl^2
\]
in the normal tube. Thus \(\partial_\theta W=0\). In degree four, \(F/2=E^2-D^2\) gives \(D=E+d m^2\) after matching sign. The known radial quadratic coefficient of \(F\) gives \(d=-2\kappa\). Therefore \(m\) is a Killing momentum by commutation of \(D^2\) and \(H\).

In degree six write \(G/2=D^2V\) and normalize \(D=E\) on \(m=0\). This normalization is possible because \(D^2V=E^3\) on the plane and the restricted \(E\) is a positive definite binary quadratic, irreducible over the reals. It also fixes \(V=E\) on the plane. Uniqueness of the repeated factor and this normalization make the choices analytic and invariant on the tube. The first derivative in \(m\) of \(F\) vanishes on the plane, so there are a linear form \(M\) and a scalar \(u\) with
\[
                        D=E+mM,\qquad V=E-2mM+u m^2 .
\]
Put \(M|_{m=0}=M_r p_r+M_\phi l\). The exact identity
\[
             F/2=m^2(3E M^2+2mM^3-u(E+mM)^2)
\]
gives the square of the speed along the wall for the signed action \(\sqrt{P/\kappa}\), namely
\[
       v^2=
       \frac{3(M_r p_r+M_\phi l)^2/(p_r^2+Wl^2)-u}{9\kappa}.
                                                               \tag{XE6a}
\]
Indeed \(1-C=18P/E+O((P/E)^2)\) near this wall. All expressions to first order in \(m\) can be read from the positive side. The signed generator is analytic near every nonzero covector of the plane for a sufficiently small normal tube, since the complementary coefficient is strictly positive there. To verify uniformity, in smooth Fermi fiber coordinates at the axis this coefficient is \(9\kappa E^2\) for \(F/(2m^2)\) on the plane by (XE5). The linear momentum of \(\partial_\theta\) in the normal tube extends as a nonvanishing smooth coefficient vector through the axis in Fermi coordinates, so the polynomial division is regular there.


The signed root Hamiltonian near the plane is \(m\) times a positive analytic function. On \(m=0\) it therefore moves only \(\theta\), at the speed in (XE6a), keeping \(r,\phi,p_r,l\) fixed. Each such circle has a period dividing the same common return time by continuation from the positive side. Its period depends continuously on \((p_r,l)\ne0\), so equals the radial value \(2\pi\). The radial speed is identically one by the coefficient of \(K\). Consequently
\[
       u=3M_r^2-9\kappa,\qquad
       \int_0^{2\pi}
           \left(1+\frac{M_\phi^2/W-M_r^2}{3\kappa}\right)^{-1/2}
                                     d\theta=2\pi               \tag{XE7}
\]
by taking \(l=0\) and \(p_r=0\) respectively.

At the mirror \(\phi=0\), \(M_\phi=0\) by reflection. The integrand is then at least one, so \(M_r=0\) there as well. For fixed regular \(r\), the functions \(M_\phi,M_r\) are respectively odd and even in \(\phi\). If one were not zero identically, take their first nonzero Taylor order \(j\) at this mirror as functions of \(\theta\). Only one can occur at this order by parity. The coefficient of degree \(2j\) in the last integral is a nonzero constant times the integral of the square of its leading function, with positive weight \(1/W\) for the angular term and weight one for the radial term. It cannot vanish. This contradiction proves that \(M\) is proportional to \(m\), and \(u=-9\kappa\).

It follows that \(D=E+d m^2\). The quadratic \(D\) is coprime to \(V\) on a generic tube chart by (XE5) and continuation. Thus conservation of \(D^2V\) implies \(D\mid\{D,H\}\). Also \(m^2\mid\{D,H\}\), since \(m\mid\{m,H\}\). Coprimality of \(D,m\) and the cubic degree force \(\{D,H\}=0\). Then \(V\) commutes as well, and \(V+2D-3E=-9\kappa m^2\) gives the linear Killing momentum \(m\). This completes the angular speed test.


The local Killing field just obtained continues on the complete simply connected reflected three-sphere. In the Fermi frame of the shortest axis it is the field \(\partial_\theta\) and in particular is nonzero at the original vertices. This contradicts [ST1 and NM](spheres.md) in the nonperiodic case. Thus the two-equal-longer dihedral alternative is impossible.
