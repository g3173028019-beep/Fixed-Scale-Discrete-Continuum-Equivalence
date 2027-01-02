# Conormal reduction of nonlinear sign actions

Use the full phase setting of [QL](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/quantized.md), the center of [AX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md) and periods of [MO](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md). Suppose the ambiguity representation splits into rational sign lines. Bounded reached multiplicities suffice by [RX2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-AX.md). No assumption on the rank of the twist is needed. The leaf metrics here belong to individual quadratic integrals. They can differ from restrictions of the original metric.

## 1. The result

**Four-dimensional classification.** At full phase rank in dimension four, split signs leave only the flat, round two-sphere screw, and Berger three-sphere screw classes of [SB1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sign-blocks.md), up to the stated finite covers. The Berger class includes the round three-sphere. In particular nonsingular twist forces flatness in this setting. Bounded reached multiplicities suffice for the sign hypothesis. The one-time and mixed-time sharp placement conclusions for these models follow with the hypotheses of [the earlier quotient and placement check](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-signs.md). Section 21 gives the proof map and scope.

In arbitrary dimension the two-nonlinear case always has the global quotient and triangular coupling normal form of §§6–10, with \(d\ge5\) and singular twist. The same classification holds with any number of nonlinear directions if each projects to a line modulo the linear torus. Sections 2–5 and 13–14 give restrictions without that additional condition.

