# Periodic orbit surfaces force a periodic total metric up to a constant angular correction

## 1. Result

Use the [ASR](../dcet21/audit_spherical.md) setting. A smooth metric \(g\) on \(M=S^4\) or \(\mathbb{CP}^2\) is invariant under an effective two-torus. A complete nonconstant band has gradient algebra \(\mathcal A\) of rank four somewhere. We require the all-order common comparison at infinitely many times with uniform jumps, or at a finite list with rational rank greater than the proposed placement dimension. [V](../dcet21/lead_valence.md) and [AQ](../dcet21/lead_analytic.md) supply the two properties used below. The metric and expressions are analytic. Each expression is a finite trigonometric sum along every geodesic with a term bound depending only on the expression. These properties are also sufficient hypotheses in the proof.

Write \(H\) for half the cotangent kinetic energy quadratic form, so \(2H=g^{-1}(p,p)\), and \(\eta=(\eta_1,\eta_2)\) for the momenta of the two infinitesimal rotations \(Z_j\), normalized to periods \(2\pi\). Denote the reflected metric sphere by \(S\).

**Theorem SP.** Suppose the reflected geodesic flow has a common period on the unit tangent bundle. Then there is a real symmetric constant matrix \(A\) such that
\[
                g_*^{-1}=g^{-1}-\sum_{i,j} A_{ij} Z_i\otimes Z_j
\]
is positive definite everywhere and the geodesic flow of \(g_*\) has a common period on its whole unit tangent bundle. The horizontal connection and the reflected sphere are unchanged. Each marked weight expression \(f\in\mathcal A_\mathbb C\) of weight \(w\) has generic frequencies, with multiplicities one, of the form
\[
            w^\top A\eta+\frac{2\pi j}{T}
                    \sqrt{2H-\eta^\top A\eta},\qquad j\in J_f
\]
for a fixed finite subset \(J_f\subset\mathbb Z\), \(\sum_{j\in J_f}j=0\). Here \(T\) is a common period of the corrected flow. At exceptional states terms can disappear. The conclusion on frequency sets holds whenever the reflected sphere has finite isometry group. In the other case ASR gives the standard metric directly in the comparison setting, and one can take \(A=0\) and the usual integer harmonic decomposition there. The correction in the finite-isometry case is unique among constant corrections leading to periodic metrics.

The projective case is already classified since the periodic reflected flow descends to the free antipodal quotient [GW §8](../dcet21/geo_weight.md). The new case of interest is the bigon, even when the angular connection is curved. The theorem preserves the original measurement protocol throughout. It does not assert that \(g_*\) itself admits a comparison. In particular changing the angular cometric also changes the volume measure.

## 2. A determinant semi-invariant that survives amplitude loss

Take a nonzero complex expression of a single torus weight \(w\). It exists for two independent weights by the rank assumption and torus stability, as explained in [BR1](../dcet21/rf_round.md). Write \(X=X_H\), \(a_j=X^j f\). Let \(r\) be the generic Hankel rank and define
\[
       D_f=\det(a_{i+j})_{0\le i,j<r}.
\]
It is an analytic fiber polynomial, nonzero generically by the initial minor lemma of [RN §3](../dcet21/rf_null.md). At a state with generic rank and distinct real frequencies \(\omega_1,\ldots,\omega_r\), the Vandermonde formula gives
\[
       D_f(G_H^t p)=
                    \exp\left(it\sum_j\omega_j(p)\right)D_f(p).
\]
The sum of the frequencies is a global real linear first integral by the analytic recurrence lemma of RN. It is torus invariant, since the weight character multiplying every jet cancels from the monic recurrence. Hence it comes from a torus-invariant Killing field. Assume from now on that the reflected isometry group is finite. Such a field projects to a Killing field on \(S\) by extension across the signed mirrors. To justify the extension, its flow centralizes the torus and preserves each isotropy label. On the orbit disk it preserves the distance to each boundary face and the metric in the interior. It extends to the reflected charts by the signed distance to a face and the induced tangential map, or equivalently by the equivariant analytic normal slice at a vertex. The projected field is zero. A vertical invariant Killing field is a constant linear combination of the \(Z_i\), since the horizontal-angular component of the Killing equation is the invertible angular metric times the differential of its coefficient vector. Thus for some real constant vector \(b_f\)
\[
      D_f(G_H^t p)=e^{it b_f^\top\eta}D_f(p),\qquad
      D_f(\theta\cdot p)=e^{irw^\top\theta}D_f(p).
                                                        \tag{SP1}
\]
Both identities extend to every state. The determinant is essential. An arbitrary set of frequencies occurring *after* restriction to zero momenta need not contain all the roots of the total recurrence.

## 3. The first return and the constant shear

