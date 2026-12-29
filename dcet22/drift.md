# Complex pole tests for splitting in the original metric

## 1. Geometric and observational assumptions

Let \(M_0\) be a closed connected Riemannian manifold of positive dimension \(d\). Assume there is a smooth finite tuple \(u=(u_1,\ldots,u_d)\), with differential rank \(d\) at one point, whose components have finite trigonometric expansions on every complete geodesic, with a uniform finite bound on the number of terms. Real frequencies may depend on initial state. We call such scalar functions admissible in this chapter. They need not be eigenfunctions. By [GC](../dcet21/lead_calibration.md) the metric and these functions are analytic in a common atlas. The fundamental group is virtually free abelian. Work on a connected finite Riemannian cover \(M\) with \(\pi_1(M)=\mathbb Z^b\), lifting the tuple without requiring it to separate sheets.

The exact observation application is the one in [V](../dcet21/lead_valence.md). A complete finite Laplace band with gradient-algebra rank \(d\) somewhere supplies the geometric assumption if a single all-order comparison on positively separated sites has bounded jumps at infinitely many distinct common times or at a prescribed finite list of rational rank \(r>n\) in the proposed dimension \(n\). The second assertion alone leaves dimensions \(n\ge r\) open. All geometric tests below use that one smooth system. No atomic approximation or change of spacing is involved.

For a nonzero period class take its extremal closed representative \(\alpha\) normalized to unit norm and its dual \(V\) in the **original** Riemannian metric \(g\). Use \(\phi_s\) for the flow of \(V\). GC gives an analytic \(\alpha\), unit geodesic trajectories, a smooth action of the compact torus \(T\) that is the closure of this flow, and fixed finite lists of frequencies in
\[
      u_j(\phi_s x)=\sum_{\lambda} U_{j,\lambda}(x)e^{i\lambda s}.
                                                                     \tag{DF1}
\]
The list for each scalar function works for every \(x\). Its coefficients are analytic, by interpolation at finitely many fixed times. The same holds for every fixed gradient expression or additional admissible function by applying GC to the enlarged tuple and using the Poisson closure in its Section 2. We do not assert that translates by \(T\) of admissible functions stay admissible in the original metric.

Put \(C_s=\phi_s^*g^{-1}\), the pullback of the **contravariant** metric. The following test uses any one of the calibrated flows separately.

**Theorem DF.** Conditions 1 and 2 are equivalent, as are 3 and 4. The first pair implies the second. Section 3 gives a separate necessary and sufficient test using the intrinsic Killing equation along the leaves. [DC](drift_closed.md) gives another characterization using the original geodesic signals of a representative of the period class.

1. The period class has a parallel representative for the original metric.
2. The original \(V\) is Killing.
3. For a nonempty flow box of \(V\), \(C_s\) is a finite trigonometric sum in \(s\) on the box, with some fixed frequency list and analytic tensor coefficients.
4. For a nonempty open set of regular origins \(x\) of the lifted tuple, the meromorphic functions of complex \(s\) given by \(C_s(x)\) have no finite complex poles. It suffices to have this absence of poles on a dense subset of the open set.

The fourth test concerns scalar entries in a fixed frame at the **initial** point. The meromorphic continuations are described explicitly below. If 4 fails, then a genuine complex-time pole occurs over a dense set of regular origins, even though all the measured scalar signals are entire. Section 3 needs no pole hypothesis. A general implication from 4 to 1 is not assumed.

For all period representatives to be parallel, it suffices to pass condition 1, condition 2, or the strengthened sufficient tests below on \(b\) independent period directions. The resulting parallel forms are linearly independent everywhere since every nonzero parallel exact form on a compact manifold is impossible. Integration on the universal cover then gives its isometric splitting \(\mathbb R^b\times N\), with \(N\) closed simply connected, by [RA §6](../dcet21/rf_average.md) directly in the original metric. This statement does not require that the deck action on \(N\) be finite.

## 2. The meromorphic formula

The implications \(1\Rightarrow2\Rightarrow3\Rightarrow4\) are immediate once the meromorphic formula is established. For the first, a parallel representative has constant norm and minimizes the supremum norm in its class. Indeed its volume pairing with a cohomologous form equals its own squared norm since it is coclosed. Equality in the resulting Cauchy–Schwarz bound forces the same form, or use GC uniqueness. For the converse, a Killing field with closed dual has covariant derivative both symmetric and skew and is parallel.

