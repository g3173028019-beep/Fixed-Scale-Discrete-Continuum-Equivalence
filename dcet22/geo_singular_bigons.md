# A singular normal congruence and closure of the nonperiodic alternative

## 1. Statement

**Theorem NSB.** Under the rank-four-at-one-point and high-rank assumptions of [NSF](geo_singular.md), the reflected sphere cannot be nonperiodic on either \(S^4\) or \(\mathbb{CP}^2\). The projective case is therefore classified by [NSP](geo_singular.md). In the four-sphere case any finite example admits the periodic correction of [SP](sphere_periodic.md). This is a necessary reduction. No claim of roundness from periodicity alone is made.

By NSP it suffices to exclude the exceptional bigon in the second alternative of FL. Use \(E\) for its leaf-preserving mirror circle, \(b\) for its arclength angle of period \(2\pi\), \(2\pi R\) for its length, and \(s\) for the affine unit normal geodesic time. As in [NB1](geo_bigons.md) use the common normal period \(2\pi\) and write \(z=\cos s,\ x=\cos b\). Simplicity of the central geodesics, orthogonality and the half-crossing map in NB1 use only the conclusions of NSF, without separation of measured points. On the initial collar the reflected metric is \(ds^2+D(s,b)^{-1}db^2\) with \(D(0,b)=R^{-2}\). Write \(\mathcal B\) for the complexified invariant gradient algebra on the reflected sphere.

## 2. Normal jets at an entirely singular mirror

**Lemma NSB1.** Every \(f\in\mathcal B\) has meridian expansion \(f(s,b)\in\mathbb C(x)[z]\). Every coefficient is rational in \(x\) without poles on the real interval. On the mirror, the leading Taylor coefficients of all nonzero algebra elements are polynomials in \(x\). These leading coefficients include a nonconstant one.

The meridian signals are even in \(s\) and periodic with period \(2\pi\), by reversal at \(E\) and NB1. The uniform degree follows by Baire and analytic continuation of the coefficients over the compact angular circle as in NB. It remains to prove that each transverse Taylor coefficient of order \(2j\) at \(s=0\) is rational in \(\cos b\), without the total immersion used in NB §2. We use the jet-division mechanism of [GD §§2–3](../dcet21/geo_final_dynamics.md) on the reflected metric itself.

Take two real invariant gradient expressions \(u,v\) with independent gradients somewhere, and \(a=\det\Gamma((u,v),(u,v))\). On the unit tangent bundle form the scalar
\[
      h(y,\xi)=(\operatorname{Sym}\nabla^{2j}f)_y
                      [(g^{-1}-\xi\otimes\xi)^{\otimes j}] .
\]
This denotes complete contraction of the symmetric covariant tensor with \(j\) copies of the transverse cometric. At the unit velocity tangent to \(E\) this gives the desired normal derivative by the geodesic equation, since the normal space is one dimensional. On \(a>0\), the coordinate formula for covariant derivatives and the gradient inverse as in (V3) express \(a^m h\), for some fixed \(m\), as a polynomial in invariant gradient expressions and the velocities \(du(\xi),dv(\xi)\). It extends to every state by continuity. The gradient expressions on this surface are still invariant algebra members from the total space, since invariant gradients are horizontal and the metric extends over mirrors. Their signals have a finite frequency bound and analytic recurrences with only imaginary characteristic roots, by [RN §3](../dcet21/rf_null.md). All initial-state derivatives of each fixed signal along a fixed state are therefore exponential polynomials with imaginary frequencies, by induction on the differentiated recurrence. The same holds for time differentiation and products.

Use a unit state on \(E\) and vary the initial state in local coordinates. Take a lowest-order Taylor coefficient of \(a^m\) at that evolving state, as a function of the initial state, which is not identically zero in time. Some such coefficient exists at time zero because \(\pi:SS\to S\) is a submersion and \(a\) is nonzero analytic. All lower derivatives vanish identically on the trajectory. The same Taylor coefficient of \(a^m h\) is then the chosen denominator times \(h\) along the trajectory. Thus the desired \(h\) along \(E\) is a quotient of exponential polynomials in \(b\), possibly with polynomial factors in \(b\).