Work on a connected local patch over a principal orbit with canonical cotangent coordinates \((q,p,\xi,\eta)\), where \(q,p\) are the base pair and \(\xi\) are the two angular positions. The torus acts by translating \(\xi\). Let \(L\) be a common reflected unit period. Under the time-\(L\) map of \(K=\sqrt{2H}\), every initial condition in this patch at \(\eta=0\) returns to the same \((q,p)\). Indeed horizontal geodesics project to the reflected geodesics in signed slices, with the same covectors on return. The angle can change by a function of \((q,p)\). There is no difficulty at intermediate wall crossings because the total flow is analytic there. The return is equivariant and preserves \(\eta\).

In this patch write \(D_f=e^{irw^\top\xi}d_f(q,p,\eta)\). The analytic function \(d_f\) has some finite generic order \(h_f\ge0\) in \(\eta\), since a nonempty open cotangent patch cannot lie in its zero locus. Substituting \(\eta=\epsilon e\) with generic real \(e\), its leading coefficient is nonzero at generic \((q,p)\). By (SP1) the factor resulting from the flow is \(e^{iL b_f^\top\eta/K}=1+O(\epsilon)\). The return angle at zero therefore satisfies \(e^{irw^\top\Delta\xi}=1\). The two independent weights make the shift finite torsion. After replacing \(L\) by one common integer multiple \(T\), the time-\(T\) return is the identity at \(\eta=0\) on the patch.

Here is the needed symplectic fact. A torus-equivariant symplectic map preserving \(\eta\) can be written
\[
         (y,\xi,\eta)\ \longmapsto\
           (Y(y,\eta),\xi+\Theta(y,\eta),\eta),\qquad y=(q,p).
\]
Normalize a local lift of the angle to zero at zero momentum. If \(Y(y,0)=y\) and \(\Theta=O(|\eta|^k)\) for \(k\ge1\), then \(Y-y=O(|\eta|^{k+1})\). Indeed the mixed \(dy\,d\eta\) block of symplecticity pairs \(Y_y\) and \(Y_\eta\) by the base symplectic matrix and equals, up to sign, \(\Theta_y\). Since \(Y_y\) is invertible, \(Y_\eta=O(|\eta|^k)\). Integration gives the assertion. Also \(\Theta_\eta(y,0)\) is symmetric by the \(d\eta\,d\eta\) block when \(k\ge1\).

Apply this with \(k=1\). The change in \(d_f\) under the return is \(O(\epsilon^{h_f+2})\) since \(Y-y=O(\epsilon^2)\). Dividing (SP1) by its generic leading term and equating the first-order phase gives
\[
          rw^\top \Theta_\eta(y,0)=
                          T b_f^\top/K(y,0).
\]
Therefore \(\Theta_\eta(y,0)=T A/K(y,0)\) for a constant symmetric matrix \(A\), by two independent weights. For every single-weight expression one has \(b_f=r A w\), including those whose determinant vanishes along the full zero-momentum locus.

## 4. Exact correction and positivity

Set \(H_*=H-\eta^\top A\eta/2\) and locally \(K_*=\sqrt{2H_*}\). These Hamiltonians commute with each other and the angular momenta. The \(H_*\)-flow, which is globally defined for all real times, is the \(H\)-flow followed by angular translation through \(-t A\eta\). Consequently all the determinants \(D_f\) are exactly invariant under both \(H_*\) and \(K_*\). The time-\(T\) flow of \(K_*\) agrees with that of \(K\) at \(\eta=0\), and subtracts the angular shear to first order since \(K/K_*=1+O(|\eta|^2)\). In its local return notation, \(\Theta=O(|\eta|^2)\). Inductively, if \(\Theta=O(|\eta|^k)\), symplecticity gives \(Y-y=O(|\eta|^{k+1})\). The determinant equality gives
\[
           e^{ir w^\top\Theta}=1+O(\epsilon^{k+1})
\]
on each generic ray \(\eta=\epsilon e\) exactly as above. The independent weights kill the degree \(k\) term. Analyticity gives an identity return on an open cotangent patch. This reasoning also proves uniqueness if another constant correction has a periodic flow. Use a common return time for the two corrected flows over the reflected meridians, or observe that periodicity on an open set forces the trace of a weight recurrence after correction to be a constant integral multiple of \(\sqrt{2H_*}\). A linear form equal on an open patch to a multiple of a positive-definite norm must vanish.