In any fixed real analytic initial coordinates, let \(D_s=d_x(u\circ\phi_s)\), an ordinary \(d\)-by-\(d\) matrix. On a regular patch \(D_0\) is invertible. By (DF1), \(D_s\) is a matrix of finite sums of exponentials with analytic coefficients. The same holds for the gradient Gram matrix \(G_s=(\Gamma(u_i,u_j)(\phi_s x))\), by the finite-frequency closure in GC. The identity \(D_s C_s D_s^\top=G_s\) gives
\[
                   C_s(x)=\frac{\operatorname{adj}(D_s)G_s
                                   \operatorname{adj}(D_s)^\top}
                                 {(\det D_s)^2} .                  \tag{DF2}
\]
Initially this is a real-time identity off zeros of the denominator. All real zeros are removable since \(C_s\) is smooth there. The displayed expression gives a meromorphic extension in \(s\). Complex-time zeros of the denominator are not assumed to be regular coordinates.

It is enough to prove \(4\Rightarrow3\) on one possibly smaller box. We include a division argument to deal with incommensurable frequencies.

**Lemma DF2.** Let \(P_x(s),Q_x(s)\) be finite sums of real-frequency exponentials with fixed frequency lists and analytic coefficients on a connected open set of parameters, with \(Q_x(0)\ne0\). If \(P_x/Q_x\) is entire in \(s\) for a dense set of parameters, then on a nonempty open subset the ratio is a finite trigonometric sum drawn from one fixed list, with analytic coefficients.

Choose an open box where the nonzero frequency coefficients of \(Q\) do not vanish and write \(\rho\) for its highest frequency. Work first at a parameter with entire ratio. On each bounded imaginary strip this ratio is uniformly bounded. Indeed translate horizontally by arbitrary real numbers. On compact sets the translated numerators and denominators have convergent subsequences by compactness of their finite phase lists, and each limit denominator is a nonzero exponential polynomial because the moduli of all its nonzero coefficients stay fixed. Around any proposed limiting evaluation point choose a small disk on whose boundary that denominator has no zeros. The maximum modulus principle bounds the translated ratios inside the disk, contradicting an unbounded sequence. Toward either imaginary infinity a single extreme term of \(Q\) dominates all others, so the entire ratio satisfies \(|P_x/Q_x|\le C_x e^{L|\operatorname{Im}s|}\) for a common finite \(L\) depending only on the two frequency lists.


On any horizontal line sufficiently far into the lower half-plane, expand the reciprocal of \(Q\) by a geometric series after dividing by its leading term of frequency \(\rho\). This gives an absolutely convergent series for the ratio with frequencies of the form
\[
                   \lambda-\rho-\sum_{\beta<\rho}n_\beta(\rho-\beta),
                     \qquad n_\beta\in\mathbb N_0 ,
\]
where \(\lambda\) is a numerator frequency and \(\beta\) ranges over the lower denominator frequencies. There are just finitely many contributing terms above any fixed lower threshold. For each frequency \(\xi\) extract its coefficient by averaging the ratio times \(e^{-i\xi s}\) on this horizontal line. The same coefficient is obtained on every other horizontal line by integrating on a rectangle and sending the horizontal half-length to infinity. The vertical sides have bounded integral for any fixed pair of imaginary parts, independently of translation in the real direction. Sending the line to the appropriate imaginary infinity now makes the coefficient zero for \(|\xi|>L\). Thus only a finite list remains. Its coefficients are finite rational expressions in the original coefficients with powers of the single leading coefficient as denominator. They are analytic on the chosen box and give the full identity after cross multiplication on a dense set and hence on the box. Apply the lemma entrywise to (DF2). This proves \(4\Rightarrow3\).


## 3. A single cubic polynomial test on the original metric

Put \(E=\ker\alpha=V^\perp\) and consider the leaves with their induced metric. The second fundamental form, with either choice of sign, is the symmetric tensor \(S(X,Y)=g(\nabla_X V,Y)\) on \(E\). It is symmetric because \(\alpha\) is closed. The flow of \(V\) preserves \(\alpha,V\), hence sends leaves isomorphically to leaves as smooth manifolds. For \(s\in\mathbb R\), let \(F_s\) be half the quadratic cometric of the leaf metric pulled back by \(\phi_s\), a quadratic function on the bundle of leaf cotangent spaces \(E^*\). Write \(F=F_0\). Use \(\{\cdot,\cdot\}_E\) for the Poisson bracket on each leaf cotangent bundle.

**Theorem DK.** The following are equivalent.

1. The calibrated form \(\alpha\) is parallel.
2. On every leaf \(S\) is a Killing tensor of the induced metric.
3. The single cubic polynomial \(\{F,\partial_s F_s|_{s=0}\}_E\) vanishes identically.
4. All \(F_s\) Poisson commute with each other along the leaves.