On the finite orientable cover of [SB2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sign-blocks.md) take all linear actions as global Killing momenta, and write the remaining \(k\) sign squares as
\[
           2K_i=B_i(x)[p,p]=J_i^2,\qquad J_i\ge0 .
\]
The \(B_i\) are analytic nonnegative contravariant tensors. Write \(D_i=\operatorname{im}B_i\) and \(r_i=\max\dim D_i\ge2\). Say \(j\preceq i\) if \(D_j\subset D_i\) at generic points, and put \(a_i=\#\{j:j\preceq i\}\). Only nonlinear indices count. Containment is tested by the maximum rank of \(B_i+B_j\).

**Theorem SC.** Through a generic point the regular \(D_i\)-leaf is compact. Its intrinsic cometric is \(B_i\) on leaf covectors. All unit geodesics close with a common period. Its compact universal cover admits an isometric torus of dimension at least \(r_i-a_i\).

If \(a_i=1\), the universal cover is a round two- or three-sphere. In particular, for pairwise incomparable distributions **every** nonlinear tensor has generic rank two or three and has round regular leaves through generic points. No constant tensor rank on the whole manifold is assumed.

The new source of rotations is a conormal bundle. A different nonlinear square root can be nonsmooth on the zero section yet act smoothly over generic points of this conormal. The resulting rotations can be invisible among the original linear actions.

## 2. No loss of rank on geodesics from the observation locus

Take a nonnegative central quadratic \(K=B_x[p,p]/2\) and a finite gradient tuple \(u\) of full position rank on an open dense set. Its Hamiltonian flow \(\Phi^t\) is complete by preservation of the original elliptic energy. By MO5, \(D=\operatorname{im}B\) is integrable on its maximal-rank set. For a single sign line the entries of \(u\) along \(\Phi^t\) are trigonometric polynomials with frequencies in a fixed finite list times \(\sqrt{2K}\). This follows from the angular expansion on the regular chart and analytic continuation of the annihilating equation, pairing the opposite roots. At \(K=0\) the state is fixed. For a positive sum of sign squares one can instead use the uniform bound \(C\sqrt{2K}\) on the frequencies by the invariant recurrence of MO5.

Fix \(x,p\) and \(\xi\in\ker B_x\). Each time jet at zero of
\[
                  u\big(\pi\Phi^t(x,p+b\xi)\big)
\]
is a polynomial in real \(b\). It is bounded independently of \(b\). Indeed \(K\) is unchanged, the signal is bounded on the whole time axis by compactness, each coefficient is bounded by time averaging, and the number and sizes of the frequencies are bounded. Hence the jet is constant. Analyticity gives independence of \(b\) for every real time.

If this trajectory passes through a position of full \(u\)-rank, local injectivity gives independence of the position itself for \(b\) near zero on a time interval. This equality continues to all times by analyticity. The differential of the flow transports the vertical copy of \(\ker B_x\) into the vertical copy of \(\ker B_{x_t}\). Verticality follows by position differentiation, and kernel membership by differentiating the velocity \(B_{x_t}p_t\). Starting at the other endpoint and running backwards gives the reverse inclusion because the same trajectory still sees a point of full rank. Thus
\[
            d\Phi^t\big(0,\ker B_x\big)=(0,\ker B_{x_t}).
                                                               \tag{SC1}
\]

Take \(x\) of maximal tensor rank and full observation rank. Every projected \(K\)-trajectory from \(x\) stays in the maximal-rank set by (SC1). There it is an intrinsic geodesic for the positive leaf cometric determined by \(B\). In foliated coordinates only leaf momenta occur in \(K\), proving this for every extension of an initial leaf covector. The exponential at this one point is defined on the entire leaf tangent space. Hopf–Rinow proves completeness of the whole connected regular leaf. For \(K_i\) the common period of \(J_i\) from MO6 bounds the diameter by half that period. The universal cover is compact as well. At a lifted basepoint the endpoint after a common period is independent of the initial unit direction by connectedness of the unit sphere and discreteness of the deck orbit. Reversal makes the deck element its own inverse. Doubling the period works upstairs. In particular the original leaf has finite fundamental group and is embedded, being an injectively immersed compact leaf.


## 3. The conormal supplies a large torus

Fix \(i\) and abbreviate \(K=K_i,\ r=r_i,\ a=a_i\). Over the open maximal-rank part of \(D_i\), the equation \(K=0\) cuts out its conormal bundle \(F\), a coisotropic submanifold of codimension \(r\). In foliated coordinates \((q,z;p_q,p_z)\) it is \(p_q=0\). Its characteristic leaves have \(z,p_z\) locally fixed, and project locally diffeomorphically to the original \(q\)-leaves. The characteristic leaf \(C\) through a conormal over a good \(x\) as in §2 is a compact finite cover of the original leaf. Indeed \(p_z\) is transported by the dual transverse holonomy along paths. The resulting orbit is finite since the fundamental group is finite, and the transport is the flat coordinate description just given.

Keep all linear momenta and the \(J_j\) with \(j\npreceq i\). They generate a torus \(T\) of dimension \(d-a\) on the open set \(U\) where the latter are positive. Commutation and completeness follow from the center and elliptic energy conservation. The common individual periods hold by MO6 and SB2. The action has discrete kernel on every open component by independence on the dense regular patches. Over a dense open set of maximal-rank positions, \(F\cap U\) is open dense in the conormal fiber. Indeed, vanishing of a quadratic on the entire annihilator of \(D_i\) is precisely the containment test. If \(w\in F\cap U\), its entire characteristic leaf stays in \(U\), since the other squares are constant along that leaf. For the latter assertion each commuting Hamiltonian preserves \(K=0\) locally, so its vector field is tangent to \(F\) there and its differential annihilates the characteristic directions.

Choose \(w\) generically in \(F\cap U\) with good basepoint so that the stabilizer has zero Lie algebra. To justify this extra condition, a positive-dimensional stabilizer contains a circle in the countable lattice list. If a circle fixed an open part of \(F\), its differential would fix the tangent of this coisotropic pointwise. A symplectic linear map fixing a coisotropic pointwise differs from the identity by a map into its symplectic orthogonal, and that difference squares to zero. For a compact group such a unipotent map is the identity. An invariant auxiliary Riemannian metric now makes the circle act trivially on an open set, contradicting independence. Baire's theorem gives the claimed choice on every open piece.

The orbit tangent at \(w\) is isotropic and contained in \(T_wF\). Its image in the symplectic quotient by the characteristic plane has dimension at most \(d-r\). Thus at least \(r-a\) independent generators are tangent to \(C\) at \(w\). They are tangent along all of \(C\). Indeed the local flows preserve the characteristic foliation because they preserve \(F\) and the symplectic form. Their transverse components in a foliated chart are constant along plaques, so vanishing propagates along a leaf. Compactness of \(C\) integrates these fields for all times. The identity component of the setwise stabilizer of \(C\) in \(T\) is a compact torus, effective up to a finite kernel on \(C\) by the choice of \(w\).

This torus acts isometrically for the intrinsic metric. At \(F\) the Hessian of \(K\) on the normal quotient is precisely \(B_i\) in the \(p_q\) variables, and the symplectic pairing identifies that quotient with \(T^*C\). Both the Hessian and the pairing are preserved. Passing to the compact universal cover preserves the infinitesimal action and compactness of its connected lift, up to a finite period multiplier. This proves the torus assertion of SC.


## 4. Roundness when only one nonlinear root disappears

Suppose \(a=1\). The compact simply connected \(r\)-dimensional universal leaf cover has an effective isometric torus of dimension at least \(r-1\). Transitivity would give a torus quotient by a closed subgroup, impossible for this simply connected positive-dimensional manifold. Hence the action has cohomogeneity one. The slice argument of SB3 gives an interval with one primitive circle collapsing at each end, since a circle orbit space contradicts simple connectivity. The fundamental group is the principal torus lattice modulo the two collapsing vectors, by attaching the two disk tubes. Thus \(r=2\) or \(3\), and in dimension three the two vectors form a lattice basis.

We verify the Laurent input for applying SB3–SB4 to this intrinsic cometric, including gradient pairings after the new torus translations. A translate of \(u|_C\) is the restriction of \(u\circ\pi\circ g\) on \(U\) for \(g\) in the stabilizer torus. On the universal leaf cover use the lifted group, so the same restrictions suffice. Form all products, linear combinations, conjugates and operations
\[
                              (f,h)\longmapsto\{f,X_Kh\}
\]
on \(U\). On \(C\) the last operation restricts to the intrinsic gradient pairing. Indeed \(dK=0\) there, and the characteristic Hessian calculation of §3 gives this bracket even for functions depending on momenta. On regular full phase patches these functions retain finite angular support. The translations are constant angle shifts on each sign sector, and Poisson differentiation in action-angle coordinates introduces no new exponents beyond the sums in the products. Consequently every fixed expression has a finite frequency list along the normalized \(K\)-motion, in fixed integral units. Analyticity extends the recurrence to all of \(U\cap\{K>0\}\), using the finitely many regular character choices.

To pass this statement to \(C\), start at \((q,z;0,p_z)\) and insert \(p_q=\epsilon v\) with \(v\) unit for the leaf cometric. Run the \(K\)-flow at time \(t/\epsilon\). The position solves the intrinsic unit equations, \(p_q\) stays of order \(\epsilon\) on any small time interval, and \(p_z\) changes by \(O(\epsilon)\) in a single foliated chart by the Hamilton equations. The limit is the characteristic lift of the intrinsic unit geodesic. The finite Laurent space with the indicated frequency list is closed on a time interval, so restriction of every expression is Laurent there, hence on the whole geodesic by analyticity. Finally the translates span finite-dimensional spaces. A function with a fixed finite list on every unit geodesic is determined by its finite jet at one point by the exponential map and the constant-coefficient recurrence. Isometries preserve that list.

The restricted tuple has full differential rank somewhere. Thus the invariant field and angular-pole proof of [SB3–SB4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sign-blocks.md) applies with the entire intrinsic angular cometric \(P\) and no constant correction. Some nonconstant invariant function exists by averaging polynomials of the tuple over orbits with distinct compact images. On the meridian, the Laurent field of invariants is \(\mathbb C(\cos(qx))\), since \(u_0\) and \((u_0')^2\) for a nonconstant invariant \(u_0\) force the branch maps of the Laurent variable to be rotations or inversions. Gradient pairings of independent pure torus weights put all entries of \(P\) in that field. Along nearby unit geodesics \(z=\cos(qx)\) is rational in the time Laurent variable, and is Laurent because a nonconstant polynomial in \(z\) is Laurent. The equation \(\dot z^2=q^2(1-z^2)(1-\eta^\mathsf TP(z)\eta)\) excludes every finite pole on the right. The two extreme Laurent orders exclude degree greater than two and force the constant part of \(P\) at infinity to vanish by varying small \(\eta\). Matching the two primitive collapses gives
\[
 P(x)=\beta^2\left(\frac{v_0v_0^\mathsf T}{\sin^2(\beta x)}
            +\frac{v_Lv_L^\mathsf T}{\cos^2(\beta x)}\right),
                 \qquad \beta=\frac{\pi}{2L}.
\]
For one circle this is the round two-sphere, and for two independent circles it is the round three-sphere in the two coordinate rotations. This proves SC. This step has no need of a Laplacian spectral assumption on the intrinsic leaves.


## 5. The saturation obstruction

Let \(V\) denote the tangent to the \(d-k\) dimensional torus \(T_0\) of global linear actions. Call the generic dimension of \((D_i+V)/V\) the horizontal rank \(h_i\). It is positive. Otherwise \(D_i\) is tangent to the torus orbits on the principal part. A torus-invariant tensor tangent to those orbits there has only angular momentum entries. At each fixed orbit its positive-speed unit geodesics are linear torus translations. With rank at least two these velocities cannot all have a fixed period.

**Theorem ST.** If \(h_i=k\), then \(D_i\) has constant rank everywhere, every \(D_j\) is contained in \(D_i\), and the base is finitely covered by a product of a compact simply connected intrinsic \(D_i\)-leaf and a torus. The assertion about the product is smooth. The original metric can contain angular couplings.

Take a good compact leaf \(Y\) of §2 through a point where \(D_i+V=TX\). The infinitesimal linear actions preserve the regular foliation. As in §3 their transverse values along \(Y\) are transported by the flat transverse connection. Thus they span the normal quotient everywhere on \(Y\), and the kernel in the Lie algebra of \(T_0\) is fixed. It follows that \(T_0Y\) is open. It is also compact and therefore all of \(X\). This proves constant rank. The stabilizer of \(Y\) is a closed subgroup \(A\le T_0\) with the indicated infinitesimal kernel. Any translate of \(Y\) intersecting \(Y\) equals it. Choose a complementary rational subtorus \(T_1\), so \(T_0=T_1 A\) with finite intersection. The action map \(T_1\times Y\to X\) is a surjective local diffeomorphism and hence a finite covering. Replacing \(Y\) by its finite universal cover is allowed.

The quotient \(\pi_0:X\to T_0/A\) by the leaves is a submersion onto a torus. Each \(B_j\) descends as a contravariant tensor. Indeed on the conormal the function \(K_j\) is constant along characteristic leaves, as proved in §3. Fibers are connected, and conormal transport here is just pullback of a fixed quotient covector. The descended tensor is translation invariant. If it were nonzero, some constant one-form on the quotient would have strictly positive constant square. Pull back to a compact simply connected cover of a generic \(D_j\)-leaf. The resulting closed form is exact and has strictly positive norm in its intrinsic cometric, impossible at an extremum of a primitive. Thus the descended tensor vanishes, proving \(D_j\subset D_i\) by positivity.

In the two-nonlinear case any incomparable pair therefore has \(h_1=h_2=1\). In the comparable case a dominating member has \(h_i=2\), because all the \(D_j\) together with \(V\) span by ellipticity of the radial quadratic. The remaining problem then lives on a compact simply connected manifold all of whose intrinsic geodesics are closed, with an isometric torus of cohomogeneity two. The other nonlinear tensor restricts to a commuting nonnegative quadratic there.


## 6. The case of one horizontal direction per tensor

Assume \(h_i=1\) for every \(i\). Their projected lines span the \(k\)-dimensional quotient tangent by ellipticity, so are independent. In particular the distributions are incomparable, and SC applies to every one. Here we obtain a simultaneous local normal form. Use angular coordinates \(\theta\) on \(T_0\), with momentum \(\eta\).

**Theorem SP.** Near a generic point there are meridian coordinates \(x_1,\ldots,x_k\) in which
\[
\begin{split}
  2K_i&=p_i^2+\eta^\mathsf TP_i(x_i)\eta,\\
  P_i(x_i)&=\beta_i^2\left(
      \frac{v_iv_i^\mathsf T}{\sin^2(\beta_i x_i)}
       +\frac{w_iw_i^\mathsf T}{\cos^2(\beta_i x_i)}\right),\\
  2H&=\sum_i c_i p_i^2+\eta^\mathsf TG(x)\eta,\qquad
  G=A+\sum_i c_iP_i(x_i),\qquad c_i>0 .
\end{split}                                                     \tag{SP1}
\]
Here \(v_i,w_i\) belong to the angular lattice in radian units. They agree up to sign for a round two-sphere and are independent for a round three-sphere. The different pairs need not occupy disjoint subspaces. In these coordinates the original Riemannian volume density is a constant multiple of
\[
                  \prod_i\sin(2\beta_i x_i)
\]
on the positive meridian box \(0<2\beta_i x_i<\pi\). The volume assertion uses the finite spectral hypothesis of QL.

To prove the local expression, first split \(B_i\) into \(Y_i^2\) plus a vertical tensor \(P_i\), by lifting its projected unit line orthogonally for the leaf metric. This is the ordinary Schur decomposition with horizontal rank one, with a local sign choice. It is torus invariant. The lifted fields and the torus directions span. In the bracket of \(K_i,K_j\) the term from the two squares is a constant multiple of \(p(Y_i)p(Y_j)p([Y_i,Y_j])\). The other terms are proportional to \(p(Y_i)Y_i(P_j)[\eta,\eta]\) or \(p(Y_j)Y_j(P_i)[\eta,\eta]\). Comparing the independent momentum variables shows
\[
             [Y_i,Y_j]=0,\qquad Y_i(P_j)=Y_j(P_i)=0
                         \quad(i\ne j).
\]
Thus simultaneous local coordinates with \(Y_i=\partial_{x_i}\) exist. The splitting of \(H\) follows from the distinct singleton sign characters of the nonlinear coordinates and invariance of its action matrix. Testing on momenta annihilating the torus gives positive \(c_i\).

The subtorus of \(T_0\) preserving a given good \(D_i\)-leaf has dimension \(r_i-1\) at a generic starting point. This follows from the same projectable-field argument as in ST, now applied just to the kernel of the transverse evaluation. It acts with discrete generic stabilizer since the ambient torus is effective with free principal orbits. Its lift therefore supplies a cohomogeneity-one torus on the universal leaf cover. The proof of §4 applies to this torus as well, directly using the ambient linear action. The signed arclength \(x_i\) is its meridian coordinate up to translation. A primitive collapsed circle upstairs maps to a lattice vector downstairs. The resulting \(P_i\) gives (SP1), first on one meridian and hence throughout the chart by independence of the other variables.

For the last step one can fix all other \(x_j\) while varying \(x_i\). This gives the meridian with the same \(P_i(x_i)\) already identified from the original chart along that single line. Each gradient expression on the chart is Laurent in \(e^{\mathrm i\omega_i x_i}\) and the angular variables, for suitable fixed \(\omega_i\) with \(2\beta_i/\omega_i\) integral. Indeed the meridian lines are projected unit \(K_i\)-trajectories at \(\eta=0\), and each torus direction is a rational angular action. The separate lists of frequencies are uniformly finite and interpolation gives the joint Laurent expansion. One may take a common finite period multiple on the lifted round meridians. The proof of the volume assertion follows.


## 7. A determinant obstruction from complex ramification

Put \(z_i=\cos(2\beta_i x_i)\) and
\[
                 R(z)=\det G(x)\prod_i(1-z_i^2).
\]
Each pole in \(z_i\) has rank one, hence \(R\) is a polynomial of degree at most two separately in each \(z_i\). It is positive on the open box and on each relative open face of codimension one. To see the global assertion, continue the meridian chart by the original exponential map on the horizontal tangent plane at one starting point. Straight meridian lines are original geodesics by (SP1). The Gram matrix \(W\) of the torus Killing fields along this analytic map satisfies \(GW=1\) wherever no polar denominator vanishes, by clearing denominators and analytic continuation. Hence \(G\) is positive definite there, with eigenvalues bounded away from zero by compactness of \(X\). At an isolated meridian wall one eigenvalue grows at the inverse-square rate from the nonzero pole while all others stay bounded below, proving the face assertion.

**Claim.** \(R\) is constant. This is a several-variable substitute for the interval spectral asymptotics of SB5. It uses the gradient algebra, so no spectral separation or arithmetic assumption on the different \(c_i\) is needed.

Work in the field \(L\) of rational functions on the complex meridian and angular torus, in variables \(s_i=e^{\mathrm i\omega_i x_i}\) and \(y_j=e^{\mathrm i\theta_j}\). Let \(F\) be the subfield generated by the gradient expressions. The extension \(L/F\) is finite by full differential rank and the Laurent expansion in §6. The bilinear gradient pairing for the cometric \(C=\operatorname{diag}(c_1,\ldots,c_k,G)\) preserves \(F\). Every member of the generating algebra is killed by a nonzero polynomial in the original scalar Laplacian, as a rational identity by restriction to the chart.

Suppose \(R\) is nonconstant. Pick an irreducible nonunit Laurent factor \(P(s)\) of \(R(z(s))\). There are no factors on polar walls by positivity on the open faces. Its multiplicity \(m\) is one or two. Indeed in the \(z\)-variables the separate degree bound gives this, and the change to \(s\) is unramified away from those walls. Throughout this argument we work at a generic complex point of \(P=0\), avoiding all other divisors.

**The normal is nonisotropic.** Write \(D_i=s_i\partial_{s_i}\). If \(P\) divided \(\sum_i b_i(D_iP)^2\) for \(b_i=c_i\omega_i^2>0\), use logarithmic coordinates and the vector \(v=(b_iD_iP)_i\). On the smooth part of \(P=0\) it would be tangent, and its derivative along itself would be proportional to itself by differentiating the divisibility identity. Hence a segment of the logarithmic straight line of direction \(v\) would be contained in the hypersurface. Substitution in the Laurent polynomial forces \((u-u')\cdot v=0\) for two distinct exponents in its support, by independence of distinct exponentials. One fixed pair works throughout the irreducible hypersurface, by finiteness of the possibilities. Thus \(P\) divides \(\sum_i (u_i-u'_i)b_iD_iP\). This derivative is a constant multiple of \(P\), possibly zero, since its Newton polytope lies in that of \(P\) and Newton polytopes add under multiplication. Comparing the coefficients at \(u,u'\) gives \(\sum_i b_i(u_i-u'_i)^2=0\), impossible. This proves \(C[dP,dP]\ne0\) generically on the divisor.

**The value group is even.** For a rational function \(f=P^l f_0\) with \(f_0\) a unit at the divisor, the coefficient at order \(l-2\) of the positive Laplacian is
\[
                     -l(l-1-m/2) C[dP,dP]\,f_0\bmod P .
\]
Indeed the Riemannian density has logarithmic derivative \(-(m/2)dP/P\) plus a regular term, and the entries of \(C\) are regular here. For any odd integer \(l\) this coefficient is nonzero since \(m=1\) or \(2\). Iteration would give strictly decreasing odd orders forever, contradicting a polynomial annihilator. Every nonzero member of the gradient algebra therefore has even order, and so does every quotient. The restriction of the divisorial valuation of \(L\) to \(F\) has ramification index \(e\ge2\).


**Ramification forces an isometric reflection.** Choose \(r\in F\) of order \(e\) and \(d-1\) elements \(f_j\in F\) of order zero with algebraically independent residues. Such a choice exists since \(L/F\) is finite, so the residue fields are algebraic over one another. Near a generic smooth point the \(f_j\) give tangential coordinates \(f\), and \(t=r^{1/e}\) is a local analytic defining function after choosing a root of the unit. The branch change
\[
                            (t,f)\mapsto(\zeta t,f)
\]
for an \(e\)-th root of unity fixes every element of \(F\) as a meromorphic germ. Here are details to avoid assuming the original field extension is normal. A nonzero element of \(F\) with order \(ne\) can be divided by \(r^n\). Its residue is algebraic and separable over \(\mathbb C(f)\). In the \(t,f\) coordinates this residue, viewed as a function of \(f\) only, can be approximated to arbitrarily high \(t\)-order by elements of \(F\). Start with the divided function and iterate Newton's method on its residue minimal polynomial over \(\mathbb C(f)\). The derivative is a unit and the error order doubles. Thus subtraction of the first Laurent term can be performed modulo any prescribed higher order inside \(F\). Induction gives only powers of \(t^e\) in every expansion. For any finite list the branch assertion follows on a common generic neighborhood.

In particular the change fixes \(r,f_j\) and all their gradient pairings. Away from the divisor they form coordinates with cometric entries fixed by the change. Consequently the holomorphic cometric \(C\) is preserved, also on the divisor by continuity. The normal coefficient in \(t\) is nonzero, so \(\zeta^2=1\) and \(e=2\). The differential fixes the tangent hyperplane pointwise and negates its cometric normal. This last statement remains true with a degenerate angular matrix since the normal itself is nonisotropic.

Choose meridian coordinates given by flat normal distance \(\tau\) and tangential coordinates extended along its normal lines, keeping the angular coordinates unchanged. Write \(q\) for the combined tangential and angular coordinates. In these coordinates the reflection has the form \((-\tau+O(\tau^2),q+O(\tau^2))\). The normal-tangential entries of the cometric vanish on the divisor. Comparing the first-order tangential block in the cometric invariance identity therefore gives
\[
                     \partial_\tau C^{qq}=0\quad(\tau=0).
\]
In the flat meridian block this says that the hypersurface is totally geodesic, by differentiating the induced metric along parallel hypersurfaces. In the angular block it says that the normal derivative of \(G\) vanishes.

**The explicit poles forbid this reflection.** A totally geodesic complex hypersurface in the logarithmic meridian coordinates is locally an affine hyperplane \(a\cdot x=b\). The normal derivative identity becomes
\[
                 \sum_i a_i c_i^2 P_i'(x_i)=0
                                  \quad\text{on }a\cdot x=b.
\]
Each matrix function \(P_i'\) is nonconstant and has actual poles at the real meridian walls, with no nonreal poles. If three or more \(a_i\) are nonzero, eliminate one such coordinate and differentiate in two others. This forces the third derivative of the eliminated \(P_i\) to vanish identically, impossible. If exactly two are nonzero, the two one-variable meromorphic functions after affine substitution must have the same pole sets. Since each has infinitely many real poles, the substitution has real slope and intercept. The hyperplane then meets the real open meridian chambers, where \(R>0\), again impossible. If just one coefficient is nonzero, the corresponding \(P_i'\) must vanish. This is impossible for two independent endpoint vectors, and for coincident vectors it requires a real equator, again excluded by positivity.

This proves the claim. Substitution into \((\det G)^{-1/2}\) proves the volume assertion of SP.


## 8. Triangular classification of the allowed couplings

The constant determinant identity has a finite exact normal form. Put \(M=G|_{z=0}\) and form the \((d-k)\)-by-\(2k\) matrix \(U\) with the \(i\)-th pair of columns
\[
               \sqrt{2c_i}\,\beta_i M^{-1/2}[v_i\ \ w_i].
\]
Write \(B=1-U^\mathsf TU\). In each pair use the orthonormal sum and difference vectors, in either order, denoted \(u_i,\bar u_i\). The statement below uses that basis for \(B\).

**Theorem SM.** The determinant \(R\) is constant if and only if the pairs can be ordered and their two sum-difference coordinates named so that, in the order \(u_1,\ldots,u_k,\bar u_1,\ldots,\bar u_k\),
\[
                B=\begin{pmatrix}0&N^\mathsf T\\N&D\end{pmatrix},
                     \qquad N_{ij}=0\quad(i\ge j).
                                                               \tag{SM1}
\]
Here \(D\) is symmetric. This leaves the original conditions \(M>0\) and the specified lattice vectors in force.

Indeed in the original pair basis put \(Z=\bigoplus_i\operatorname{diag}(z_i,-z_i)\). Then
\[
 M^{-1/2}GM^{-1/2}=1+U Z(1-Z)^{-1}U^\mathsf T,
 \qquad R(z)/R(0)=\det(1-ZB).
\]
In the sum-difference basis \(Z\) interchanges each pair with coefficient \(z_i\). This immediately proves sufficiency of (SM1) by triangularity. For necessity assume the determinant is identically one. Use the symmetric matrix \(F=B(1-ZB)^{-1}\), as a matrix of functions of the independent \(z_i\). At every background \(Z\) the identity \(\det(1-\delta Z F)=1\) holds by taking the ratio at \(Z+\delta Z\) and \(Z\). Varying a single pair gives
\[
          F_{\alpha,\bar\alpha}=0,\qquad
          F_{\alpha,\alpha}F_{\bar\alpha,\bar\alpha}=0
\]
identically for each signed index \(\alpha\), with bar denoting its partner.

Draw a directed edge \(\alpha\to\gamma\) when \(F_{\bar\alpha,\gamma}\) is not identically zero. The graph has no loops. If \(\alpha\to\beta\to\gamma\) but there is no direct edge \(\alpha\to\gamma\), differentiate the missing entry in the variable of \(\beta\). Since \(dF=F\,dZ\,F\),
\[
 0=F_{\bar\alpha,\beta}F_{\bar\beta,\gamma}
                  +F_{\bar\alpha,\bar\beta}F_{\beta,\gamma}.
\]
Both terms are nonzero as functions. Therefore differentiation in this same variable shows that \(F_{\bar\alpha,\bar\alpha}\) and \(F_{\gamma,\gamma}\) are both nonconstant, because their derivatives are twice the corresponding products. In a shortest directed cycle of length at least two every consecutive two-edge path has its direct edge missing, also when the path returns to its start. Each vertex would occur both first and last in such paths, contradicting the vanishing product of its two diagonal entries. Hence the graph is acyclic.

Symmetry reverses the edges upon interchanging partners. Choose a source \(u_1\). Its partner is a sink. Remove the two, and repeat. The resulting order \(u_1,\ldots,u_k,\bar u_k,\ldots,\bar u_1\) is topological. Reading the edges at \(Z=0\) gives (SM1).

**Consequences for full phase rank.** The \(Uu_i\) are orthonormal, so \(d-k\ge k\). More sharply, the endpoint vectors cannot span the angular space. Indeed \(Bu_1=0\), hence \(U^\mathsf T Uu_1=u_1\) and
\[
                   A M^{-1/2}Uu_1=0
\]
since \(M^{-1/2} A M^{-1/2}=1-UU^\mathsf T\). The nonzero vector \(M^{-1/2}Uu_1\) pairs to zero with all endpoint vectors outside the first pair, and pairs with the first two in a fixed ratio \(1:\pm1\). If the endpoints spanned the angular space, these equations would make the vector a scalar multiple of a rational covector, by the lattice convention. This gives a rational radical of the original action matrix, contradicting density of the generic angular velocity. Consequently
\[
              d\ \ge\ 2k+1,\qquad \det A=0 .                    \tag{SM2}
\]
The bound is attained by the independent round two-sphere screw products with one translation in [SB10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sign-blocks.md). This dimension conclusion applies when *each* nonlinear tensor has horizontal rank one.


## 9. A global quotient and the joint spectrum

Let \(Z\) be the product of the round spheres from SP. Their radii are \(1/(2\beta_i)\) in dimension two and \(1/\beta_i\) in dimension three. Let \(T_Z\) be the product of axial or coordinate tori, and \(\varphi:T_Z\to T_0\) the homomorphism assigning the endpoint vectors in (SP1), using one vector for coincident endpoints. We show that
\[
             M_0=(Z\times T_0)/T_Z,\qquad
             a\cdot(y,t)=(ay,t\varphi(a)^{-1})
                                                               \tag{SQ1}
\]
is a smooth finite cover of the manifold with global linear actions. The action is free even if the homomorphism has a kernel. Conversely the same free quotient with positive cometric (SP1) and constant \(R\) gives the metric and spectral model below.

**Corners and the covering.** Let \(f(x)\) be the continued meridian from §7. On the closed box, at a corner where the indices \(I\) are at walls, let \(b_i\) denote the indicated collapsing vector. The \(b_i\) for \(i\in I\) are independent. Indeed the determinant identity has a nonzero coefficient of the product of all the inverse square distances at this corner. Multilinearity would make that coefficient zero for dependent rank-one summands. The Gram matrix \(W\) at the corner has kernel exactly their span. To see this, split that span from its orthogonal complement, use the diverging independent terms on the span and the bounded remaining terms. The complementary block of \(G\) has a positive lower bound by §7, so block inversion gives the assertion.

The angular field of \(b_i\) vanishes at \(f(x)\) whenever \(x_i\) is its wall. Along a single open wall the orbit directions and the other meridian derivatives fill a fixed subspace of codimension two for the isotropy circle. The derivative in the transverse meridian direction is orthogonal to that space. It has length \(c_i^{-1/2}\). At distance \(\delta\) in the \(x_i\) coordinate, the length squared of the angular field is \(\delta^2/c_i+O(\delta^4)\), by inversion of its single pole. Hence the circle acts on that normal plane with weight one. These assertions also follow from analytic continuation of the orthogonality and lengths of the meridian derivatives.

At any corner the two-plane generated by \(\partial_i f\) and its infinitesimal rotation has the same weight one by continuity from that wall. Each other collapsed circle fixes this plane pointwise, since it fixes \(\partial_i f\) and commutes with the rotation. The planes are therefore mutually orthogonal and orthogonal to all remaining orbit and meridian directions. The product of the indicated collapsed circles maps injectively to \(T_0\), by testing its action on the planes. Since the stabilizers on \(Z\) are precisely such products of circles, the action in (SQ1) is free.

On the principal box the map to the original manifold is \([a y(x),t]\mapsto t\varphi(a) f(x)\) for the standard real meridian \(y(x)\) in \(Z\). It extends at every wall and corner. In fact near a corner use local representatives for \(T_0\) modulo the collapsed circles, and polar disk coordinates in each collapsing plane. Varying just the collapsed meridians gives the original exponential of the sum of their signed tangent vectors, by the straight-line property in §7. Rotating those vectors by the corresponding circles gives precisely the ordinary Cartesian disk coordinates, up to constant radial rescaling and a possible sign choice. The exponential therefore gives a smooth extension with invertible differential by the orthogonal splitting above. This compact local diffeomorphism onto a connected manifold is a finite covering. The cometrics agree on the dense principal part, hence everywhere.

**Operators.** On the quotient use functions on \(Z\times T_0\) invariant under (SQ1). The normalized product volume pushes to the normalized original volume because of SP. The cometric is the projection of the sum of the sphere cometrics with coefficients \(c_i\) plus the angular quadratic \(A\) on \(T_0\). The latter may be singular or indefinite. The divergence form on the quotient therefore equals the restriction of the sum of the commuting sphere Laplacians and the constant torus operator, by equality of their quadratic forms on invariant smooth functions. Each individual projected sphere form likewise gives its own Laplacian in this common density.

Write \(n_i\) for the spherical degree, \(R_i\) for the corresponding radius and \(m\) for the integral character on \(T_0\). The weight on the sphere product is forced to be \(\varphi^*m\). Each allowed label occurs once over the complex numbers. For a two-sphere the axial weight \(u\) satisfies \(|u|\le n_i\). For a three-sphere the two weights \(u,v\) satisfy \(n_i-|u|-|v|\in2\mathbb N_0\). These multiplicities follow by counting homogeneous polynomials of the given weights and subtracting those two degrees lower. The original energy is
\[
              \sum_i c_i R_i^{-2}n_i(n_i+r_i-1)+m^\mathsf T A m .
                                                               \tag{SQ2}
\]
Whenever the cometric is positive, these quotient models have finite spectral words for every finite spectral tuple. Indeed invariant products have finite ordinary spherical and torus expansions. The classical geodesic motion is the commuting product of the great-circle motions and angular translations on the zero momentum level for (SQ1). On an open set of nonzero meridian momenta these angles act with full position rank. Absence of a rational radical in the action matrix gives a dense line for generic joint momenta. This describes the intrinsic phase dynamics. An actual observation must still detect the full phase rank for the hypotheses of QL.


## 10. Descending the labels

On the manifold \(X_1\) carrying the global linear actions, take the divergence operators \(L_i=-\operatorname{div}(B_i\,d)\) in the original density and the linear Killing generators. Their joint eigenspaces are at most one-dimensional over \(\mathbb C\). Indeed they pull back by (SQ1) to the projected individual sphere operators and the torus generators, since this identification holds on the principal chart. Their eigenvalues determine precisely the label in (SQ2). These operators preserve every eigenspace of the original Laplacian, by the same local identities. This argument works even if the covering in §9 is not normal.

For clarity, take the finite isometry quotient that represents the reached space in [SE §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/singular-entropy.md). Its group lifts to a finite group on a suitable choice of \(X_1\). Here are the details on this issue and the action on the operators. On the original analytic cover any quotient isometry sends a generic dense geodesic torus to a dense geodesic torus. On such a torus its map in phase angles is affine because it intertwines dense translations. Its linear part is rational in the carrier conventions allowing finite periods. The canonical one-form evaluated on angular generators gives the actions, so the lifted actions at the two ends are related by a rational linear map. To obtain a fixed matrix locally, take a common connected regular chart with nonvanishing nonlinear squares at both ends. Local action coordinates there can be chosen as positive square roots and signed linear momenta. The affine argument works on a full-measure dense-line set of that chart, as countably many proper frequency hyperplanes are discarded. One of the countably many rational matrix equations therefore holds on positive measure, and hence identically by analyticity.

A linear combination of the local actions with polynomial square in each cotangent fiber can involve either one nonlinear action alone or just the linear momenta. At a generic basepoint each nonlinear quadratic is irreducible over the reals by nonnegativity and rank at least two. They are pairwise nonproportional by the full momentum derivative. Their classes are independent modulo squares by unique factorization, so their square roots have independent sign changes over the real rational function field of the fiber. Squaring a combination gives the assertion by independence of the sign characters. Thus the isometry preserves the span of local linear fields and permutes the nonlinear squares up to positive constant factors. The same argument applies to changes from finite covering conventions. Continuation of Killing germs gives the invariance of the span on the universal cover. The kernel of the original deck action on that span, intersected with the orientation kernel, is normal under all lifts of quotient isometries. It has finite index by SB2. Its quotient gives a suitable \(X_1\) with a finite lifted isometry group.

Consequently the finite group acts on joint eigenrays by permutations with phases. It sends the characters \(m\) by lattice automorphisms and permutes the spherical degrees \(n_i\). To see the latter statement without any normalization ambiguity, the isometry carries the intrinsic cometric on a generic leaf to a constant multiple of the corresponding one. The two universal sphere covers have the same dimension and the radii scale by the inverse square root of that multiplier. Thus the normalized eigenvalues \(n_i(n_i+r_i-1)\) match. Each surviving orbit contributes one invariant ray. Opposite characters can be paired for a real basis.

In particular multiplication by a fixed finite spectral mark moves a label by a bounded amount up to this finite symmetry group. Indeed it does so upstairs on \(M_0\) by ordinary polynomial multiplication and the adjoint estimate for the lower spherical degree. The degree changes are bounded by the degrees of the multiplier, and the character displacement is one of its finitely many weights. A path of length \(N\) has only \(O((1+N)^d)\) possible endpoints uniformly in the starting label, by composing the finite symmetries and adding the transported steps. The finite-orbit grid of [QS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/quantized.md) therefore applies without an arithmetic collision assumption on (SQ2).

At bounded reached multiplicities this also gives the bounded visible-label condition of [Theorem V](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-quantized.md). Use as testing angles the great-circle angles and the torus angles of (SQ1). The degree-\(n_i\) harmonic has top spherical exponent \(n_i\) on a generic great circle as in SB9. In the zero momentum reduction the allowable great circles must be checked. For a fixed nonzero spherical degree and fixed weight the top coefficient is nonzero on the meridional great circle through the real section itself. On a two-sphere the weight harmonic restricts there to a constant times \(\sin^{|u|}t\) times a polynomial of exact degree \(n_i-|u|\) in \(\cos t\). On a three-sphere it is a constant times \(\sin^{|u|}t\cos^{|v|}t\) times a polynomial of exact degree \((n_i-|u|-|v|)/2\) in \(\cos(2t)\). These degrees follow by orthogonalizing the indicated powers in increasing degree, using the one-dimensional weight spaces and spherical polynomial decomposition. Thus the highest Laurent coefficient does not vanish. The simultaneous meridional circles meet the zero momentum condition at zero torus momentum. Perturb to generic parameters avoiding the countably many top-coefficient zeros. Every testing direction positive on the sphere components gives distinct top labels \((n,m)\) for the distinct joint eigenrays. The finite-dimensional invariant eigenspace has at most the group order times its dimension many possible such labels. The one-time selector and dimension conclusions follow under the remaining hypotheses of Theorem V.


## 11. Nested pairs with strict containment

Here \(k=2\), \(D_2\subsetneq D_1\) generically. By ST, \(D_1\) has constant rank, and \(D_2\) has horizontal rank one. The compact simply connected cover \(Y\) of a \(D_1\)-leaf carries the intrinsic cometric \(B_1\). The subtorus tangent to \(Y\) has dimension \(\dim Y-2\). By the product covering in ST we can first do computations on \(Y\) with the tangent torus and then add the remaining flat angles. The \(B_j\) are invariant under the translation of those angles because they commute with the original linear actions. In what follows angular matrices for the intrinsic system are written in the tangent torus variables \(\eta\).

Take \(p_x\) along the round \(D_2\)-meridian as in SP, and choose a second transverse coordinate temporarily denoted \(y\). Then
\[
                         2K_2=p_x^2+\eta^\mathsf TP(x)\eta
\]
with \(P\) of the form in (SP1). To justify that the coefficients do not change with \(y\), the tangent subtorus on the \(D_2\)-leaves is locally constant at generic points. Indeed its Lie algebra is the kernel of transverse evaluation as in ST, has fixed dimension on a small chart, and is rational by compactness of the leaves. The associated plane depends analytically on the basepoint, so a countable list of rational possibilities gives one plane by Baire and continuation. In this argument one starts on a chart of good points for §2. The same countability argument fixes the two lattice vectors and the radius up to meridian shifts. The latter radius is a discrete choice by the fixed common period. Equivalently use the Laurent identity for \(P\) on each meridian, with lattice vectors and radius fixed on an open patch by varying the initial first and second \(x\)-jets. For explicit control of the shift, the scalar trace of \(P\) on a meridian is strictly convex with a unique minimum between poles. Normalize its minimum to \(x=0\) temporarily. For fixed lattice vectors and radius its initial first derivative uniquely determines the shift in the pole interval, analytically by strict convexity and divergence to opposite infinities. The identity with that shift is closed locally for each of the countably many possibilities, so Baire gives one open patch as required. Translating \(x\) by a function of \(y\) does not change the form of \(K_2\).

Insert a general invariant quadratic in \((p_y,p_x,\eta)\) for \(2K_1\) and use \(\{K_1,K_2\}=0\). The coefficient of \(p_y^2\) is independent of \(x\). The coefficient linear in \(p_y\) must be a linear integral \(a p_x+b\cdot\eta\) of \(K_2\) at fixed \(y\). Comparison gives \(a,b\) independent of \(x\) and \(aP'=0\), hence \(a=0\). In the \(p_y\)-free terms the same calculation kills the \(p_x\eta\) terms, and the coefficient of \(p_x^2\) is independent of \(x\). The remaining angular matrix is this coefficient times \(P\) plus a matrix independent of \(x\). Take arclength in \(y\) and remove the \(p_y\eta\) cross term by a torus shift depending on \(y\). Thus
\[
                 2K_1=p_y^2+b(y)\,2K_2+\eta^\mathsf TV(y)\eta,
             \qquad b(y)>0.                                    \tag{SN1}
\]
Here \(V\) is a matrix, with no relation to the earlier vertical distribution notation.

All original gradient expressions restrict to Laurent polynomials in the two meridian angular variables and torus variables. Indeed \(x\)-lines at a fixed \(y\) are unit \(K_2\)-trajectories, \(y\)-lines at fixed \(x\) are unit \(K_1\)-trajectories, and the angular flows are linear. The same holds for \(\Gamma_{B_1}\) applied to original gradient expressions, by the Poisson calculation on full angular patches with \(K_1\) in place of the original energy. Recovering the cometric on a full-rank patch by inverting the differential of the tuple, then holding the other coordinates fixed, puts \(b,V\) in the rational meridian field for \(y\).


### 11.1. The outer potential is trigonometric

Write \(l=\sqrt{2K_2}\) and \(\lambda=\eta/l\). Average a polynomial of the original measured gradient tuple first over all linear angles and then over the \(l\)-circle. This gives a function \(u(y,\lambda)\) on a regular patch of (SN1). Indeed the \(l\)-motion at fixed \(\lambda\) traverses the entire radial oval for generic small \(\lambda\), by the round one-meridian formula. Equivalently local independence of the \(x\)-phase follows by commutation with \(l\), while homogeneity gives independence of the magnitude \(l\). The \(y\)-coordinate and transverse momentum are unchanged. These identities may initially be read as germs. At \(\lambda=0\) one can take \(p_x=l>0\). Averaging then reduces to averaging along the meridional circle and the linear torus. In particular some such \(u(y,0)\) is nonconstant. Otherwise the images under the gradient tuple of the compact averaged orbits would all have identical supports. Each such image has dimension at most \(d-1\), whereas the tuple has full rank. Polynomial approximation on the compact image justifies the use of polynomials. The assertion continues to hold for small \(\lambda\).

All these averages are Laurent in the meridian variable \(e^{\mathrm i\omega y}\) for fixed \(\lambda\), with \(\omega\) from the common \(K_1\) period. For the \(l\)-average use a fixed finite quadrature of its finite angular list. At the chosen \(x,p_x,\eta\) the shift in the \(x\)-phase and angles is independent of \(y\). This separation follows on small shifts from (SN1) and continues analytically in the shift on the regular circle. More explicitly, on a small interval of shifts the Laurent space in \(y\) is fixed, so its constant-coefficient differential equation continues in the shift even through a coordinate wall. The same reasoning keeps the support fixed under averaging. These functions are Laurent along unit \(K_1\) trajectories as well by full phase angular expansion. Close the functions under products, conjugation, and the operation \(u,v\mapsto\{u,X_{K_1}v\}\). In the local coordinates the latter is \(u_y v_y\), because the parameters \(\lambda\) Poisson commute with each other and with the canonical pair \(y,p_y\). The finite \(K_1\)-frequency assertion persists by action-angle Poisson calculation, and the meridian Laurent assertion by differentiation. Thus for a fixed small \(\lambda\) the resulting nonconstant field in \(Y_0=e^{\mathrm i\omega y}\) is invariant under a finite cyclic or dihedral group in the sense of SB3. Indeed any field embedding upstairs fixing it sends \(Y_0\) to \(cY_0\) or \(c/Y_0\), by differentiating \(u\) and using \(u_y^2\). In the dihedral case the inversion constant has unit modulus, since \(u\) can be chosen real on the circle and its nonzero extreme coefficients have equal moduli.

The radial energy equation on unit \(K_1\)-trajectories is
\[
                 \dot y^2=1-l^2 b_\lambda(y),
                \qquad b_\lambda=b+\lambda^\mathsf TV\lambda .
\]
Enlarge this field by adjoining \(b_\lambda\), already rational in \(Y_0\). Its group upstairs is a subgroup of the previous cyclic or dihedral group, so still of one of those two types. The essential point is that every element of the enlarged field remains rational along the unit trajectories, since
\[
                l^2 b_\lambda(y(t))
                    =1-\frac{(d u/dt)^2}{u_y^2}
\]
for a nonconstant \(u\), and \(u_y^2\) is among the original averages and their bracket expressions. In the cyclic case the enlarged field contains \(e^{\mathrm i q y}\) for an integral multiple \(q\) of \(\omega\). This exponential along the trajectory is rational in the time Laurent variable, and has no zeros or poles at nonzero finite arguments, because a nonconstant real Laurent polynomial in it is Laurent there. Thus it is a single monomial. The initial \(\dot y\) would lie on a fixed lattice as \(l\) varies, contradicting \(b_\lambda>0\) at the start. In the dihedral case take \(z=\cos(q(y-y_0))\) generating the enlarged field. As in SB4, \(z(t)\) is a Laurent polynomial.


The scalar identity
\[
           \dot z^2=q^2(1-z^2)(1-l^2 b_\lambda(z))
\]
again excludes all finite poles on the right and bounds its degree by two. Varying \(l\) in the comparison at infinity excludes a constant term of \(b_\lambda\). Thus it is a sum of two inverse squared sine and cosine terms with the same argument up to phase. The finite lists used to define the fields need not stay constant as \(\lambda\) varies. Instead use the rational expressions for \(b,V\) themselves. The possible \(q\) are integral multiples of \(\omega\), and any pole fixes the phase modulo the period up to exchanging the two terms. There is a pole, since the constant part vanishes and \(b_\lambda\) is nonzero. The poles belong to the fixed finite union of pole sets of \(b,V\) on a meridian period. By countability and Baire one fixed two-dimensional space of such functions contains \(b_\lambda\) throughout an open patch of parameters. Polynomial dependence on \(\lambda\) then puts \(b\) and all entries of \(V\) in that same space.

### 11.2. The smooth outer collapse

At any real pole of \(b\), with \(\delta\) denoting signed distance in \(y\), write
\[
     b=\gamma/\delta^2+O(1),\qquad
     V=Q/\delta^2+O(1).
\]
The coefficient \(\gamma\) is positive. Indeed the continued meridian exists for every \(y\), by analyticity and completeness of the intrinsic \(K_1\) geodesics at \(l=\eta=0\). In the interior of the \(x\)-interval and away from the poles its \(x\)-derivative has squared norm \(1/b\). Its torus Gram matrix is \((bP+V)^{-1}\). As in §7 the identities extend wherever the denominators are regular by clearing them first. Thus \(b>0\) and \(bP+V>0\) on those real open sets.

At a pole of \(b\) the limiting \(x\)-derivative is zero. The point \(p\) on the meridian at the pole is therefore independent of \(x\). The Gram matrix kernel there is the image of
\[
                              E(x)=\gamma P(x)+Q ,
\]
by the same block inversion as in §9. This is a fixed subspace of dimension \(t\), the Lie algebra of the connected torus isotropy at \(p\). It contains the span of the poles of \(P\) by taking differences and Laurent coefficients in \(x\), so \(t>0\). The normal space to the torus orbit at \(p\) has dimension \(t+2\). In its unit sphere the outgoing \(y\)-velocities, acted on by the isotropy torus, give an open regular chart with meridian speed \(1/\sqrt\gamma\) in \(x\) and angular cometric \(E(x)\) on the isotropy. This follows by dividing the collapsing lengths by \(|\delta|\) and using the differential of the exponential at zero. The angular block in this limit is the inverse of \(E\) on its image, by inversion of the leading pole. The mixed terms vanish by (SN1). The indicated directions are all normal to the orbit by orthogonality, and their dimensions fill the unit sphere.

A faithful \(t\)-torus representation on \(\mathbb R^{t+2}\) gives \(t\le2\), and consists of one rotation plane and a line, or two rotation planes. Faithfulness follows from effectiveness of the original torus on the intrinsic cover, using its effective period lattice. Thus this normal unit sphere has the round one- or two-circle formula of §4. Comparing its angular cometric to \(\gamma P+Q\) as meromorphic functions of \(x\) forces the same number of independent pole directions, the same spacing and the same pole coefficients. The number of pole directions is \(s-1\) for \(s=\dim D_2\), the spacing is \(\pi R_2\) for \(s=2\) or \(\pi R_2/2\) for \(s=3\), where \(R_2\) is the intrinsic round radius. The normal formula has \(\sqrt\gamma\) in place of \(R_2\). Consequently
\[
                     t=s-1,\qquad \gamma=R_2^2,\qquad Q=0.
\]
For the final equality one can compare the two sums of pole terms after matching spacing and phase. Both have zero constant term at imaginary infinity.

At a pole of \(V\) where \(b\) is regular, \(b\) is finite positive by the two-term formula. The \(x\)-direction is nondegenerate. As before the Gram kernel is the image of the leading coefficient of \(V\), say of dimension \(t\). The isotropy fixes the orbit tangent and the \(x\)-direction pointwise. The remaining normal space has dimension \(t+1\), so \(t=1\). Its one rotating plane forces a residue \(vv^\mathsf T\) with \(v\) primitive in the tangent torus lattice.


### 11.3. The original volume excludes the strict nest

The alternatives from §11.2 can be written after shifting and scaling the meridian as
\[
   q=\sin^2(\beta y),\quad
   b=R_2^2\beta^2/q,\qquad
   V=\beta^2 vv^\mathsf T/(1-q)
              \quad \text{or}\quad V=0 .                       \tag{SN2}
\]
Indeed if both ends are poles of \(b\) their equal residues combine by the double-angle identity. Use \(\delta=1\) when \(V\ne0\) and \(\delta=0\) otherwise. Include again the complementary torus directions of ST, extending \(P,V\) by zero there. With \(a=c_1\beta^2>0,\ u=aR_2^2\) the original cometric has blocks
\[
         c_1,\qquad D(q)=u/q+c_2,\qquad
         G=A+D(q)P(x)+c_1 V(y) .                               \tag{SN3}
\]
Here \(c_2\ne0\) since the corresponding single rational action line cannot lie in the radical. On \(0<q<1\) these blocks are positive by continuation and the original metric. Also \(u+c_2>0\). To see strictness at \(q=1\), compare the original cometric to an elliptic sum of \(B_1\) and the complementary translation squares on the compact product of ST. They are uniformly comparable. In particular \(D/b\) is bounded below by a positive constant.

For a generic fixed \(x\), the expression
\[
                        F=q^s(1-q)^\delta D\det G
\]
is polynomial in \(q\) of degree at most \(s+\delta\le4\). This follows by multilinearity since \(P\) has rank \(s-1\) and \(V\) has at most one polar direction. The extra factors cancel all finite poles. At \(q=0\), the value is a strictly positive constant times the determinant of \(P(x)\) on its fixed image. Indeed the complementary angular block of \(A+c_1V(0)\) is positive by the uniform lower bound on \(G\) coming from bounded angular field lengths. This expansion also accounts for the case when there is no complementary angular block.

At \(q_0=-u/c_2\), outside \([0,1]\), the cometric is holomorphic and \(F\) vanishes. Let \(m\) be its generic order there. Use a complex meridian divisor \(y=y_0\) above this value, so \(q'(y_0)\ne0\). Every gradient expression is Laurent as above and is killed by a polynomial in the original Laplacian on this chart. For \(m=1,2,3\) the even-valuation proof of §7 applies unchanged, since no odd integer is a root of \(l(l-1-m/2)\). The reflection conclusion would force \(\partial_y D=0\) there, impossible. Here \(y\) itself is a constant-speed normal coordinate, the normal cometric coefficient is \(c_1>0\), and all the mixed normal terms vanish.

The only exceptional possibility is \(m=4,\ s=3,\ \delta=1\). The degree bound then forces
\[
                F(q,x)=C\det(P|_{\operatorname{im}P})(x)
                                    (1+\alpha q)^4,
            \qquad \alpha=c_2/u>-1,\qquad C>0 .                 \tag{SN4}
\]
This integer resonance needs a separate argument. On the regular box the original density in \(q,x,\theta\) is now a constant times
\[
                    \frac{q}{(1+\alpha q)^2}\,dq\,
           \det(P|_{\operatorname{im}P})(x)^{-1/2}\,dx\,d\theta .
\]
Average over all torus angles and over the full \(x\)-interval with the indicated round meridian weight. Then the positive original Laplacian divided by \(4a\) intertwines with
\[
       L=-q(1-q)\partial_q^2-
           \left(2-3q-\frac{2\alpha q(1-q)}{1+\alpha q}\right)
                                                    \partial_q .
                                                               \tag{SN5}
\]
Indeed all angular terms integrate to zero, and the \(x\)-divergence term has zero endpoint flux. The latter follows from the simple zeros of the round density and bounded derivative of smooth pullbacks along the \(x\)-meridian. This applies at every iterate on original smooth functions.


The averaged functions are smooth in \(q\) at both ends. At \(q=1\) the collapsing circle half-turn reverses the normal \(y\)-geodesic, by §11.2. At \(q=0\) the two-plane rotations in the four-dimensional normal space contain simultaneous negation. Thus the torus averages are even at both ends with \(x\) fixed. All pullbacks along these meridians are smooth through the compact parameter box. For example first continue the \(x\)-meridian at one regular \(y\) by its \(K_2\) geodesic. Its unit \(y\)-normal extends along that compact meridian by the \(K_2\) flow on the transverse covector \(dy\), or by the product chart of the regular \(D_2\)-foliation. To make the first description explicit, the \(p_x\) meridian of \(K_2\) projects independently of \(p_y\), and \(p_y\) is preserved in (SN1). Differentiate the complete \(K_2\)-flow with respect to the starting \(y\), giving the meridian normal through the endpoints by continuation. Apply the intrinsic \(K_1\)-exponential in this continued direction for the desired distance in \(y\). This constructs the smooth map of the whole closed box, with all the claimed identities valid by continuation from one interior patch. The complementary angles of ST are unchanged.

For original gradient expressions the averaged functions are polynomials in \(q\). They are Laurent along \(y\), and evenness at the two ends gives precisely polynomials in \(\cos(2\beta y)\). There are such polynomials of arbitrarily large degree, since the compact averaging images of dimension at most \(d-1\) under the full-rank tuple support arbitrarily many independent pushforward measures as \(y\) varies. Explicitly choose each successive image meeting the open rank patch outside the preceding finite union of images, and use polynomial approximation there. They have finite spectral support for (SN5). Apply the average separately to the finitely many original eigencomponents. The resulting smooth solutions are eigenfunctions in the natural interval domain. Equivalently they are smooth at both ends in \(q\) and belong to the closure of the polynomial form core below by smooth polynomial approximation.

Since the top coefficient of \(L(q^n)\) at infinity is \(n^2\), the polynomial annihilator of any such degree-\(n\) average forces \(n^2\) to be an actual eigenvalue. We show this impossible for large \(n\). Multiplication by \(b_0=(1+\alpha q)^{-1}\) conjugates \(L\) to \(L_0+U\) in the measure \(q\,dq\), where \(L_0\) is (SN5) at \(\alpha=0\), and
\[
                   U-1=\frac{-1-2\alpha+\alpha q}
                                    {(1+\alpha q)^2}.
\]
The smooth positive multiplier preserves the form core. The \(L_0\)-eigenvalues are \(j(j+2)\) by polynomial triangularity and symmetry, with a complete orthonormal polynomial basis \(e_j\). The bounded perturbation gives
\[
 \lambda_j=j(j+2)+\langle Ue_j,e_j\rangle+o(1).
\]
Indeed min–max first localizes each eigenvalue within \(\|U\|_\infty\), and projection of the normalized perturbed eigenvector off \(e_j\) is \(O(1/j)\) by the gaps. Taking its \(e_j\) component gives the formula.

The measures \(e_j^2 q\,dq\) converge weakly to \(dq/(\pi\sqrt{q(1-q)})\). For completeness one can use
\[
            e_j(q)=\frac{\sqrt{2(j+1)}}{j!\,q}
                     \partial_q^j\big(q^{j+1}(q-1)^j\big).
\]
Orthogonality and normalization follow by \(j\) integrations by parts. The ratios of top coefficients tend to \(1/4\), and the next coefficient divided by the top one is \(-j(j+1)/(2j+1)\). Thus multiplication by \(q\) has limiting off-diagonal and diagonal entries \(1/4,1/2\) in that basis. Powers give the moments of \(1/2+\cos t/2\) for uniform \(t\), by the constant-coefficient tridiagonal walk expansion, proving the weak convergence. Integrating \(U-1\) against the limiting density gives \(-\sqrt{1+\alpha}\). Indeed the averages of \((1+\alpha q)^{-1}\) and \((1+\alpha q)^{-2}\) are \(1/\sqrt{1+\alpha}\) and \((2+\alpha)/(2(1+\alpha)^{3/2})\), by the tangent half-angle substitution. Therefore
\[
                     \lambda_{n-1}=n^2-\sqrt{1+\alpha}+o(1),
\]
and all other eigenvalues are far from \(n^2\). This excludes the exceptional resonance and hence the strict containment case.


## 12. Coincident distributions cannot occur for a pair

Suppose \(k=2\) and \(D_1=D_2\) generically. ST applies to both, so the two distributions agree everywhere and have constant rank \(r\). Work on the compact simply connected common leaf cover \(Y\). Its two positive norms \(J_1,J_2\) and the \(r-2\) independent tangent torus momenta \(\eta\) generate a Hamiltonian torus of dimension \(r\) on the entire slit cotangent bundle. Indeed all these functions descend to leaf covectors since the tensors and fields are tangent, and restriction preserves brackets. Independence on a generic leaf follows from full ambient rank after splitting off the complementary translations by ST. All the periods lift after a finite multiple. Use the effective torus and its actual period lattice \(\Lambda\). The reversal \(\iota(y,p)=(y,-p)\) induces
\[
                 (J_1,J_2,\eta)\mapsto(J_1,J_2,-\eta)
\]
on moments, and has differential on the torus generators \(\operatorname{diag}(-1,-1,1,\ldots,1)\) under conjugation.

### 12.1. Orbit geometry on \(E=\{J_1=1\}\)

We give the relevant toric facts to include the singular orbits. In the symplectic slit cotangent bundle an orbit of stabilizer dimension \(h\) is isotropic of dimension \(r-h\). If its tangent space is \(L\), the symplectic representation on \(L^\omega/L\) of dimension \(2h\) is faithful for the stabilizer. Indeed the other pieces are trivial on \(L\) and its dual and a compact representation splits. An element with identity differential would fix an open set by an invariant metric. The representation can be made unitary and diagonalized. Thus the stabilizer embeds into an \(h\)-torus, so is connected and acts by the \(h\) independent plane rotations. An invariant tubular neighborhood gives the ordinary orbit chart with these \(h\) complex coordinates and the \(r-h\) free real transverse variables. On \(E\) one free variable is omitted by homogeneity.

In the orbit chart the moment coordinates give a local homeomorphism of the orbit space to a convex corner. Indeed the independent nonstabilizer components are submersive along the free transverse variables. Each stabilizer moment has value zero where its plane coordinate vanishes, by the tautological one-form. Its first coefficient in the squared plane radius is nonzero by the Hamiltonian equation for the weight-one rotation. Invariant smooth functions in each plane are smooth in its squared radius up to zero, by even Taylor expansion. Thus in squared radii and free variables the moment Jacobian is invertible and the local image is cut out by the affine walls of the stabilizer moments. This proves the asserted corner property after restriction to \(J_1=1\).

The compact connected orbit space maps injectively onto a convex polytope \(\Delta\) of dimension \(r-1\). One direct proof gives it the length metric of the local Euclidean moment charts. This metrizes its topology since a smaller chart is separated from the boundary of a larger one by positive Euclidean length. A minimizing curve exists by compactness and arclength parametrization. It maps locally to a straight segment by local convexity, hence globally to a straight segment. This proves injectivity and convexity. A finite chart cover gives finitely many walls. In particular each moment fiber on \(E\) is one torus orbit. The interior has free orbits. Reversal cannot preserve a vertex, because its fiber is a circle on which the nonzero \(J_1\)-flow is transitive, and reversal inverts that flow. An affine inversion on a circle has a fixed point. In dimension \(r=2\) reversal fixes all moments, already impossible.

### 12.2. The facet count leaves only dimension three

For \(r\ge3\), \(E\) is simply connected by the sphere fibration over \(Y\). Let \(E^\circ\) be the preimage of the polytope interior. This is a trivial torus bundle over the open polytope. For the relative homology of the pair we have an exact sequence
\[
          H_2(E;\mathbb Z)\longrightarrow
             \mathbb Z^{\,\mathcal F}\longrightarrow\Lambda
                               \longrightarrow 0,                \tag{SN6}
\]
where \(\mathcal F\) is the set of facets. Indeed in degree two the strata over faces of codimension at least two can be avoided by relative chains and their three-dimensional bordisms, by real codimension at least four. The remaining disjoint codimension-two submanifolds over the open facets have oriented normal planes from the rotation charts. Excision gives a meridian disk for each connected such stratum. Its boundary represents the primitive collapsed circle in \(H_1(E^\circ)=\Lambda\). This proves (SN6) by the pair sequence. Reversal acts on the middle lattice by the negative of the permutation of facets. One can orient each disk using the symplectic normal plane on the slit bundle, restricted to the unit shell. Reversal is antisymplectic.

For \(r\ge4\) the projection \(E\to Y\) induces an isomorphism on \(H_2\) since the fiber sphere is at least two-connected. Thus reversal acts trivially there. Taking the negative eigenspaces over \(\mathbb R\) in (SN6) shows there are exactly two orbits of facets. Hence there are at most four facets. Since a bounded polytope of dimension \(r-1\) needs at least \(r\), only \(r=4\) is left, with \(\Delta\) a tetrahedron. The four primitive normals form an integral basis by (SN6).

In this last case \(E\) is homeomorphic to \(S^7\). To verify the global step, the rotation charts give local sections of the orbit map by taking nonnegative real plane coordinates. Their transition functions on the interior extend continuously to the common faces as torus-valued functions. In a common local splitting of the torus into collapsed circles and a complement, a smooth equivariant chart change multiplies each vanishing complex coordinate by a nonvanishing invariant complex factor. This follows by factoring that coordinate on a real radius by oddness, then extending by the rotation law. Orient the circles by their inward moment generators. Free phase changes are smooth, so the transition functions extend, and the cocycle identity holds by density. They define an ordinary principal torus bundle over the contractible polytope. A trivialization gives a global section. Thus \(E\) is the quotient of \(\Delta\times T^4\) collapsing exactly the appropriate coordinate circles on its faces, since the facet generators form a basis. In barycentric coordinates this quotient is the sphere by \((t_j,\theta_j)\mapsto(\sqrt{t_j}e^{\mathrm i\theta_j})_j\).

But \(E\) is also the unit cotangent bundle of a closed simply connected four-manifold \(Y\). The sphere conclusion would imply \(H_2(Y)=0\), so its Euler characteristic is two. The integral Gysin sequence of the oriented three-sphere bundle gives \(H^4(E;\mathbb Z)=\mathbb Z/2\) by the Euler class of \(T^*Y\). This contradicts the sphere. Thus \(r\ge4\) is impossible.


### 12.3. The three-dimensional obstruction

Now \(r=3\). The one linear momentum generates a base circle. Make this circle effective. The line \(\eta=0\) cuts the interior of the two-dimensional moment polygon by symmetry. No vertex lies on the line by §12.1. At any point over this line the stabilizer of the linear circle is finite. Otherwise the corresponding edge would lie entirely in \(\eta=0\), by the vanishing of the linear moment wherever its generator fixes a state. A supporting edge cannot lie on this interior-cutting line.

The base circle on \(Y\) has no fixed point. At such a point its orthogonal representation in three dimensions would fix a line, and a nonzero fixed covector on that line would contradict the preceding paragraph. Thus the base action is locally free. The quotient is a closed orientable surface with finitely many cone points, by the rotation-disk slice at each exceptional orbit. The cyclic stabilizer acts faithfully on the normal disk, since it acts trivially on the orbit tangent and the circle is effective.

At most one exceptional orbit has even order. Indeed if two did, map the fundamental group of the punctured quotient surface to \(\mathbb Z/2\) by sending their peripheral loops to one, all other peripheral loops and handle generators to zero. This respects the surface relation. The map pulls back surjectively to the principal circle bundle since its fibers are connected. The meridian of a filled exceptional solid torus projects to the peripheral loop raised to the order of the stabilizer, by the disk rotation model. All filled meridians thus map to zero, giving a nonzero homomorphism on \(\pi_1(Y)\), impossible.

Choose an interior moment with \(\eta=0\), and quotient its torus fiber by the linear circle. The result is a two-torus. Reversal induces affine inversion on it, since the two remaining angular flows are inverted. It has exactly four fixed points. On the other hand, any such fixed point requires a base stabilizer element reversing a nonzero horizontal covector, so must lie over the unique possible even exceptional orbit. At a representative basepoint of that orbit the horizontal unit circle is \(J_1=1,\ \eta=0\). The second quadratic has at most four vectors on that ellipse at a fixed value unless constant there. In the constant case simply choose a different interior moment. Opposite vectors are identified by the half-turn of the even stabilizer, leaving at most two fixed points. This contradiction finishes the coincident case.

**Two-direction conclusion.** With exactly two nonlinear sign coordinates, strict containment and coincidence are both impossible. Consequently the quotient, determinant, and label classification of §§6–10 always applies. In this class \(d\ge5\), the twist is singular, and the lower dimension is attained. In particular there is no additional two-nonlinear class in dimension four.


## 13. Reduction at an arbitrary support and all minimal supports

The conormal argument has a stronger version. It yields a smaller full-rank system of its own even when several roots vanish. In particular **every minimal nonlinear distribution is represented by one sign only, and its generic intrinsic leaves are round two- or three-spheres**. This conclusion has no bound on \(k\).

Fix \(i\) and use \(r,a,F,C,T,U\) from §3. All the tensors with \(j\preceq i\) are tangent to the \(D_i\)-leaves throughout the maximal-rank region by continuation. They give intrinsic quadratic Hamiltonians on the leaves which commute and have periodic positive square roots where defined. This follows from the foliated coordinates, since only \(p_q\) occurs in the vanishing squares. The torus on \(C\) in §3 preserves these intrinsic tensors as well, by applying the same Hessian argument to all of them.

**Independence on the leaf.** Near \(F\) take polar coordinates \(p_q=\rho v\) for \(\rho=\sqrt{2K_i}\), so \(v\) is a unit leaf covector. Adjoin the boundary \(\rho=0\), working where all other vanishing squares are positive on \(v\), and in \(U\) for the remaining roots. This boundary is an open part of the unit cotangent bundles of the characteristic leaves. All \(d\) circle fields lift smoothly to it. For the elements of \(T\) their flows preserve \(F\) locally and \(\rho\), inducing the cotangent maps on the characteristic covectors by the symplectic normal pairing. For a vanishing norm the local equations at positive \(\rho\) have the form
\[
       \dot q=\partial_vJ_j(q,z;v),\quad
       \dot v=-\partial_qJ_j(q,z;v),\quad
       \dot z=0,\quad \dot p_z=-\rho\,\partial_zJ_j(q,z;v).
\]
Here derivatives of \(J_j\) are taken before restricting \(v\) to its unit shell. These extend to the ordinary intrinsic unit-shell flows. On a fixed good compact \(C\) their lifted trajectories exist for every finite time as long as the required intrinsic norms are positive initially. All those norms are conserved and the intrinsic unit shell is compact.

We justify generic local freeness at the boundary to handle possible rank changes. Restrict the initial conormals to an open set over good points for §2 with \(F\cap U\) as in §3. Every corresponding \(C\) is compact. For a circle of the full period lattice combine a vanishing-norm generator with an element of \(T\). The latter need not stay on the same \(C\). However, if the combined field vanishes at the boundary point then the \(T\)-component projects tangent to \(C\), since the vanishing-norm flows do so. It therefore preserves \(C\), by §3. In particular the local lifted combined flow is defined for a whole period near that boundary point. Alternatively at a zero it is enough to use existence near the stationary solution over one bounded time interval. Periodicity at the boundary follows by continuity from the interior. An open set of boundary fixed points for this circle is impossible. Its action would be identity tangentially and on the normal quotient since \(\rho\) is fixed, hence have identity differential by compactness. Averaging a local metric over the circle and using its local exponential gives identity on an interior open set, contradicting angular independence. For the local averaging, shrink to points whose whole period stays in the coordinate neighborhood. Near a stationary point such invariant neighborhoods exist by continuous dependence and the period identity.

The countable circle argument applies to the stabilizer torus of \(C\) times the vanishing circles. On the intrinsic unit cotangent of \(C\) these flows act on the open set of all required positive norms, with the original common periods by the boundary continuation. Any positive-dimensional isotropy contains a lattice circle of the original full torus. For each lattice circle its zero set is closed in the open boundary patch and has empty interior by the preceding paragraph. Thus generically none occurs. At such a point the dimension of this intrinsic torus is at least \((r-a)+a=r\) by §3, and is at most \(r\) by isotropy on the symplectic cotangent bundle of \(C\). It therefore has dimension exactly \(r\), with \(r-a\) linear generators. The assertions pass through a finite period multiple to the compact universal leaf cover. The generic assertions also hold on an open dense set of initial basepoints. Indeed the existence of the indicated independent fields at one boundary point is open, and projection of boundary patches to the maximal-rank base is open.

**Minimal supports.** Suppose \(D_i\) is minimal among the nonlinear distributions for generic containment. Each of the \(a\) vanishing tensors then has the same image generically. Each is elliptic on the intrinsic leaf through a good point. To see this, its own compact regular leaf there lies in the \(D_i\)-leaf wherever both have full rank. In fact if the generic distributions coincide, their maximal-rank regular leaves through a common good point agree. On the compact \(D_i\)-leaf the second intrinsic tensor has rank \(r\) at the starting point. Its compact \(r\)-leaf stays in that first leaf by continuation along its geodesics. The initial inclusion continues because the first regular leaf is closed and has an open neighborhood in the maximal-rank locus. Hence the second leaf is open and closed in the first, proving equality.

Thus on the compact simply connected intrinsic leaf cover there are \(a\) positive norms and \(r-a\) linear generators forming a full torus on the slit bundle. When \(a\ge2\), the argument of §12 excludes \(r\le3\) directly, with the all-nonlinear case excluded by reversal on a regular torus. For \(r\ge4\) repeat §12.1 with \(a\) positive norms, taking \(J_i=1\) as the unit shell. In (SN6) the negative eigenspace on the period lattice has dimension \(a\). Therefore the number of facet orbits under reversal is exactly \(a\).

The fixed affine slice of the polytope has dimension \(a-1\), since it is given by setting all linear momenta to zero and contains interior points by averaging. Each facet orbit gives at most one bounding inequality on this slice. A bounded \((a-1)\)-polytope needs at least \(a\) inequalities. Hence it is a simplex and every orbit is necessary. If \(p\) is the total number of facets and a chosen orbit has size \(b\), take the slice vertex where all other inequalities are equalities. In the original polytope this point lies in \(p-b\) facets. It cannot be an original vertex by reversal, so simplicity gives \(p-b\le r-2\). Since \(p\ge r\) and \(b\le2\), equality forces \(p=r\) and every orbit has size two. Thus \(r=2a\). As in §12.2 the normals form a lattice basis and the unit cotangent bundle is a sphere. Its projection to the simply connected leaf forces all intermediate homology of that leaf to vanish, by the sphere fibration below degree \(r-1\) and Poincaré duality. In this even dimension the Euler number is two, giving the same Gysin contradiction. This proves \(a=1\), and SC now proves the minimal-support assertion.


## 14. A partial rank obstruction without a full meridian chart

Even if some other tensors have larger horizontal rank, any \(b\) tensors whose horizontal images are independent **lines** require at least \(b\) linear angles. This gives a dimension obstruction in intermediate cases where SM need not apply.

First consider a single horizontal line. Its leaf has an actual cohomogeneity-one torus from \(T_0\), by the projectable-field argument of §6. The compact simply connected cover and the Laurent argument of §4 therefore give the same round conclusion even before considering other inclusions. Take now the \(b\) chosen lines. The momentum comparison of §6 uses only their own tensors and the linear torus, since their lifted fields are independent modulo the vertical space. Thus there are simultaneous meridian coordinates, allowing further transverse parameters. At a good point each selected direction has a pair of primitive endpoint circles on its universal round leaf cover. Freeze the further transverse parameters at the chosen values, and select one endpoint vector \(v_i\) from each pair.

Choose an initial covector annihilating the linear torus with all selected meridian momenta equal to one. Evolve by the commuting normalized \(J_i\)-flows with times \(t_i\). They are complete, real analytic on this locus, and preserve all these moments. Write \(f(t)\) for the resulting position and \(p(t)\) for its covector. In the regular chart \(f\) parametrizes the chosen meridians. Moreover
\[
                      p(t)(\partial_i f(t))=J_i=1
\]
at every time by the canonical one-form. Let \(L_i\) be the signed time to the chosen pole along each axis. On all nearby parallel initial meridians, the same endpoint time and vector work. Indeed the cometric \(P_i\) along this line is unchanged by the other selected meridians, and its explicit pole pattern fixes the endpoint times and collapsing directions. The pole coefficients determine their absolute scales and signs are immaterial here.

Let \(g_i\in T_0\) be the half-turn along this endpoint vector. It fixes the position and negates the \(i\)-th velocity at \(t_i=L_i\), initially for small other times by the round leaf description. These identities continue analytically to the entire time hyperplane, since the normalized flows never leave their positive locus. At the common corner all \(g_i\) act on the tangent space there. The \(i\)-th negates the nonzero vector \(\partial_i f\) and fixes every other \(\partial_j f\), by differentiation of its fixed-position identity. Thus the \(g_i\) generate an elementary abelian group of order \(2^b\), proving the claim by the two-torsion of \(T_0\). In particular the endpoint vectors are independent even modulo two.


In fact **all horizontal rank-one tensors automatically have independent projected lines**. Suppose two projected lines coincide generically. Use the first round meridian \(x\) with all other nonangular coordinates as parameters. The tensors have no momentum for these parameters, and the first has form \(p_x^2+P_i(x)[\eta,\eta]\). Write the second as \(a p_x^2+2p_x b\cdot\eta+Q[\eta,\eta]\). Commutation gives \(a,b\) constant in \(x\), \(b=0\) from the pure angular cubic, and \(Q=aP_i+C\) with \(C\) independent of \(x\). The two unit meridian parameters therefore differ by a constant scaling and shift on this line. In either parameter the round formulas for both angular matrices tend to zero at imaginary infinity, forcing \(C=0\). Thus \(B_j=a B_i\) on the patch. Commuting with the original elliptic energy implies \(da=0\), contradicting action independence.

For any two of the remaining rank-one tensors their lifted invariant meridian fields now commute by the comparison in §6, and \(Y_j(P_i)=0\) for distinct indices. In a putative pointwise linear relation of all projected lines, apply the lifted relation to \(P_i\). The vertical part acts trivially and \(Y_i(P_i)\ne0\) at generic points by the round formula. This kills every coefficient, proving independence. Thus with \(b\) the **total** number of horizontal rank-one nonlinear tensors,
\[
                              b\le d-k .
\]
For example in dimension four the only higher-sign case left at this stage has three nonlinear directions and one linear angle, with at most one projected rank-one direction. Four nonlinear directions alone are impossible by the proper positive moment argument of [VT](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/vertex.md), which uses just connectedness of the common positive locus, properness there, and momentum reversal on a regular torus.


## 15. Dimension four with a projected line

There is a further exclusion in \(d=4,\ k=3\). Assume one nonlinear tensor \(B_1\) has horizontal rank one. By §14 the other two have horizontal rank at least two. The single linear circle is tangent to \(D_1\), whose regular leaves have round two-sphere covers. The coordinate \(x\) is their arclength meridian and \(\theta\) is the angle of the global effective circle. Locally write
\[
                 2K_1=p_x^2+P(x)\eta^2,\qquad
                 P(x)=R_1^{-2}\csc^2(x/R_1)
\]
after translation of \(x\). The collapsing generator is primitive in the global circle. Indeed a kernel in the lifted axial circle would act by a deck transformation of the leaf cover with a fixed pole, hence trivially. The possible finite ineffective kernel of the action on a generic leaf is trivial by the free principal orbit. Both the radius and the meridian origin can be normalized on a patch by the countability argument of §11. Denote the two transverse coordinates by \(z\).

**A fixed surface forces a second sphere.** For \(j=2,3\) the comparison with \(K_1\) as in (SN1), now with two transverse momenta, gives
\[
             2K_j=b_j(z)\,2K_1+L_j(z;p_z,\eta),                \tag{SF1}
\]
where \(L_j\) is quadratic and \(b_j\ge0\). Indeed no \(x\)-dependent coefficients of the first integral other than the stated \(P\)-term survive the comparison in \(p_x\). This uses independence of \(K_1\) from all transverse coordinates on the patch.

On a generic compact regular \(D_1\)-leaf, a pole of the axial action lies on a two-dimensional component \(\Sigma\) of the fixed set of the circle in \(X\). The normal plane is the tangent of this leaf. To see the two transverse fixed directions, transport a small transverse section to the pole along the meridian. Its projection to the local space of plaques has full rank by ordinary foliation transport, and the endpoint is fixed on every nearby leaf by the common meridian formula. Equivalently the circle is tangent to the foliation and acts trivially on the local normal quotient. The differential of the pole map thus identifies the two transverse coordinates with a patch of \(\Sigma\). This argument uses §2 to stay in the regular set over the whole chosen meridian, hence also on a small neighborhood of it by compactness.

The cotangent bundle of \(\Sigma\), identified with the fixed covectors over it, is a component of the fixed symplectic submanifold. The restricted squares \(2K_2,2K_3\) there have local expressions \(L_j(z;p_z,0)\), since \(K_j\) on the conormal of \(D_1\) is constant along its characteristic leaves. These two functions are independent. On the generic conormal the fields of \(J_2,J_3,\eta\) have dimension three by §3. Their intersection with the characteristic tangent has dimension exactly one, since any larger torus on the round two-sphere cover is impossible. This intersection is generated by the linear circle. Thus the two differential ranks persist on the symplectic quotient identified locally with \(T^*\Sigma\). Neither of the other nonlinear distributions is contained in \(D_1\), as their horizontal ranks are at least two.

At least one restricted square has generic rank one on \(\Sigma\). Otherwise use the positive-locus argument of [VT](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/vertex.md) on this compact surface with its two commuting periodic positive roots. Their positive locus is connected. Each zero set has codimension at least two by generic rank two and analyticity, with rank-zero curves excluded because an open set of intrinsic geodesics would cross one transversally, contradicting conservation. The restricted original energy is elliptic and a constant combination of the two squares, since \(K_1\) and \(\eta\) vanish on these covectors by continuation. Hence the joint root map is proper into the positive orthant. Connected fibers give a regular single torus orbit preserved by reversal, which acts by inversion and would have a fixed point. This is impossible.

Call the rank-one restriction \(L_2(z;p_z,0)\). Since \(h_2\ge2\), \(b_2>0\) on a generic chart. Positivity in (SF1) implies every null covector of \(L_2(z;p_z,0)\) also kills its mixed angular term. The tensor \(B_2\) has rank three and contains \(D_1\) generically. In fact the \(p_x\)-block is positive and the effective angular coefficient after completing the one transverse square is \(b_2P(x)\) plus an \(x\)-independent term, generically positive. Thus through a good point there is a compact intrinsic \(D_2\)-leaf of dimension three, with \(K_1\) tangent and the original circle acting on it.


### 15.1. The three-dimensional meridian

Apply §§11–11.2 intrinsically on this three-dimensional leaf with inner norm \(J_1\), outer norm \(J_2\) and the single angular momentum. Here the use of those sections is purely classical. On a regular foliated patch the Hamiltonians involved are independent of the transverse momentum. Their Poisson calculations, including the averages used in §11.1, are exactly the intrinsic ones on each plaque. The finite Fourier lists for the ambient expressions used there persist upon restriction by continuity, or by the same analytic recurrence at a fixed transverse coordinate. No intrinsic Laplacian assumption is required. We obtain a meridian \(y\) and
\[
       2K_2=p_y^2+R_1^2\beta^2\csc^2(\beta y)\,2K_1+
                                  \sigma\sec^2(\beta y)\eta^2 .
\]
Here \(\sigma\) is either zero or positive. The positive case is impossible. At the intersection of a pole of \(P(x)\) and a pole of \(\sec^2(\beta y)\), the inverse angular coefficient, which is the squared circle length, would be the reciprocal of a sum of two positive inverse squares plus lower terms. The meridian map is analytic through this corner by the intrinsic exponential construction in §11.3. The analytic squared length vanishes quadratically on each of the two walls, hence is divisible by the product of both squared distances. On the diagonal it instead has order two, a contradiction.

Consequently the intrinsic three-dimensional metric is locally round, the suspension of the round two-sphere. Normalize \(y\) to distance from the first collapse. The constant \(\beta\) can be fixed on an open transverse patch. For instance the intrinsic sectional curvature is \(\beta^2\), and the common \(J_2\)-period admits only a discrete set of round universal radii after doubling it on the universal covers. To justify the round universal model here, the constant curvature identity on each good compact leaf continues throughout the connected leaf, whose simply connected complete cover is the round sphere. The arclength origin in \(y\) can again be fixed by the first derivative of the strictly convex coefficient between adjacent poles. These choices can be performed in foliated coordinates. Start with the coordinate \(x\) of (SF1), choose the remaining transverse variable \(z\) constant along \(D_2\), take \(y\) along its projected line on the two-dimensional transverse patch of \(D_1\), then reparametrize \(y\) and remove the angular cross term by a shift depending on \(y,z\). Neither adjustment changes \(K_1\). Thus on an ambient open patch
\[
       2K_2=p_y^2+B(y)\,2K_1,\qquad
                 B(y)=R_1^2\beta^2\csc^2(\beta y).
\]

Repeat (SF1) for \(K_3\) in these coordinates and compare with \(K_2\). The same one-meridian comparison in \(p_y\), with \(2K_1\) now a commuting parameter, forces the coefficient of \(p_y\) to vanish and the remaining \(y\)-dependence to be the coefficient of \(p_y^2\) times \(B(y)\,2K_1\). Indeed any mixed \(p_y p_z\) or \(p_y\eta\) term would produce a nonzero \(B'(y)\,2K_1\) term at \(p_y=0\). The \(p_z^2\) coefficient is positive since only \(K_3\) supplies the final transverse direction. Take \(z\) arclength and shift the angle by a function of \(z\). This yields
\[
            2K_3=p_z^2+b(z)\,2K_2+c(z)\,2K_1+e(z)\eta^2,
                           \qquad b\ge0 .                       \tag{SF2}
\]


### 15.2. The last meridian

If \(b=0\) identically, \(c>0\) generically since the third horizontal rank is at least two. Thus \(D_3\) has rank three, contains \(D_1\), and the preceding argument for a three-dimensional leaf applies to it as well. Consequently \(e=0\) and \(c\) has inverse squared sine poles in \(z\). This contradicts simultaneous smoothness. Indeed choose \(p_x=\eta=0,\ p_y=p_z=1\) and continue the meridian in \(y,z\) by the two commuting normalized \(J_2,J_3\) motions. At fixed generic \(x\) the angular length squared for the original metric is
\[
       \big((c_1+c_2B(y)+c_3 c(z))P(x)+A\big)^{-1},
\]
where \(2H=\sum c_i\,2K_i+A\eta^2\). The constants \(c_2,c_3\) are positive by testing \(p_y,p_z\). The same two intersecting walls contradict analyticity of this length.

Suppose then \(b>0\) generically. The third tensor has generic rank four by (SF2) since \(B,P\) are nonconstant. Its compact regular leaf from §2 is open and closed in \(X\). Therefore its cometric is everywhere positive. The functions \(b,c,e\) are rational in the \(z\)-meridian Laurent variable by the same full-rank cometric recovery as for (SN1), now using the three separate meridian lines and the circle. At unit \(K_3\)-speed the \(z\)-equation reads
\[
                   \dot z^2=1-J_2^2\,(b+\lambda^2 c+\mu^2 e),
               \qquad \lambda=J_1/J_2,\quad\mu=\eta/J_2 .
\]
The argument of §11.1 applies with these two ratios. For precision, average over the two normalized inner flows and the linear circle. On a local patch at fixed regular ratios, the inner three angles span the \(x,y,\theta\) directions in position, since \(p_x p_y\ne0\). The average depends only on \(z,\lambda,\mu\). It is independent of \(p_z\) by the inner equations and analytic continuation of the shifts, and homogeneous of degree zero in the inner momenta. At fixed regular ratios an open set of initial positions is attainable by solving the inner meridian momentum equations. Thus some polynomial average is nonconstant in \(z\), again by the dimension of the compact averaging images and full position rank. The ratios commute with each other and \(z,p_z\). The closure under the meridian derivative pairing and the field enlargement are exactly those of §11.1. Varying the two ratios in an open set puts all three coefficients \(b,c,e\) in the same span of an inverse squared sine and inverse squared cosine. In particular \(b\) has a pole.

At such a pole write \(\gamma,\delta,\epsilon\) for the inverse square coefficients of \(b,c,e\), respectively. We have \(\gamma>0\). For generic \(y,x\) the coefficients \(\gamma B(y)+\delta\) and \((\gamma B(y)+\delta)P(x)+\epsilon\) are positive by positive definiteness and nonconstancy. At the pole the position is independent of \(y,x,\theta\), since the three corresponding lengths tend to zero. As in §11.2 the outgoing velocity sphere at this point is a round unit three-sphere, with an open chart of cometric
\[
    \gamma p_y^2+(\gamma B(y)+\delta)p_x^2+
               \big((\gamma B(y)+\delta)P(x)+\epsilon\big)\eta^2.
\]
For the \(y,x\) part, the meridian surface at constant angle is totally geodesic because the mixed terms vanish and the coefficients are invariant in that angle. Its curvature is one. Therefore \(f(y)=(\gamma B(y)+\delta)^{-1/2}\) satisfies \(f''+f/\gamma=0\), by the curvature formula for \(dy^2/\gamma+f(y)^2 dx^2\). Comparing the poles of \(1/f^2\) with those of \(B\) gives \(\sqrt\gamma=1/\beta\) and \(\delta=0\). At each fixed \(x\) the length of the angular field along the \(y\)-geodesic also satisfies this scalar equation. Indeed it is a Jacobi field in a parallel direction, as seen directly by normalizing the angular vector in the diagonal metric along that geodesic. The same comparison gives \(\epsilon=0\).


There can be no separate pole of \(c,e\) where \(b\) is regular. Otherwise fix a generic \(x\) so the pole coefficient in \(cP(x)+e\) is positive. At such a \(z\) the function \(b\) is finite positive by the two-term formula. The angular squared length in the intrinsic \(B_3\)-metric,
\[
                      ((b(z)B(y)+c(z))P(x)+e(z))^{-1},
\]
would have the two incompatible walls at this pole and a \(y\)-pole of \(B\). The continued \(y,z\)-meridian is jointly analytic there. As in §11.3, first evolve the \(y\)-meridian at a fixed regular \(z\) by the \(K_2\) flow, differentiating the initial family in \(z\) for the normal. Then apply the complete \(K_3\)-exponential along that normal. This proves the required continuation.

It follows that \(c=e=0\) and \(b\) is a positive multiple of one inverse squared sine after possibly doubling the frequency. Write \(D=c_3 b+c_2\). The original cometric in order \(z,y,x,\theta\) now has diagonal entries
\[
                   c_3,\quad D,\quad D B+c_1,\quad
                                  (D B+c_1)P+A.
\]
All three constants \(c_i\) are nonzero since the nonlinear sign characters are distinct singleton directions. The function \(D\) has a simple complex zero away from the poles. Indeed it stays positive and bounded below relative to \(b\) on the real meridian by compact elliptic comparison with the \(B_3\)-metric. Thus the sine-square value for a zero is neither zero nor one. At a generic \(x,y\) over that divisor, the full determinant has a simple zero, since \(c_1\ne0\) and \(P\) is nonconstant. The meridians and the linear circle give the full Laurent coordinates. The argument of §7 therefore forces reflection in the \(z\)-normal, contradicting the nonzero normal derivative of the \(y\)-coefficient \(D\).

This rules out \(d=4,\ k=3\) with any projected rank-one tensor. In the remaining four-dimensional case every nonlinear tensor must project with rank at least two modulo the single linear circle.


## 16. A two-dimensional minimal leaf in the remaining four-dimensional case

Assume \(d=4,\ k=3\) and all horizontal ranks at least two. If a minimal distribution \(D_1\) has rank two, its intrinsic universal leaf cover is a round two-sphere by §13. The linear circle is generically transverse. Work on a transverse two-dimensional plaque space. On the conormal of \(D_1\) the remaining two quadratic tensors give nonzero nonnegative transverse quadratics, written \(\widehat B_2,\widehat B_3\). The linear circle gives a nonzero transverse momentum \(\widehat\eta\). Indeed all three descend locally by characteristic transport. The transverse moment map made of the two positive roots and \(\widehat\eta\) has rank two generically. This follows from the three-dimensional orbit tangent in §3 and the effective circle it induces on the characteristic leaf. There is a constant linear relation on a generic chart. For the latter assertion the circle tangent to the characteristic leaf is rational among the three generators, so gives a relation by the canonical one-form. One relation works on an open set by countability and analyticity.

**The only possibility is that both transverse quadratics have rank two and are proportional.** In particular each of \(\widehat B_j\) is then a fixed multiple of the other. We prove the assertion in two steps.

First a rank-one transverse root cannot be proportional to \(\widehat\eta\). Suppose \(\widehat J_j=c\,\widehat\eta\) on an open sign patch. The tensor identity on the conormal continues throughout the connected regular foliation patch, and along the chosen compact \(D_1\)-leaf and its circle translates. This last continuation uses an open connected component of the maximal-rank locus, which contains these leaves by compactness and invariance. Their saturation \(N=T_0Y_1\) is a closed embedded three-manifold fibering over a circle with fibers the translates of the chosen leaf. Indeed the projectable circle field stays transverse along that leaf, its stabilizer on the space of leaves is finite, and two translates either coincide or are disjoint. The tensor identity forces \(D_j\) tangent to \(N\), by positivity, with strictly positive constant induced quadratic on the pullback of a constant nonzero circle covector. The compact regular \(D_j\)-leaf through a good point lies in \(N\), since its geodesics initially stay in \(N\) by tangency and then continue there. On its simply connected compact cover a closed one-form of positive constant norm is impossible. This proves the exclusion.

If exactly one transverse quadratic has rank one, its root and \(\widehat\eta\) must be proportional by the linear relation, since the remaining rank-two root cannot equal a linear function on an open patch. If both have rank two, the relation forces them proportional by squaring and unique factorization. It remains to exclude two rank-one roots.

### 16.1. Two transverse translations cannot close

The two rank-one transverse roots would be independent signed linear momenta on a generic patch. Indeed dependence on each other and the linear relation would either make one proportional to \(\widehat\eta\), or allow a common transverse direction independent of \(\widehat\eta\). In the latter case commutation with \(\widehat\eta\) and with each other makes the proportionality constant. We treat this latter case separately below. In the independent case their bracket vanishes, and the two commuting fields can be straightened on the transverse space to give momenta \(p_2,p_3\). Then \(\widehat\eta=a p_2+b p_3\) with constants \(ab\ne0\).

In foliated coordinates write \(y,\lambda\) for the two leaf coordinates and their momenta. Positivity and the two transverse symbols give
\[
                   2K_j=(p_j+A_j(y,z)\lambda)^2+P_j(y,z;\lambda),
                          \qquad j=2,3 ,
\]
with \(P_j\) nonnegative vertical quadratics and \(z=(z_2,z_3)\). The mixed \(p_2p_3\) term of the zero bracket forces the two lifted transverse vector fields to commute. Straighten them simultaneously without changing \(z\). Now \(2K_j=p_j^2+P_j\). The same brackets give \(P_j\) independent of the other transverse coordinate. Also \(K_1\) is independent of \(z\) and commutes vertically with both \(P_j\). Writing \(\eta=a p_2+b p_3+W(y,z)\lambda\), the coefficients of \(p_j\) in the commutation identities show \(W\) independent of \(z\). It is a Killing field for the round leaf, and the remaining equations say \(P_2,P_3\) are transported in their respective coordinates by the rotations of \(W\) at constant rates \(-1/a,-1/b\) in a consistent pullback convention.

The vertical tensor germs and the field extend to the universal round two-sphere. One elementary verification uses the conserved angular momentum \(L\in\mathbb R^3\). A germ of first integral of the round geodesic flow of momentum degree \(m=1,2\) is locally a function of \(L\) at positive speed, because the angular momentum fibers are the geodesic orbits. On each plane \(L\perp y\) it is a polynomial of degree at most \(m\). At a fixed \(L\), varying \(y\) over a small arc on that geodesic tests the \((m+1)\)-st derivative on an open set of directions in \(\mathbb R^3\), since the corresponding planes sweep out a wedge. Hence that derivative vanishes. Homogeneity gives a polynomial in \(L\). Thus \(P_j\) extend in their rotation formulas for every real \(z_j\).

Continue the position chart along both translations by the commuting \(K_2,K_3\) geodesic flows with \(p_2=p_3=1,\ \lambda=0\), starting over the original leaf patch. This defines a real analytic map \(f(y,z)\) for all real translation amounts. It remains a local diffeomorphism. Indeed the pushforward identity for the original elliptic cometric,
\[
              df\,C_{\rm loc}\,df^\mathsf T=C_{\rm original}(f),
\]
continues analytically. The local formula for the left cometric is the same constant linear combination of the three tensors and \(\eta^2\) as in the chart. All of its coefficients are regular along the continuation just proved, so surjectivity of \(df\) follows from ellipticity on the right. The individual cometric identities continue as well.

Take a unit \(K_2\)-geodesic with small nonzero leaf momentum and \(P_2>0\) initially, starting at the chosen point. This is possible because \(B_2\) is nonlinear. On the finite interval of its common unit period \(T\), it stays in the continued parameter chart by continuous dependence from the zero leaf-momentum trajectory. Its endpoint must be the point \((y,z_2+T,z_3)\) in parameters, since both trajectories project to the same closed endpoint in \(X\) and \(f\) is locally injective near that parameter point. Yet \(\dot z_2=p_2\le1\) throughout by positivity, strictly at the start. This is impossible.


### 16.2. An all-nonlinear support bound

For the proportional rank-one alternative and more generally, let \(D\) be the sum of *all* nonlinear supports. Its generic rank is at least \(k+1\) if \(k>0\). Indeed the \(k\) roots have independent momentum differentials on a generic patch by QL, so rank at least \(k\). Use the positive sum of squares corresponding to the rational invariant projection onto the nonlinear coordinates, with constant positive weights in the orthogonal convention of MO. Its typical regular leaf is compact by [NT3](flows.md), using §2 here for the maximal-rank starting point. In this special case one can also see the recurrence directly. A unit intrinsic geodesic lifted to the cotangent bundle is a product of the periodic motions of the positive components at fixed speeds. Components vanishing on that trajectory contribute zero. Arbitrarily late returns to small phases therefore return on the same local plaque, since each of the active fields has position derivative tangent to \(D\) and small angular moves stay in the regular set near the start. A complete noncompact leaf would have a minimizing ray, contradicting this intrinsic recurrence.

If the generic rank were exactly \(k\), on such a compact leaf the \(k\) restricted nonlinear roots would be independent on an open patch since their ambient momentum derivatives already span the leaf tangent. Their nonnegative squares have generic intrinsic ranks at least two, commute, and their positive weighted sum is elliptic. On the common positive locus the positive-root moment map is proper into the orthant. The locus is connected by the codimension argument of VT, since a rank-zero hypersurface for a square would be crossed by an open set of leaf geodesics. As before the resulting connected regular torus fiber and momentum reversal are incompatible. This proves the rank bound.

When both transverse roots in §16 have rank one and the same line, all three nonlinear distributions together span at most the two leaf directions plus this one line, by nonnegativity. The bound just proved rules this out. This completes the transverse classification of §16.


## 17. Two distinct minimal two-sphere supports in dimension four

Assume the remaining case \(d=4,\ k=3,\ h_i\ge2\). There cannot be two different rank-two supports. Indeed let \(D_1,D_2\) have rank two. Each is minimal, so their universal intrinsic covers are round spheres. The preceding transverse result shows that \(D_2\) projects with rank two modulo \(D_1\), making the distributions complementary on a generic box. Their involutivity gives simultaneous product coordinates. The bracket of \(K_1,K_2\) forces each cometric to be independent of the other variables, by comparing the two different momentum bidegrees. Thus locally we have a product of round two-spheres. Use unit reference spheres, absorbing constant scalings in the actions, and write \(L,M\in\mathbb R^3\) for their respective angular momenta.

The quadratic \(K_3\) commutes with the two geodesic motions independently. It is a constant quadratic in \(L,M\), by the local polynomial argument of §16.1 applied to each bidegree independently. In the same way the original linear momentum is a constant linear combination of \(L,M\). By §16 applied in each direction the two diagonal blocks in the third quadratic are scalar and positive. After scaling the third norm write
\[
                     2K_3=|M|^2+2M^\mathsf T C L+c|L|^2,
                         \qquad c>0 .
\]
The original elliptic cometric has a global analytic contravariant expression \(\mathcal C\) on the universal reference product, a quadratic in \(L,M\) agreeing on our chart with the given cometric. To show positivity everywhere choose local basepoints and vary the two initial tangent vectors. Lift them by the reference cometrics to the initial ambient covector. Apply the two commuting complete quadratic flows for time one. The resulting analytic map from the two tangent planes agrees locally with the reference product exponential composed with the chart. On the domain where the reference exponentials are regular, the pushforward identity of the two cometrics continues by clearing their Jacobian determinants. Ellipticity of the ambient cometric gives invertible differential there and positive definiteness of \(\mathcal C\) at the corresponding points. Every reference position is reached by regular exponentials after moving the two initial basepoints slightly inside the chart. Thus \(\mathcal C\) is positive everywhere.

The local isometry now continues globally from the simply connected compact product. Continue along paths by successive uniform normal balls for the two compact analytic metrics, with the prescribed differential at each center. Uniqueness and continuation along homotopies give the global map, a finite covering. All tensor identities continue. In particular \(K_3\) is nonnegative for all \(M,L\), since they can be realized independently by choosing corresponding perpendicular basepoints. Its normalized motion is periodic with a common period on the reference product as well after an integer multiplier.

Take any left-right singular vector pair for \(C\) with singular value \(\sigma\), and let \(M,L\) lie on the two lines with arbitrary scalar components \(m,l\). The angular momenta are stationary along \(K_3\). The two positions rotate on great circles at speeds \(m+\sigma l,\ \sigma m+cl\). After division by \(\sqrt{m^2+2\sigma ml+cl^2}\) these speeds belong to fixed period lattices wherever the denominator is positive. Hence \(c=\sigma^2\) for every singular value. Proper rotations of the two frames give \(2K_3=|M+\alpha L|^2\) for a nonzero signed scalar \(\alpha\). Its image distribution at generic positions consists of pairs of rotations with infinitesimal generators \((v,\alpha v)\). Their brackets supply \((w,\alpha^2 w)\) for every \(w\in\mathbb R^3\), with a common bracket sign. If \(\alpha\ne1\) involutivity would make the distribution contain both independent rotation algebras, impossible at rank three. Therefore \(\alpha=1\), and the sole linear action, commuting with this quadratic, is a simultaneous axial rotation.


### 17.1. A complex equator excludes the product

Write \(M=x\times p_x,\ L=y\times p_y\) at the two unit sphere positions, and let \(e\) be the rotation axis. The preceding reduction gives
\[
      2H=a|M|^2+b|L|^2+c|M+L|^2+D\langle e,M+L\rangle^2 .
\]
The four moment coordinates in this normalization are rational in the angular conventions. Each normalized action has a \(2\pi\)-period on the product, so its generator is a rational angular vector. Therefore \(abc\ne0\). Put \(A=a+c,\ B=b+c,\ \Delta=AB-c^2,\ S=1+D(a+b)/\Delta\). Positivity for independent arbitrary \(M,L\) gives \(A,B,\Delta,S>0\). Write \(t=x\cdot y,\ u=e\cdot x,\ v=e\cdot y\).

The determinant of the cometric relative to the round product, up to a nonzero constant, is
\[
 R=S(AB-c^2t^2)-\frac D\Delta
                  (A b^2u^2+2ab c t uv+B a^2v^2).
\]
Indeed the determinant of the six-dimensional quadratic is \(\Delta^3S\). Multiply it by the determinant of its inverse on the two normal lines. The latter matrix is
\[
 \frac1\Delta\begin{pmatrix}B&-ct\\-ct&A\end{pmatrix}
        -\frac D{S\Delta^2}
                  \begin{pmatrix}bu\\av\end{pmatrix}
                  \begin{pmatrix}bu&av\end{pmatrix}.
\]
Consider a complex equatorial point with \(u=v=0,\ c^2t^2=AB\), in ordinary longitude and latitude coordinates. Such points exist since \(AB/c^2>1\) and longitude differences can be complex. There \(R\) has a simple zero with nonisotropic normal because \(\Gamma(t,t)=(a+b)(1-t^2)\). The gradient expressions are Laurent in these angular coordinates. For the latitude variables this follows from great-circle signals. For longitude one may use that the space of functions with a fixed finite list on every great circle of each sphere is finite dimensional by the finite jet argument of §4, hence so is the span under independent rotations, which preserve the two lists. This supplies the Laurent expression even if the individual rotations do not preserve the original metric. Thus §7 gives an isometric reflection across this divisor as a germ at generic points.

For any functions \(R,f\) put
\[
      T_R(f)=\Gamma(f,\Gamma(f,R))
                    -\tfrac12\Gamma(\Gamma(f,f),R).
\]
This expression is quadratic in \(df\) since the second derivatives of \(f\) cancel. At \(R=0,\ \Gamma(f,R)=0\), an isometric reflection requires \(T_R(f)=0\). Indeed the differential fixes \(df\) and the defining function is carried to \(hR\) with \(h=-1\) on the divisor. The product rule gives \(T_{hR}(f)=h T_R(f)\) there. The identity on tangential covectors continues from generic points to the equatorial point, by projecting along the nonisotropic normal.

At the equator both \(du,dv\) qualify. Use
\[
 \Gamma(u,u)=A(1-u^2),\quad
 \Gamma(v,v)=B(1-v^2),\quad
 \Gamma(u,v)=c(t-uv),\quad
 \Gamma(t,u)=a(v-tu),\quad\Gamma(t,v)=b(u-tv).
\]
These give
\[
 \begin{split}
 T_R(u)&=2AB\left(Sa^2-\frac{D(A b+B a)^2}{\Delta B}\right),\\
 T_R(v)&=2AB\left(Sb^2-\frac{D(A b+B a)^2}{\Delta A}\right).
 \end{split}
\]
Their simultaneous vanishing forces \(Ba^2=Ab^2\), or \((a-b)\Delta=0\). At bounded reached multiplicity this already contradicts RX2. To dispense with that assumption, set \(a=b\), so \(A=B\). The first equation gives \(D=a/2\), since \(\Delta=a(a+2c)\). Use the rescaled defining function
\[
       R_*=2(a+2c)R=4A(A^2-c^2t^2)
                     -a^2\big(A(u^2+v^2)+2ctuv\big).
\]
Now take \(t=v=0,\ u=2A/a\). Such a point occurs with longitude difference \(\pi/2\) and nonzero complex latitude cosine since \(0<a<2A\). It is a simple zero with nonisotropic normal proportional to \(du\), and \(dt\) qualifies as tangential. The same pairings and \(\Gamma(t,t)=2a(1-t^2)\) give
\[
                        T_{R_*}(t)=-32a^2 A c(A+c)\ne0 .
\]
Indeed the partial derivatives of \(\Gamma(t,R_*)\) in \(t,v\) there are \(-16aAc^2+8a^2 A^2\) and \(-4a^3u(A+c)\). Contract with \(2a,au\), respectively. This contradiction excludes the remaining equality and proves that at most one tensor has rank two.


## 18. Two different minimal rank-three supports

In dimension four with three nonlinear coordinates and no projected line, two different *minimal* rank-three distributions are also impossible. Here is a local argument giving the obstruction including possible nonsimply connected intrinsic leaves.

Let these two be \(D_2,D_3\). They are distinct by §13. Each contains the linear circle, since otherwise ST would force containment of the other nonlinear directions. Their sum is generically the entire tangent. Choose local defining submersions \(u,v\) for \(D_2,D_3\) respectively, and complementary coordinates \(y\) on their two-dimensional intersection. Commutation gives \(B_2[dv,dv]\) a function of \(v\) only by characteristic transport for \(D_3\). It is positive generically. Likewise for \(B_3[du,du]\). Normalize both to one. The same mixed-momentum comparison and straightening as in §16.1 now gives
\[
            2K_2=p_v^2+P(v;y,\lambda),\qquad
            2K_3=p_u^2+Q(u;y,\lambda),                         \tag{SG1}
\]
where \(\lambda\) denotes the two \(y\)-momenta, \(P,Q\) are positive quadratics on the patch, and
\[
                     \{P(v),Q(u)\}_{y,\lambda}=0
                                    \quad\text{for all }u,v .
\]
The linear circle is tangent to the intersection and commutes with both tensors. Its momentum is therefore independent of \(u,v\).

**Round hypersurface geometry.** Each intrinsic regular leaf in (SG1) has a round three-sphere cover, by §13. Use \(v\) as signed distance to a surface in the first round metric, taking the original slice at zero. The two principal curvatures on that surface are locally constant. Indeed following normal geodesics in curvature \(\beta^2\), a tangential Jacobi field based in a unit principal direction of curvature \(\kappa\) scales by
\[
                         \cos(\beta v)-(\kappa/\beta)\sin(\beta v).
\]
This follows from the constant-curvature Jacobi equation with initial derivative \(-\kappa\) times the initial vector. Hence \(P\) is a sum of the corresponding two inverse squared factors times the squares of the initial principal fields. Work on an open set with constant principal multiplicities. At a pole \(v=f(y)\) of one eigenfactor, the order-three term of \(\{P,Q\}=0\) is a nonzero multiple of its nonzero quadratic residue times \(Q[df,\lambda]\). Thus \(df=0\) by positivity. This proves constant principal curvatures, including the umbilic case. The same proof applies to \(Q\).

At a nonumbilic slice the two principal fields are parallel for its surface metric. Indeed the Codazzi equation with distinct constant curvatures forces both connection coefficients to vanish. The Gauss equation then gives \(\kappa_1\kappa_2=-\beta^2\). These two equations follow directly by decomposing the ambient covariant derivative into its tangential and normal parts and using constant ambient curvature. After shifting \(v\) and rescaling the two commuting fields by constants this yields
\[
 P(v)=\beta^2\left(\ell_1^2\csc^2(\beta v)+
                                      \ell_2^2\sec^2(\beta v)\right),
                                                               \tag{SG2}
\]
where we use the same letters for vector fields and their linear momenta. This is the ordinary two-plane rotation chart on the round three-sphere. The fields \(\ell_1,\ell_2\) have period \(2\pi\) on its universal cover. At an umbilic slice \(P\) is a fixed positive surface cometric times an inverse squared sine. The same alternatives hold for \(Q\).

### 18.1. Coincident focal directions are impossible

Write the remaining quadratic as
\[
  2K_1=a p_v^2+b p_u^2+2c p_vp_u+
                2D_v p_v+2D_u p_u+R ,
\]
where \(D_v,D_u\) are linear and \(R\) quadratic in \(\lambda\). Here \(a,b\) are nonnegative constants. For instance \(a\) depends just on \(v\) by restriction to the conormal of \(D_3\), and the cubic in \(p_v\) in the other bracket kills its derivative. Comparison of the terms of degree at least two in \(p_v,p_u\) and then of degree one gives
\[
 \begin{gathered}
 c=c(y),\quad \partial_v D_v=\partial_u D_u=0,\qquad
 2\partial_vD_u=-\{c,P\},\qquad 2\partial_uD_v=-\{c,Q\},\\
 \partial_v R=aP'-\{D_v,P\},\qquad
 \partial_u R=bQ'-\{D_u,Q\}.
                                                               \tag{SG3}
 \end{gathered}
\]
All brackets here are in the two remaining variables and their momenta. In particular the coefficients continue meromorphically in \(u,v\) up to and across the walls. Indeed \(P,Q\) are sums of inverse squared sine or cosine terms with fixed poles and fixed tensor coefficients. Their first primitives have simple poles and no logarithms. The formulas for \(D_u,D_v\) integrate once, then the \(R\)-formula in \(v\) integrates with \(D_v\) independent of \(v\). Its value at a fixed regular \(v\) follows from the \(u\)-equation. Along a diagonal approach to any pair of walls with distance \(\epsilon\) in both variables all entries of the remaining quadratic are \(O(\epsilon^{-2})\). The mixed contribution has at worst one simple pole in each variable.


Continue the meridian map \(f(y,u,v)\) from a regular chart by the two commuting quadratic flows at \(p_u=p_v=1,\lambda=0\), just as in §16.1. It is analytic through all the walls for \(y\) near the chosen point. The pushforward identities of the tensors continue by clearing denominators. At a wall the image of each polar residue is killed by \(df\), since it is nonnegative and the projected tensor is regular. On a diagonal approach the original local cometric has norm \(O(\epsilon^{-2})\) by (SG3), since the remaining circle is tangent and independent of the two meridians. Its pushforward is the original elliptic cometric, so \(df\) is invertible off the walls and its smallest singular value is bounded below by a positive constant times \(\epsilon\). If a nonzero vector in the \(y\)-plane belonged to the images of both chosen polar residues at the fixed \(y\), its position derivative would vanish on both walls and be \(O(\epsilon^2)\), impossible.

Thus neither family is umbilic. Write \(m_1,m_2\) for the fields of the second Clifford formula for \(Q\). No \(\ell_i\) is parallel to any \(m_j\). By varying \(u,v\) separately the commutation implies \(\{\ell_i^2,m_j^2\}=0\), hence all four fields commute. In the commuting coordinates of \(\ell_1,\ell_2\), all four are constant vectors in the \(y\)-plane.

### 18.2. The corner lattice

We justify use of the full angular period lattice even though the rotations have not yet been shown to preserve the original metric. Initially keep \(u,v\) in a small regular rectangle. The position map extends over the whole \(y\)-plane at each such pair of parameters. Indeed on a fixed \(D_2\)-leaf the local Clifford chart extends through the compact universal round cover, hence is periodic in both \(\ell\)-directions, with periods \(2\pi\). Similarly the \(D_3\)-description extends with the two \(m\)-periods. Both analytic maps agree on the entire plane by their common germ. The extension depends analytically on the initial transverse parameter locally near each finite angular path. This follows by continuing the initial local round chart along that path by normal balls on the compact regular leaf. A finite chain of plaques suffices and the differential equations of the leaf exponential depend analytically on parameters.

To keep full position rank in this extension, observe that \(c\,p_v+D_u\) is a Killing momentum of the first round leaf for each \(u\), by the terms linear in \(p_u\) in its commutator with \(K_2\). Similarly \(c\,p_u+D_v\) is a Killing momentum of the second for each \(v\). Both extend in the angular plane, since every local round Killing field is a rotation on the universal sphere. For example its one-jet at a point is matched by a skew matrix of the ambient Euclidean space, and matching geodesic Jacobi fields gives equality. These extensions of \(c,D_u,D_v\) agree with (SG3).


The pure angular cubic in the bracket with \(K_2\) gives
\[
                           \{R,P\}=2D_v P' .
\]
Since \(P\) has constant angular coefficients and is positive definite, at fixed regular \(u,v\) this is the Killing tensor equation on a flat plane with analytic forcing from the extended \(D_v\). Its local solution extends analytically over the entire plane. To see this directly, take linear coordinates making \(P\) the sum of squares and write \(R=r_{11}\lambda_1^2+2r_{12}\lambda_1\lambda_2+r_{22}\lambda_2^2\). The equations prescribe
\[
    \partial_1 r_{11},\quad 2\partial_1 r_{12}+\partial_2 r_{11},
    \quad 2\partial_2 r_{12}+\partial_1 r_{22},\quad\partial_2 r_{22}.
\]
They determine every third derivative by differentiation and elimination. Indeed the only third derivatives of the diagonal entries initially unknown are \(\partial_2^3r_{11}\) and \(\partial_1^3r_{22}\). Differentiate the middle equations to remove \(r_{12}\), giving \(\partial_2^2r_{11}-\partial_1^2r_{22}\), then differentiate once more in each direction. The derivatives of \(r_{12}\) follow. The resulting analytic third derivatives allow global continuation by Taylor's formula with integral remainder on straight segments from the initial point. The circle field also extends, as it is Killing on the first round leaf. The pushforward identity for the original cometric proves full rank over this whole angular plane on the regular rectangle.

Thus the initial covectors for the continued meridian construction are analytic everywhere on that plane and invariant under all four \(2\pi\)-translations, by the periodicity of the position map and its derivatives. The complete flows extend the same periodicities and joint analyticity to **every** \(u,v\), including the corners.

Consider a corner at which \(\ell_i,m_j\) collapse, moving the meridian origins to that corner. We have \(f(y,0,0)=p\) independent of \(y\) by their independence. Its first derivatives \(A(y)=\partial_v f(y,0,0)\) and \(B(y)=\partial_u f(y,0,0)\) are vectors at \(p\). Then \(A\) is invariant in the \(m_j\) direction since \(f(y,0,v)\) is. In the \(\ell_i\)-direction \(A\) has pure frequency one. For \(u\) in the initial rectangle this is the derivative of the usual polar coordinate expression on the intrinsic round \(D_2\)-leaf at its wall, composed with the derivative of its immersion into \(X\). The identity \(\partial_{\ell_i}^2 A=-A\) continues in \(u\) to the corner, in local target coordinates since the base position at the wall is constant along \(\ell_i\). The field \(A\) is nonzero by the canonical one-form on the simultaneous meridian motions, for which the two momenta are one. Hence any period \(2\pi w\) of \(f\) along the angular plane has integral \(\ell_i\)-coordinate in the basis \((\ell_i,m_j)\). The symmetric argument for \(B\) proves integrality of the other coordinate. Thus **each** cross pair \((\ell_i,m_j)\) is a basis of the same angular period lattice.


### 18.3. The mixed coefficient is impossible

In the basis \((\ell_1,m_1)\), write \(\ell_2=(\pm1,b_0)\) and \(m_2=(a_0,\pm1)\). The cross-basis conditions and absence of parallel pairs give nonzero integers \(a_0,b_0\) with \(|a_0b_0|=2\). In particular one of their absolute values is one.

The meridian component of a Killing field on the round three-sphere, in its two-plane rotation angles, has Fourier weights only \((\pm1,\pm1)\). Pair the two-plane radial derivative with an ambient skew matrix. Diagonal rotation blocks contribute zero, and the off-diagonal block pairs one linear sine-cosine factor from each plane. Applied to the two Killing fields in §18.2, any nonzero Fourier term of \(c(y)\) must therefore have value of absolute size one on each of \(\ell_1,\ell_2,m_1,m_2\). This is impossible since one vector is a signed sum of the first basis pair and such a sum has even value. Hence \(c=0\).

Now (SG3) and the two Killing field descriptions give constant angular translations for \(D_u,D_v\). Indeed an angular field commuting with both distinct rotation squares in one Clifford family commutes with the two constant rotation fields themselves. Thus \(R=aP+bQ+R_0(y;\lambda)\). The pure angular cubic identity \(\{R_0,P\}=2D_v P'\) shows \(D_v=0\) by comparison of third and second pole orders. The analogous identity gives \(D_u=0\). Also \(R_0\) has constant coefficients by separately commuting with the squares of the two independent constant rotations. We conclude
\[
                         2K_1=a\,2K_2+b\,2K_3+R_0 .
\]
Both \(a,b\) must be positive, since a zero would put the support inside one of the two minimal supports, contradicting §13. Then \(B_1\) has generic rank four. Indeed the two independent positive angular polar directions at a corner dominate \(R_0\), and both meridian coefficients are positive. Analytic continuation of the regular rank identity back to the original chart suffices.


Thus \(X\) has compact universal cover by §2 applied to \(B_1\). Yet the two constant independent angular fields are now local Killing fields of the original metric. The sole original linear momentum has constant angular coefficients too, by its commutation with the Clifford squares. Both fields extend to the compact universal cover as in SB2. This contradicts the single linear direction at full phase rank. Indeed any global Killing field on the finite cover has conserved momentum, hence is constant as a momentum on each generic dense geodesic torus. Its cotangent flow preserves that Lagrangian torus, since the differential of its momentum annihilates the torus tangent. For a periodic Killing flow its action there commutes with the dense line and is therefore a translation, with rational angular velocity in period-normalized units. Evaluating the canonical one-form gives a linear combination of the actions. As in §10 one combination holds on an open chart, and a fiber-linear expression cannot use any nonlinear square root. General compact Killing flows lie in tori and are linear combinations of periodic generators. This proves the contradiction.


## 19. Two commuting positive norms in dimension four

The following obstruction does not require that the other sign roots be globally positive.

**Theorem SG.** A closed simply connected four-manifold cannot have two independent everywhere Riemannian cometrics with commuting positive norms \(J,J'\) whose flows on the slit cotangent bundle both have a common period individually.

Put \(E=\{J=1\}\). It is a simply connected seven-manifold by the three-sphere fibration. The two flows generate a two-torus \(T\), effective after removal of a finite kernel. Let \(f=J'|_E\). Reversal \(\iota\) preserves \(f\), acts by inversion on \(T\), and is free even modulo the \(J\)-flow. Indeed if \(\iota w=\Phi_J^s w\), the half-translate would be an actual fixed point of \(\iota\).

**Critical manifolds.** A critical point is precisely a point with circle stabilizer. If its value is \(b\), the stabilizer direction is \(J'-bJ\) by homogeneity. Its fixed component on the slit bundle is symplectic and homogeneous, and its intersection \(N\) with \(E\) is a contact manifold for the restricted tautological form. Indeed the radial field is tangent to the fixed manifold and transverse to the unit shell, so contracting its symplectic volume gives the contact volume there. In symplectic normal directions the Hessian of \(J'-bJ\) is a sum of nonzero signed rotation weights times two-plane metrics. This follows from the Hamiltonian equation for the linearized circle and an invariant compatible complex structure. Thus \(f\) is Morse–Bott with even index and coindex, and reversal is antisymplectic on the normal spaces. There are only finitely many critical components by the orbit slice theorem on the compact shell, or directly because each torus slice has finitely many stabilizer Lie algebras.

A minimum component and a maximum component are each unique. In the Morse–Bott filtration the absence of index-one handles means distinct components created at minima cannot join later. Apply the same to \(-f\). Each is preserved by reversal. Neither has dimension one, since then it would be a single \(J\)-orbit. Thus their dimensions are at least three.

### 19.1. No index two or coindex two

Use rational cohomology and take a finite approximation to the \(T\)-equivariant construction by
\[
            E_T=(E\times S^{2N+1}\times S^{2N+1})/T ,
\]
where \(N\ge4\) and the two auxiliary circles act freely by scalar multiplication. Conjugation on the two spheres lifts reversal to this space. It acts negatively on the two degree-two generators of the base \((\mathbb CP^N)^2\). Since \(H^1(E)=0\), the low-degree sequence of the fibration gives injection of these classes, and the quotient of \(H^2(E_T)\) by their span injects into \(H^2(E)\). On the latter reversal acts trivially by projection to the original manifold. Therefore
\[
                           \dim H^2(E_T)^-=2.                  \tag{SG4}
\]


Both base classes still inject over the minimum component \(N_-\). Indeed the only possible kernel in degree two is the transgression from \(H^1(N_-)\), whose two components are periods on the two orbit circles. This description follows by restricting the bundle to the projective lines in the base factors, whose clutching loops are the two circle actions. All these periods vanish. Each orbit direction on \(N_-\) is proportional to the \(J\)-flow, and for an invariant closed one-form \(\xi\), the value on the \(J\)-generator is constant. With \(\alpha\) the tautological contact form and \(\dim N_-=2l+1\), integration gives
\[
     \xi(X_J)\int_{N_-}\alpha\wedge(d\alpha)^l
                     =\int_{N_-}\xi\wedge(d\alpha)^l=0
\]
by Stokes, since \(l\ge1\). Averaging represents every class by an invariant form.

If there is an index-two critical manifold, choose the **last** critical level containing one. The negative two-plane bundle is canonically oriented by its symplectic structure. In the equivariant sublevel pair the relative class in degree two is its Thom class, by the Morse–Bott handle description. Its map into the cohomology of the upper sublevel is nonzero, since restriction back to its critical component is the equivariant Euler class. This is nonzero already over the connected stabilizer circle at a point by the nonzero rotation weight. In this finite approximation the test uses \((S^{2N+1}\times S^{2N+1})/S^1\), with the circle embedded as the connected stabilizer. Its degree-two cohomology contains the nonzero circle class by the circle bundle sequence and vanishing of the first two positive cohomology groups of the total space. The normal line has nonzero integer weight. Different components are distinguished by restriction. The Morse–Bott function on this approximation has precisely the associated normal bundles.

Reversal acts by negative permutation on these relative generators, since it reverses the symplectic orientation of a negative two-plane. Thus they supply a nonzero negative class on the upper sublevel vanishing at the minimum. Every later attachment has index at least four, hence restriction in degree two is an isomorphism. This contradicts (SG4) and injection of the two base classes at the minimum. Repeating for \(-f\) also excludes coindex two.


### 19.2. The minimum would be an impossible circle bundle

A nonextremal component would now have index and coindex at least four, impossible in dimension seven. The extrema each have dimension exactly three, since they have dimension at least three and codimension at least four. The inclusion \(N_-\to E\) induces an isomorphism on fundamental groups, because the only additional Morse–Bott attachment has index four. Thus \(N_-\) is simply connected.

On \(N_-\) the effective \(J\)-circle is locally free. Its orbit space is a compact orientable surface with finitely many cone points, as in §12.3. The induced reversal acts freely there, and pairs any exceptional orbits of the same isotropy order. But two exceptional orbits whose orders have a common prime divisor \(p\) contradict simple connectivity by the peripheral-loop argument of §12.3, using \(1,-1\) in \(\mathbb Z/p\) on those two punctures. Thus there are no exceptional orbits. We have an ordinary principal circle bundle over a simply connected surface, necessarily \(S^2\). The Euler number must have absolute value one by the homotopy sequence.

This contradicts the involution. The free involution downstairs is conjugate to the antipodal map, since its quotient surface has universal cover \(S^2\) and fundamental group of order two. Pick a section on a closed hemisphere and define the opposite section by reversal over the antipodal point. Their equatorial transition \(g:S^1\to S^1\) then satisfies \(g(-x)=g(x)\), because the lift is an involution and conjugates circle rotations to their inverses. Hence its winding number is even. This proves SG.

In the full phase problem a rank-four square on a four-manifold is everywhere elliptic by §2, since a typical compact regular leaf is open and closed. Moreover the universal cover is compact. Applying SG upstairs excludes two such squares.


## 20. The last ranks \(2,3,4\)

Use ranks \(2,3,4\) for \(B_1,B_2,B_3\), respectively. The third is everywhere elliptic by §2. By §16 the rank-three distribution cannot contain the rank-two one, since its projection modulo \(D_1\) has rank two. Both are minimal. The rank-three distribution contains the linear circle by ST, while the rank-two distribution is transverse to that circle. The following reduction starts in the rank-three leaves. An independent derivation from two-sphere coordinates gives the same final period obstruction in [the companion check](check-signs.md).

Choose a local transverse coordinate \(u\) for \(D_2\). Since \(B_1[du,du]\) is a positive function of \(u\) by characteristic transport, normalize it to one and transport leaf coordinates by \(B_1du\). Then
\[
              2K_1=p_u^2+P(u;y,\lambda),\qquad
              2K_2=G(y;\lambda).
\]
Indeed \(G\) is independent of \(u\) by the coefficient of \(p_u\) in the commutator, and \(P\) is a rank-one quadratic integral for the round three-sphere metric \(G\) at fixed \(u\). Its square root with a local sign choice is a Killing momentum. Involutivity of \(D_1\) forces the Killing line in the three-sphere to be independent of \(u\), by bracketing with \(\partial_u\). Two proportional Killing fields have constant ratio on the nonzero locus by the Killing equation. Thus \(P=a(u)Z^2\) for a fixed nonzero round Killing momentum \(Z\). The linear circle momentum \(\eta\) is also a fixed round Killing momentum, independent of \(u\) and commuting with \(Z\) by the two brackets. It is independent of \(Z\) since \(\eta\) is transverse to \(D_1\). In the round two-dimensional \(D_1\)-leaf the metric in the meridian and \(Z\)-flow coordinates is \(du^2+a(u)^{-1}dt^2\). Its positive constant curvature gives, after a shift,
\[
              a(u)=\alpha\csc^2(\beta u),\qquad
                 I(u)=-\alpha\cot(\beta u)/\beta,\quad I'=a
\]
with \(\alpha,\beta>0\).


Write \(2K_3=c p_u^2+2p_uD+R\) with \(D,R\) linear and quadratic in leaf momenta. Commutation with \(K_2\) forces \(c\) independent of \(y\), and \(D,R\) first integrals of the round metric. The other bracket gives \(c\) constant, \(D\) independent of \(u\), and
\[
  2K_3=c\,2K_1+2p_uD-I\{D,Z^2\}+R_0,\qquad
       \{R_0,Z\}=0,\qquad
       \{\{D,Z\},Z\}=-(\beta^2/\alpha)D .                       \tag{SG5}
\]
Indeed the term linear in \(p_u\) gives \(\partial_u R=ca' Z^2-a\{D,Z^2\}\). The constant term gives \(a\{R,Z^2\}=2Da'Z^2\). Insert the integral and use \(a'/a=2\beta^2 I/\alpha\). All the coefficients commute with \(\eta\).

These identities hold on the whole universal round cover of a fixed good \(D_2\)-leaf with \(u\) in a small interval. Continue the transverse covector \(du\) along the leaf on its simply connected cover. The normalization leaves only a sign choice. It defines the transverse direction \(B_1du\) along the whole leaf. Use the ambient \(K_1\)-geodesics from this analytically transported unit conormal to construct an analytic product map for small \(u\). It is a local diffeomorphism along the compact central leaf since the initial velocity is transverse. In the original chart this is the chosen coordinate transport, since the \(K_1\)-flow at \(\lambda=0,\ p_u=1\) is translation in \(u\). All identities continue, with \(Z,D\) extending as Killing fields and \(R_0\) defined by the displayed formula at the central leaf. There is no assumption that the special momenta used below lie on the original angular chart.


If \(D=0\), then \(Z\) is a further linear Killing momentum commuting with the original energy. As in §18.3 this contradicts the single linear direction, because \(B_3\) makes the universal cover compact. Suppose \(D\ne0\). In the two commuting copies of \(\mathfrak{su}(2)\) acting on the round three-sphere by left and right quaternion multiplication, a Killing field with both components nonzero has abelian centralizer. Since \(D,Z\) both commute with \(\eta\) but do not commute with each other, \(\eta\) must be a Hopf field in one copy. In its centralizer the other copy supplies an orthonormal constant-length Killing frame with momenta \(L_1,L_2,L_3\). By a rotation of the frame and (SG5) we can write
\[
          Z=s L_1+t\eta,\qquad D=d_0 L_2,\qquad
                       \{D,Z\}=d_1 L_3,\qquad s d_0d_1\ne0 .
\]
Indeed the negative nonzero eigenvalue of the squared adjoint removes both the central component and the parallel component of \(D\). The commuting independent fields \(Z,\eta\) span the two-plane rotation torus of the round three-sphere. Hence \(R_0=b\,2K_2+Q(Z,\eta)\) for a constant \(b\) and a constant quadratic \(Q\). To verify this, use the round meridian coordinates with these two rotations. The angularly invariant quadratic commutes with the round kinetic form. The one-meridian comparison of §11 forces the meridian coefficient to be constant, the mixed term to vanish, and the remaining angular correction to be constant.

Choose a point where the Hopf field \(\eta\) is orthogonal to the frame field of \(L_2\). Such points exist since in the opposite invariant frame the Hopf vector ranges over an adjoint sphere. Set \(L_1=L_3=0,\ L_2=l>0,\ p_u=p>0\). At this state \(J_1=p,\ J_2=l\) and \(dJ_1=dp_u,\ dJ_2=dL_2\). Since \(\eta=Z=\{D,Z\}=0\) as momentum values, (SG5) gives
\[
       J_3^2=cp^2+2d_0pl+b l^2,\qquad
       dJ_3=\frac{(cp+d_0l)dJ_1+(d_0p+b l)dJ_2}
                         {\sqrt{cp^2+2d_0pl+b l^2}} .
\]
The denominator is the norm of a positive definite quadratic, since the chosen momentum plane lies in one cotangent fiber. But the two Hamiltonian fields on the right are independent at this state and generate a locally free two-torus. The \(J_3\)-trajectory on this orbit is precisely their indicated constant combination, since all three flows commute. Its fixed period forces both coefficients to belong to fixed countable sets, using the finite stabilizer on each such orbit. Varying \(p/l\) continuously forces constancy, impossible for a positive definite quadratic. This excludes the last case.


## 21. Proof map and limits

Under the full phase hypotheses in dimension four, suppose the action ambiguity splits into sign lines. Bounded reached multiplicities suffice by RX2.

* Four nonlinear directions are impossible by VT, also by the all-nonlinear support bound in §16.2. Zero or one is the previous classification SB.
* With two nonlinear directions, ST reduces incomparable supports to two projected lines. Then SP and SM require \(d\ge5\). A strict nesting fails §11.3 and coincident supports fail §12.
* With three nonlinear directions, §15 excludes every projected line. In the remaining case each minimal support is simple and has rank two or three by §13. A rank-two support is necessarily minimal. By §16 it cannot be contained in a proper rank-three support, so all rank-three supports are minimal too. Repetitions of either rank are excluded by §§17–18. Section 19 allows at most one rank-four support. The only possible list is then \(2,3,4\), excluded in §20.

This proves the opening statement. The assumptions are on the classical full phase rank, gradient algebra and split-sign ambiguity in the QL setting. It does not follow from ordinary bounded spectral multiplicities alone. The four-dimensional statement classifies the ambient local models up to finite covers. It does not assert that arbitrary arithmetic choices in each model have bounded multiplicity, or that every finite observation detects their full phase dynamics. In higher dimensions one still has to handle families with at least three nonlinear directions and a projected rank of at least two.


## 22. A fifth-dimensional extension of SG

The same two-positive-norm obstruction holds on a closed simply connected **five**-manifold. More generally in every dimension at least four, a nonconstant comparison of two such commuting norms would have to have minimum and maximum manifolds of dimension at least seven on the unit shell.

Indeed §19.1 needs only simple connectivity, reversal acting trivially on \(H^2(E)\), and a minimum larger than a single orbit. These hold throughout this dimension range. The minimum \(N_-\) is simply connected, and \(H^2(N_-;\mathbb Q)\) has trivial reversal action, because every other attachment has index at least four and the corresponding restriction from \(E\) is an isomorphism through degree two. A three-dimensional minimum is excluded by §19.2 without any requirement on higher attachments other than their indices.

Suppose the minimum has dimension five. The locally free Reeb quotient \(B=N_-/S^1\) is a closed symplectic four-orbifold, and the induced involution is free there. The underlying space is an oriented rational homology manifold. In local charts the links are finite orientation-preserving quotients of three-spheres, which have the rational homology of three-spheres by averaging invariant chains. Rational cohomology of \(B\) is the same as that of the circle Borel construction, since its map to \(B\) has rationally acyclic fibers given by classifying spaces of finite stabilizers, locally over each rotation slice. Thus \(H^1(B;\mathbb Q)=0\), and \(H^2(B;\mathbb Q)\) has exactly one negative direction for reversal, from the circle class. This follows from the same low-degree sequence as (SG4), now for one circle and \(N_-\). Rational Poincaré duality gives \(H^3(B;\mathbb Q)=0\). Reversal preserves the symplectic orientation in dimension four. Its Lefschetz number on this compact triangulable space is therefore
\[
               2+\operatorname{tr}(\iota^*|H^2(B;\mathbb Q))
                         \ \ge\ 1 ,
\]
contradicting freeness. Apply the same argument at the maximum. In base dimension five the unit shell has dimension nine, and the missing coindex two forces the minimum to have dimension at most five. This proves the extension.