For each \(f\) the corrected geodesic signal uses the original frequencies minus \(w^\top A\eta\). In the open patch of periodicity choose a smaller generic simple-frequency patch. The normalized frequencies are continuous and integral multiples of \(2\pi/T\) there, hence a fixed finite list. The monic recurrence coefficients of the \(H_*\)-signal are the elementary symmetric functions of the shifted derivative roots. They are analytic fiber polynomials by RN and the shift formula. The sum of the squared corrected frequencies thus satisfies, by analytic continuation on the whole cotangent bundle,
\[
             \sum_j(\omega_j-w^\top A\eta)^2
                           =c_f(2H-\eta^\top A\eta),
          \qquad c_f=(2\pi/T)^2\sum_{j\in J_f} j^2 .
\]
The left side at an exceptional real state means the power sum of the *specialized total recurrence*. Its roots are still real frequencies by continuity of polynomial roots. At least one \(c_f>0\), by taking an invariant nonconstant expression and a meridian-independent open set of directions on which its derivative does not vanish. Hence \(H_*\ge0\).

If \(H_*(p)=0\), all corrected recurrence roots at \(p\) vanish. The corrected signal of every weight expression is then a polynomial in time by its specialized recurrence, and bounded since it is an angular translate of an original geodesic signal. It is constant. Hence the projected \(H_*\)-trajectory belongs to a single fiber of all expression evaluations. To conclude that it is stationary even over a singular fiber, use the following simpler argument. Wherever \(2H_*>0\), the flow of \(K_*\) is analytic. This positive set is connected. At a fixed base point its complement is a linear kernel of codimension at least two, since the correction has rank at most two and \(g^{-1}\) is positive definite of rank four. A local positive covector section exists near each point, and any two positive covectors in a fiber can be joined in that fiber. These sections give path connectedness. The time-\(T\) identity therefore extends throughout the positive set.

A kernel covector \(p_0\ne0\) would yield arbitrarily large angular momentum on this periodic energy shell by adding multiples of \(p_0\) to a fixed unit positive covector over the same point. The next section excludes this possibility without assuming the corrected tensor elliptic beforehand.

## 5. Kernel covectors cannot persist

Fix a kernel covector \(p_0\ne0\) at \(x\) and take any \(g\)-unit initial covector \(p\) annihilating the torus orbit. Then \(2H_*(p+\lambda p_0)=1\) for every real \(\lambda\). Every weight signal under \(H_*\) with these initial data has frequencies in a fixed finite set, independent of \(\lambda\). Indeed on \(H_*>0\) the recurrence polynomial of Section 4 divided by the corresponding powers of \(K_*\) is analytic, constant on the initial periodicity patch, and hence constant throughout the connected positive set. Every such signal is bounded uniformly in \(\lambda\) by the supremum norm of that expression. All its time derivatives at zero are therefore bounded uniformly, by extracting the finitely many Fourier coefficients over a common period. The derivatives are polynomials in \(\lambda\) by the cotangent Hamiltonian equations, so each is constant. Consequently the entire signals coincide for every \(\lambda\).

One can choose \(p\) and a positive time so that the original horizontal geodesic reaches a point of full expression rank where \(g_*^{-1}\) is positive definite. In fact both conditions hold on a dense open invariant subset. Full rank is dense by analyticity and torus stability of the whole algebra. Nondegeneracy is dense because at the fixed points the correction vanishes. Take a minimizing \(g\)-segment from the compact orbit through \(x\) to the orbit through a point in the intersection. It is normal to both, and after a torus translation starts at \(x\). It is also a corrected trajectory because all angular momenta vanish along it.

At its endpoint \(y\) choose a rank-four expression tuple, still a coordinate chart on a short time interval there. The equality of all signals just proved implies that for small \(\lambda\) the projected trajectories agree on this interval by continuity and local injectivity. Their velocities agree there as well. The corrected cometric is invertible there, so their cotangent states agree. Flow uniqueness forces \(p+\lambda p_0=p\), a contradiction. This proves positive definiteness and completes SP. \(\square\)

The proof uses no assertion about the absence of singular evaluation fibers. It only uses a regular target reached by one horizontal geodesic from each orbit. It also avoids specializing a least recurrence to a smaller least recurrence before the determinant test.

## 6. Every corrected fixed two-sphere is round

**Theorem SPA.** In the case \(S^4\) of SP rescale to common prime length \(2\pi\) for \(g_*\). The two-dimensional fixed submanifold of either coordinate circle of the effective torus is a round totally geodesic sphere of radius one in \(g_*\). Its two poles are the same total fixed points as those of the original torus. The scalar angular Jacobi length of the corrected sphere along every meridian of that two-sphere is exactly \(\sin s\), with \(s\) arclength from a pole.