These tests are local in the following sense. In 2 or 3 it is enough to have the identity above one nonempty open patch, by analyticity. In dimension \(d=1\) the conclusion is automatic. The test applies to irrational period classes as well as integral ones. In particular a conformal variation of the leaf metrics by a scale depending only on the calibration coordinate must be constant. More generally, a family of transverse kinetic energies built as constant-on-leaf linear combinations of fixed commuting quadratic first integrals cannot vary along the calibration at all.

**Proof.** In local coordinates \(y,q\) with \(dy=\alpha,\ V=\partial_y\) and \(q\) transported by \(V\), the metric has form \(dy^2+g_y(dq,dq)\). Thus \(\partial_y g_y=2S\) and \(\partial_y F_y=-S^{\sharp\sharp}\) evaluated as a quadratic polynomial on covectors. This identifies 2 with 3 by the geodesic equation for the leaf metric. Clearly 1 implies 4 and 4 implies 3. We give the remaining implications in detail.

The identity in 3 is transported by the action of \(\phi_s\) to \(\{F_s,F_s'\}_E=0\) for every \(s\). Write \(F_s^{(l)}\) for its \(l\)-th derivative in the flow parameter. Suppose all these brackets with \(F_s\) vanish through \(l=j\ge1\). Differentiating the last one gives
\[
                \{F_s,F_s^{(j+1)}\}_E=-\{F_s',F_s^{(j)}\}_E .
                                                                    \tag{DK1}
\]
The right hand side commutes with \(F_s\) by Jacobi. A derivative along the \(F_s\)-flow which is constant on each orbit and comes from a bounded function on that orbit must vanish. Here every \(F_s\)-orbit in \(E^*\) at fixed energy is complete and stays in a compact subset of the whole bundle. Indeed the smooth leafwise Hamiltonian vector field is defined globally on \(E^*\), and the energy shell is compact by positivity of the transverse cometric and compactness of \(M\). Thus \(F_s^{(j+1)}\) is bounded there. This proves the next bracket vanishes. Analytic continuation in the second time parameter now gives 4. This inference uses positivity and completeness, not a formal simultaneous diagonalization of tensors.

Assume 4. Fix any point \(x\) and any transverse cotangent vector \(p\in E_x^*\). The scalar \(W(s)=F_s(x,p)\) is analytic in \(s\) and is the restriction of a smooth function on the compact calibration torus to its dense one-parameter subgroup. If it is nonconstant, it has a strict isolated local maximum \(s_*\) on the real axis. Indeed by recurrence a lower value can be found on both sides of a larger one, and analyticity excludes an interval of maxima. We may arrange the initial point and all relevant motions to start over the regular locus of the tuple: nonconstancy is open in \(x,p\), so choose \(x\) regular. Along the calibration trajectory from \(x\), the regular determinant is analytic and nonzero at zero and therefore has isolated zeros.

Work on the local isometric unfolding \((s,q)\mapsto\phi_s(q)\), where \(q\) runs in the leaf through \(x\), with its possibly immersed manifold structure. Its spatial differential identifies the vertical space \(E\) isomorphically and sends \(\partial_s\) to \(V\). It is a local diffeomorphism everywhere. Its pulled-back kinetic energy is
\[
                           \tfrac12 P^2+F_s(q,p) .
\]
On an orbit of this Hamiltonian the transverse equations are the time-dependent Hamiltonian equations for \(F_{s(t)}\). Every \(F_a(q,p)\) with **fixed** \(a\) is constant along this transverse motion by 4. The transverse solution is complete for each bounded time interval of \(s(t)\), since it preserves \(F_0\) and the time-dependent vector field is smooth on its compact shell in the whole bundle. Thus the remaining equation is exactly
\[
                       \dot s=P,\qquad \dot P=-W'(s).
\]
Take an initial regular \(s_0<s_*\) sufficiently close to \(s_*\) and \(P_0=\sqrt{2(W(s_*)-W(s_0))}>0\), with transverse initial point \((x,p)\). Then \(s(t)\uparrow s_*\) and \(P(t)\to0\) in forward time. This follows by inverse quadrature since the positive difference vanishes to even order at least two. On the projected complete geodesic, \(P(t)\) equals \(\alpha(\dot\gamma(t))\). The projected initial state starts at a regular position and must be recurrent by [AS §2](../dcet21/audit_singular.md), using constant speed normalization and the compact finite cover. But \(P(0)>0\) and \(P(t)\to0\), a contradiction. This proves constancy of \(W\) for every \(x,p\), so \(V\) is Killing and the original closed form parallel. \(\square\)