Every \(2\pi\)-periodic analytic function \(h\) of this form is rational in \(e^{ib}\). Indeed write \(A=hB\) with the two exponential polynomials and \(B\not\equiv0\). Substitute \(b+2\pi l\), \(l\in\mathbb Z\). Grouping frequencies modulo integers and comparing powers of \(l\) gives the same identities for the coefficients of each group separately, by independence of exponential polynomials on the integers with distinct characters. For one group and its largest nonzero denominator coefficient, these identities are products of a common exponential times Laurent polynomials in \(e^{ib}\). Terms of higher polynomial degree on the numerator side vanish identically by comparison from the highest exponent down. Cancelling that exponential proves the claim. Evenness under the other mirror \(b\mapsto-b\) gives rationality in \(x=\cos b\). This proves the rationality of the needed jets. Meridional finite Fourier inversion proves \(f\in\mathbb C(x)[z]\). Smoothness excludes any pole on the real \(x\)-interval.


To prove existence of a nonconstant leading coefficient let \(K=\mathbb C(z,x)\), \(E_0=\operatorname{Frac}\mathcal B\). Then \(K/E_0\) is finite by independent differentials. The valuation at \(s=0\) on \(K\) has residue field \(\mathbb C(x)\). The restriction to \(E_0\) cannot have residue field consisting only of constants. Indeed \(x\) is algebraic over \(E_0\). Divide a polynomial relation \(\sum_j a_j x^j=0\) by a coefficient of smallest valuation and reduce modulo positive valuation. Some coefficient is one and all are finite, so at least one is nonconstant. Hence some pair of algebra elements of the same order gives a nonconstant ratio of leading coefficients. Some real member has a nonconstant leading coefficient, by taking real or imaginary parts if necessary.

For a real member \(f\) of normal order \(k>0\), its leading coefficient \(f_k(b)\) has trigonometric square. To see this apply the contraction of [AG3 §6.1](../dcet21/audit_gd.md) on the full cotangent bundle of the reflected surface to \(f\). All base derivatives below \(k\) vanish identically along \(E\). The \(k\)-fold Poisson contraction of the \(k\)-th initial-state derivatives of \(f\circ G^t\) and \((X^k f)\circ G^t\), where \(X\) generates the kinetic flow, equals \(k!|\nabla^k f|^2\) at the endpoint. Indeed both scalar functions have vanishing lower jets along the orbit by time differentiation, so only linearized transport acts at order \(k\). Symplectic invariance gives the contraction at the target where the purely vertical derivative of \(X^k f\) is \(k!\) times the raised horizontal derivative. The left side is an exponential polynomial by the recurrence, and the right side is bounded, hence trigonometric. The gradient tensor has only the pure normal component \(k! f_k\). Consequently \(f_k^2\) is polynomial in \(x\) by reflection. As \(f_k\in\mathbb C(x)\), it too is polynomial by integral closedness. For order zero the assertion holds directly by restriction to \(E\). Complexification completes the proof. \(\square\)

## 3. Angular field, first twist and half-return