**Periods and coordinates.** The common prime length exists by [Radeschi and Wilking, Theorem A](https://www.uni-muenster.de/imperia/md/content/theoretische_mathematik/diffgeo/rmwb2017.pdf#page=3). The reflected sphere is periodic by hypothesis and all its prime geodesics have a common length by [Gromoll and Grove, stated here on p. 3](https://www.numdam.org/item/10.5802/aif.3247.pdf#page=3). The reflected pole construction [FL §6](../dcet21/rf_final.md) applies also in the periodic case. Indeed the product of the two mirror reflections acts by \(-I\) at its two fixed poles. A mirror circle passes through both of them. At half the common prime period every meridian from a pole reaches the opposite pole, by the half-turn symmetry, connectedness of initial directions and the mirror example. Earlier visits to either pole would give a shorter period by the same half-turn. The minimizing segment between poles is such a meridian, so all meridians minimize up to the opposite pole. Their horizontal total lifts reach the opposite fixed point and return to the starting state at the full reflected period, by the simultaneous rotation through \(\pi\) in both tangent planes. No earlier return is possible since every total return to this fixed point projects to the same reflected pole. Thus the prime periods agree. The polar regularity and the linear direction transfer of [AST](../dcet21/audit_spherical.md) hold for the corrected metric because its horizontal geodesics and orbit metric are unchanged.

Each fixed two-sphere is totally geodesic, being a component of the fixed locus of an isometry group. In a meridian gauge its corrected metric is \(ds^2+a(s)^2d\phi^2\), with the remaining primitive rotation acting on \(\phi\), \(0\le s\le\pi\), \(a>0\) in the interior. At the two ends the signed Jacobi length has leading slope \(1,-1\), respectively. Its squared value is rational in \(u=e^{is}\). Indeed in the total polar parametrization the corrected angular metric is the inverse of the rational angular cometric obtained from the expressions and their gradient products, subtracting the constant momentum correction in SP. This holds generically in directions. To restrict to a fixed sphere, take a generic real analytic arc in the unit direction sphere approaching this real direction in rational coordinates, divide the rational numerator and denominator by their common minimal vanishing power in the arc parameter, and let the parameter tend to zero. On a nonempty real \(s\)-interval the result agrees by continuity with \(a(s)^2\), and hence everywhere meromorphically. Equivalently one can use a rational local parametrization of the arc and smoothness of the angular metric.

**The width of an orbit.** Each critical point of \(a\) in the interior gives a parallel geodesic of prime length \(2\pi a\), hence has value one. Analyticity and the endpoints imply a unique maximum and strict monotonicity on each side. Write \(s_-(r),s_+(r)\) for the inverse branches of \(a=r\), \(0<r<1\). A unit geodesic of angular momentum \(l\in(0,1)\) has radial oscillation period
\[
    2\int_l^1\frac{r(s_-'(r)-s_+'(r))}{\sqrt{r^2-l^2}}\,dr .
\]
It divides \(2\pi\) into an integral number of oscillations and varies continuously. As \(l\to0\) it tends to \(2\pi\), using bounded slopes of the inverse branches near zero and their integrability near one. Thus the half-oscillation integral equals \(\pi\). For \(a_0\in(0,1)\) multiply that identity by \(l/\sqrt{l^2-a_0^2}\) and integrate \(l\) from \(a_0\) to one. The inner integral is \(\pi/2\) after exchange of the nonnegative integrals. This gives
\[
      \int_{a_0}^1 r(s_-'(r)-s_+'(r))\,dr
                             =2\sqrt{1-a_0^2}.
\]
Differentiate and integrate back using \(s_+(1)=s_-(1)\) to obtain \(s_+(r)-s_-(r)=\pi-2\arcsin r\).

**Rationality forces the round profile.** Write \(P(u)=a(s)^2\), a nonconstant rational function. Near the first pole put \(b=e^{2i\arcsin a(s)}\), so
\[
           b+b^{-1}=2-4P(u),\qquad P(-u/b)=P(u).
\]
If the quadratic relation is irreducible over \(\mathbb C(u)\), conjugation also gives \(P(-ub)=P(u)\). Now the substitution \((u,b)\mapsto(-ub,b)\) preserves the irreducible curve in its rational domain, by the two identities. Its iterates yield infinitely many distinct elements \((-b)^j u\) in a finite generic fiber of \(P\), impossible since \(b\) is nonconstant. Therefore \(b\) is rational. The identity for \(P\) makes \(R(u)=-u/b\) a Möbius map by multiplicativity of rational degrees. It is an involution, since applying the opposite-branch formula twice near the two endpoints interchanges them. More explicitly, for \(u'=R(u)\) the values \(b(u')\) must be \(b(u)\) or \(1/b(u)\). The first alternative gives the same infinite-iteration contradiction. Hence \(R^2=1\). Also \(R(1)=-1\), \(R(-1)=1\) and \(R'(1)=1\) by the pole slope. The only such Möbius map is \(-1/u\), as one sees by conjugating the two points to zero and infinity and specifying the derivative. Thus \(b=u^2\), giving \(P=\sin^2s\) and the claim. \(\square\)