Let \(L_0\subseteq\mathbb C(x)\) be the field generated by **all meridian Fourier coefficients** of the invariant functions. We claim
\[
                    L_0=\mathbb C(\cos(m b)),\qquad
                   E_0(z)=\mathbb C(z,\cos(m b)),\qquad m=1\text{ or }2.
                                                                  \tag{NSB1}
\]
To see this first invert two independent invariant gradients on a generic patch. The Fermi cometric \(ds^2+D(s,b)^{-1}db^2\) in metric notation has \(D\) rational in \(z,x\). Its restriction at \(s=0\) is \(R^{-2}\), by the real collar. A conjugacy of \(K\) over \(E_0(z)\) on a generic patch is a complex local map \((s,b)\mapsto (s,b')\), preserving gradients and thus the meromorphic metric. This implies \(\partial_s b'=0\) and \(D(s,b')=D(s,b)(\partial_b b')^2\). At \(s=0\) the second equation yields \(\partial_b b'=\pm1\), so \(b'=\pm b+\delta\) for constant \(\delta\). The conjugacy preserves every meridian coefficient by analytic continuation. Lemma NSB1 gives a nonconstant polynomial in \(x=\cos b\) among their linear combinations. Preservation of this trigonometric polynomial implies \(\delta\) is real, by comparing absolute magnitudes of the opposite-frequency coefficients. The identical proof works for a conjugacy of \(\mathbb C(x)\) over \(L_0\), extending by fixing \(z\). Every such real germ identifies actual chamber points at generic small \(s>0\). By the AQ argument in [NSP §6.1](geo_singular.md), the resulting chamber symmetry preserves the two distinct side labels and acts on the circle \(E\) by the ordinary reflection \(b\mapsto-b\) and possibly \(b\mapsto\pi-b\). It follows that the only nontrivial possible conjugate of \(x\) is \(-x\), and it occurs simultaneously for the two fields. The asserted equality follows by separability and degrees.

The twist coefficient of (NB4) exists and is rational in \(e^{ib}\), by the proof in NB §3, which uses only the rational dependence and regularity of the chosen meridian and its local annulus. For the slow Hamiltonian \(A(b)q^{j+1}/(j+1)\) the measured signals now include the values \(f(s_0,b)\) at **all** fixed sufficiently small positive \(s_0\), because changing the section leaves the first twist unchanged. Its sample proof is the one in NB §3 and [ASJ2](../dcet21/audit_spherical.md). By interpolation they include all meridian coefficients. The variable \(X=\cos(m b)\) from (NSB1) is meromorphic along every such nonconstant limiting angular trajectory. Moreover some nonconstant polynomial in \(X\) is entire, by the nonconstant leading coefficient of Lemma NSB1, which is even in \(x\) when \(m=2\). Hence \(X\) is entire. The identity
\[
           (X')^{2l}=m^{2l}(1-X^2)^l A^2 E^{2l-2},
                    \qquad l=j+1,\quad E=A q^l\ne0
\]
has rational right side in \(X\), since the angular symmetries preserve \(A^2\). In the possible extra symmetry case the real chart action \(b\mapsto\pi-b\) is a local isometry on the collar and commutes with the return by geodesic uniqueness and continuation, choosing the actual chamber symmetry from AQ. The inverse quadrature proof of NB §3 thus applies at the two real ends \(X=\pm1\), giving a constant nonzero \(A\). If necessary to use a nonconstant slow trajectory, choose the initial angle off the proper zero sets of \(A\) and \(\sin(m b)\). In particular the half-return and first-integral arguments there prove
\[
                         \tau(b)=b+\pi
\]
and the same constant nonzero leading coefficient for every integral after subtracting its central value. In what follows we may use \((z,X)\) as the angular field coordinates since by (NSB1) these generate \(E_0(z)\).



## 4. Real conjugate meridians and the low-degree integral

Count the projective conjugates of \(ds\) in \(K_0=E_0(z)=\mathbb C(z,X)\) over \(E_0\) by \(N\). In this section the momentum notation is \(P=p_s,\ T=p_b\). The arguments of [NP §§3–4](geo_poles.md), [NSP §6.1](geo_singular.md) and [NB §4](geo_bigons.md) give a real-analytic homogeneous first integral \(J\) of even degree \(q\le6\) on the reflected sphere. In independent invariant coordinates its coefficients are rational over \(E_0\). It vanishes on the meridian directions and has first angular term \(cP^{q-k}T^k\) with \(k\ge2\) even and \(c\ne0\) constant by Section 3. Here are the precise dependencies.

* NSF gives the rank-two frequency lattice on a maximal analytic patch in the nonperiodic case. The two finite Galois invariants of NP then descend to degrees two and \(l\le6\), even. If both were constant on unit velocities, all generic frequencies of the corresponding finite tuple would be fixed. Vandermonde inversion of the tuple at a given ordinary meridian point then bounds all its fixed-order geodesic jets in initial-state coordinates uniformly in time. Local inversion at a regular meridian return contradicts the nonzero twist of Section 3. Thus some integral is nonscalar.
* Subtracting its value on the central family at unit energy times the appropriate power of squared speed makes it zero there. Section 3 gives the first nonzero constant coefficient. The reflection reversing \(b\) forces the angular power even. The projective radial line is defined over \(K_0\) since it is the direction of \(dz\) in coordinates of two independent invariant expressions. Every conjugate therefore has the same multiplicity \(k\), giving \(Nk\le6\).

A real alternate projective line over a generic real collar point has a real normalized covector \(\alpha=ds'\). The analytic geodesic identities are
\[
                f(\exp_q(t\alpha^\sharp))=F_f(\cos(s'+t),X'),
                   \qquad F_f\in\mathbb C(X)[z],                  \tag{NSB2}
\]
with \(X'\) the conjugate of \(X\). By generic rank and the reality argument of NP, \(s'\) is real. The field identification of Section 3 makes \(X'\) real as well. We claim \(-1<X'<1\). Indeed vary the meridian geodesic in the putative conjugate coordinate \(X'\). Its real Jacobi field has squared norm \(1/(m^2(1-X'^2) D(s',X'))\), by the meromorphic isometry of conjugate charts. The squared norm continues to the time \(s'=0\) by real analyticity of the complete geodesic and its Jacobi field, using the same cleared-denominator argument as NSP. Since \(D(0,X')=R^{-2}\) at a generic argument, the claim follows as in (NSP1). Consequently the conjugate gives a real point of the orbit chamber, obtained by a real normal geodesic from \(E\), with the same invariant values as the starting point.

By AQ the induced real chamber symmetry preserves the two labeled mirrors and the normal congruence of \(E\). A generic point in a sufficiently small collar has just one such projective normal line by the two crossings of Lemma NB1 and compactness of the central torus. Thus the only real conjugate direction in that collar is the original one. This proves \(N=1\) or \(3\).

## 5. Three sheets without arbitrary Hessian data

Suppose \(N=3\). Normalize \(J\) by its leading coefficient. Then \(q=6\) and \(k=2\). As in NB §5 we have
\[
                   J=I^2,\qquad I=T(P^2+B PT+C T^2)
\]
on the whole collar, with \(B,C\) real analytic. The cubic is a first integral, \(B=0\) on \(E\) and \(C=C_0\) constant there, since the tangent unit velocity follows the same geodesic circle. Put \(D_0=R^{-2}\). As in NB, \(C_0\ge0\) by generic nonreality of the extra roots, and \(C_0\ne D_0\) since otherwise the holomorphic cubic part of \(I\) vanishes identically on the collar, making the alternate directions null generically.

The main substitute for the positive Hessian used in NB is a metric invariant of the first integral itself. Let \(V\) be vertical differentiation along the circle of real unit momenta with signed angle speed one, extended to its complexification by the cometric. Define
\[
                        W=\tfrac12 V^2 J
\]
on directions where \(J\) has a double zero. This expression is independent of the orientation choice. In independent invariant coordinates it is rational in metric entries and \(J\), since the two appearances of a rotation by \(\pi/2\) remove the square root of the metric determinant. Equivalently it is half the fiber Hessian of \(J\) on a unit perpendicular direction, since the first derivative there vanishes. At a meridian \(P=1,T=0\) it equals \(1/D(s,b)\). Therefore on a generic alternate sheet one has the identities
\[
        W=D(s',X')^{-1},\qquad
          W\,\Gamma(X',X')=m^2(1-X'^2),\qquad \Gamma(s',X')=0 .  \tag{NSB3}
\]
These hold by field conjugacy. All generic identities in this proof can be interpreted after clearing denominators, so no real regularity is assumed for the meridian at a complex angle.

On \(E\), an alternate unit covector satisfies \(T^2=(D_0-C_0)^{-1}, P^2=-C_0/(D_0-C_0)\). At these covectors
\[
                          W=4P^2/D_0.                             \tag{NSB4}
\]
Indeed the vertical derivative of \(I\) evaluated using \((VP,VT)=(-\sqrt{D_0}\,T,P/\sqrt{D_0})\) is \(2P T^2(C_0-D_0)/\sqrt{D_0}=-2P/\sqrt{D_0}\). Squaring gives the displayed equality.

Both alternate unit directions admit analytic branches near every generic point of \(E\), even if \(C_0=0\). In that case the discriminant factor \(C-B^2/4\) is nonnegative on the collar by generic nonreality. It vanishes along \(E\) and has a fixed even order there on small generic arcs, so it has analytic square roots on them. In the other cases each root is simple as a root of the quadratic factor. The resulting unit branches are closed by generic conjugacy and analyticity. Choose \(s'\) by integrating one, fixing its constant by continuation from a generic conjugate. Its restriction to \(E\) is \(Tb+\delta\) with \(T\ne0\). As in [NB §5](geo_bigons.md), \(e^{is'}\) is algebraic over \(\mathbb C(e^{ib})\) on this arc by clearing the equation for \(\cos s'\) and removing common powers of \(z-1\) before restricting to the mirror. Hence \(T\) is real rational by shifting \(b\) through all its periods. This excludes \(C_0>D_0\).

The function \(X'\) extends holomorphically near each point of any such analytic branch. Indeed it is meromorphic by \(K_0=E_0(z)\). For every member of \(\mathcal B\) its meridian Fourier coefficients evaluated at \(X'\) are holomorphic there by (NSB2), using the analytic unit covector and the finite initial jets. More explicitly, invert the Vandermonde at time zero, then remove the nonzero factors \(e^{ij s'}\). All fixed meridian Taylor coefficients at time zero **on the mirror of origin** are fixed linear combinations of these Fourier coefficients. In particular the nonconstant polynomial of Lemma NSB1 evaluated at \(X'\) is holomorphic. This proves the assertion by integral closedness.

If \(C_0=0\), \(W=0\) along the arc by (NSB4). The second identity in (NSB3) gives \(X'=\pm1\) there. Then \(D(s',X')\) is finite at generic points of the arc. In fact the two real mirror values \(X'=\pm1\) have regular \(D\) throughout the real initial collar, so are not fixed angular divisors of its reduced denominator. Since \(s'\) varies affinely with nonzero derivative, the remaining denominator can vanish only at isolated points. This contradicts \(WD(s',X')=1\).

Suppose \(0<C_0<D_0\). The unit branch is now simple and one can continue it in a thin neighborhood along any number of turns around \(E\), on its universal covering if necessary. Every real invariant has a real signal near time zero on this branch at a real point of \(E\), since its tangential velocity is real and its normal velocity purely imaginary, so conjugation agrees with reflection in \(E\). There is a nonconstant signal at a generic such point. If some \(f(0,b)\) is nonconstant, use its first derivative in the nonzero tangential direction. Otherwise choose an element with nonconstant leading coefficient of positive order \(l\) from Lemma NSB1. At a generic point its \(l\)-th derivative along the branch is nonzero since the normal velocity is nonzero and the earlier jets vanish along \(E\). Comparing opposite Fourier coefficients in (NSB2) at such a point gives \(\operatorname{Im}s'=0\). This comparison uses the analytic continuation of the coefficient products; even if the chosen \(X'\) lies at an exceptional zero of a rational denominator, the shifted Fourier coefficients extend by the jet argument. The equality of the two unshifted coefficients is an analytic identity. Thus \(s'\) varies through every real value as we trace \(E\) repeatedly with the chosen primitive.

Consider a point of the arc with \(s'=0\) after a sufficient number of turns. By (NSB4) \(W=4P^2/D_0<0\). Put \(X'_0=X'\) at that point. If \(X'_0=\pm1\), the angular coordinate has a real mirror lift and the function \(D\) is analytic there with value \(D_0\), by the real collar and the reflection in that mirror, or by the regular angular coordinate when \(m=2,\ X'=-1\). This contradicts (NSB3). If \(X'_0\ne\pm1\), then (NSB3) and the eikonal identity show that \(ds'\) and \(dX'\) are independent. Thus \((s',X')\) are honest holomorphic coordinates there. The first identity of (NSB3) then gives \(W=D_0^{-1}\) on \(s'=0\), since it holds there at generic nearby values of the free complex coordinate \(X'\) by rational continuation and extends by continuity. This is again impossible. All three-line cases have been excluded.


## 6. One remaining line

Now \(N=1\), so over a generic real collar point every conjugate line is radial. Section 4 shows every actual conjugate has real \(s',b'\) there, and it represents a chamber symmetry of the original normal point. In particular the hitting times of \(E\) agree, yielding \(s'=\pm s+j\pi\) for some integer \(j\). The original \(X=\cos(m b)\) is insensitive to any real symmetry preserving the labels of the two mirror circles and the side of the initial collar after reflection in \(E\), by the choice of \(m\). The normal return map \(b\mapsto b+\pi\) gives
\[
                      (z',X')=(-z,(-1)^m X)\quad\text{or}\quad (z,X)
\]
as the possibilities. Thus \(z^2,X^2\in E_0\), with \(zX\in E_0\) when \(m=1\), and \(X\in E_0\) when \(m=2\). The last two conclusions use separability or invariance under all conjugate embeddings. In particular the field contains a rational angular test with nonzero derivative in \(b\) at every finite nonreal angle and generic \(s\).

Apply [NB §7](geo_bigons.md) with that angular test in place of \(zx\). Both moving and fixed complex angular poles of \(D\) are excluded, since all roots of \(\sin(m b)\) lie at real angles and the initial collar is regular. Hence \(D\) is Laurent in \(e^{ib}\) over \(\mathbb C(z)\). By interpolation its coefficients extend holomorphically to \(s=0\), with limiting coefficient \(D_0>0\) in degree zero and zero in every other degree. As in NB, a proposed finite angular pole of any \(f\) is excluded by a transverse complex meridian-near geodesic, since every such \(f\) is polynomial in \(z\) with coefficients rational in \(e^{ib}\). Then GP excludes positive angular degree for \(D\). This would give a local rotation on an open collar. The reflected sphere is analytic, complete and simply connected, hence has an infinite group of isometries by analytic continuation of local isometries. Apply ASR, case 3, to contradict nonperiodicity. This proves NSB. \(\square\)

## 7. Scope

The argument eliminates the last alternative of the **nonperiodic reflected flow** under maximum gradient rank four at one point. All references to periods, Fourier tests and angular analytic continuation concern the declared high-rank protocol. None excludes a prescribed finite list in dimensions at least its rational rank. The comparison does not require a specified position correspondence, regularity of evaluation on the exceptional geodesics or a limit of the elementary spacing.
