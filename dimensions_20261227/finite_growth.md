# Sharp growth and covering bounds from finite observations

27 December 2026. The argument works at a single positive elementary length \(a\). In the smooth-source applications use a fixed reference metric and write \(t\) for the dimensionless time. Equivalently use metric \(R^2g\), heat time \(a^2\) and \(t=(a/R)^2\). All inequalities below concern one given space at the chosen time.

## 1. Local estimates without mass or volume regularity

Suppose \(P\) is a finite reversible chain with stationary masses \(\pi_x>0\). For \(q\) real probes \(F\) and a stationary step \(X,Y\) put
\[
 \xi=F(Y)-F(X),\quad m_x=E_x\xi,\quad M_x=E_x(\xi\xi^T).
\]
Assume
\[
 E\lambda_{\min}(M_X)\ge c t,\qquad E|\xi|^4\le C t^2,\qquad
                      E|m_X|\le C t. \tag{F1}
\]
Use **any** pseudometric \(\rho\) with \(E\rho(X,Y)^2\le C_\rho^2\). Examples are support graph distance, physical distance divided by the root-mean-square jump bound, and the probe pseudometric \(|F(x)-F(y)|/\sqrt t\). The last choice is valid by (F1). Write \(N_s(A)\) for the least number of closed radius-\(s\) balls covering \(A\), allowing arbitrary centers.

**Theorem F1.** Set \(H=t^{-1/2}\). For every \(r\ge1\), a set of centers of stationary mass at least \(c_*>0\) satisfies
\[
                         |B_\rho(x,r)|\ge c_*\min(r,H)^q . \tag{F2}
\]
If \(|F(x)-F(y)|\le L\sqrt t\,\rho(x,y)\), then for each pair \(1\le s\le r\) a set of centers of stationary mass at least \(c_{**}>0\) satisfies
\[
            N_s(B_\rho(x,r))\ \ge\
                   c_{**}\left(\frac{\min(r,H)}s\right)^q . \tag{F2a}
\]
The constants depend only on \(q\), the constants in (F1), \(C_\rho\) and, for (F2a), \(L\). In particular the estimate for probe-space covering requires no geometric assumption on the chain. It bounds **distinct evaluations on every indicated scale** within some probe balls. For an arbitrary microscopic metric (F2) needs no bound on probe oscillation over its balls. The sets of centers can depend on the radii. Neither a diameter bound, volume doubling, mass ratios nor a prescribed continuum point map is used.

Thus an upper \(C_0 r^n\) at a **single** radius \(1\le r\le H\) requires \(C_0\ge c_* r^{q-n}\). Likewise a covering upper \(C_0(r/s)^n\) requires \(C_0\ge c_{**}(r/s)^{q-n}\) under the conditions of (F2a). With \(q=d=4\) these are fourth-power obstructions. On a single finite system exponents with unrestricted constants are vacuous.

### Obtaining the input from a finite protocol

The following are sufficient, using [R2 and R3](../reconstruction_20261226/atomic_rank.md). They give (F1) in **every** matching realization for \(0<t\le t_0\). Their numerical bounds may also be used directly without a continuum.

1. The fourth-order trace test of R2 holds strictly on the smooth tuple. Record the static fourth tensor and fourth tensors with middle gaps 1 and 2, in addition to the band action. If the tuple's pair products belong to the band, the delayed entries follow. For a wider tuple select \(q\) coordinates by the principal-minor argument in Lemma R1, dividing the mean \(q\)-th eigenvalue bound by the number of choices. This selection can depend on the realizing chain. Every sufficiently high complete smooth band contains an appropriate tuple with \(q=d\).
2. Some \(q\) probes have independent differentials at a single point. For \(q\ge2\) use tensors through \(2q+2\) factors with gaps 0 and 1 as in R3. The case \(q=1\) follows from the trace test.

In the positive-gap variant R4 with its uniform return hypothesis use the fixed power \(P^j\) there, with \(jt\) as time. If \(P\) moves by one, \(P^j\) moves by at most \(j\). Constants may depend on this fixed \(j\). All these results refer to visible rank. In the [warped example](../reconstruction_20261226/atomic_rank_warped.md) the cost exponent is one on a four-dimensional manifold.

### Step A. Amplification without additional measured delays

For \(k\) steps write \(\xi^{(k)}=F(X_k)-F(X_0)\), \(m_x^{(k)}=E_x\xi^{(k)}\), \(b_x^{(k)}=\min_{|v|=1}E_x|v\cdot\xi^{(k)}|\). For \(kt\le c_0\) with a sufficiently small constant,
\[
 E b_X^{(k)}\ge c_1\sqrt{kt},\qquad
 E|m_X^{(k)}|\le Ckt,\qquad E|\xi^{(k)}|^2\le Ckt .
 \tag{F2b}
\]
Indeed the second bound follows by summing conditional drifts. For the third use reversibility and \(1-\lambda^k\le k(1-\lambda)\) on \([-1,1]\) in the quadratic form of the increment, separately for each coordinate. For the first subtract the conditional drifts from each step to obtain martingale differences \(\zeta_i\), partial sums \(T_j\). Jensen gives \(E|\zeta_i|^4\le C' t^2\). The identity
\[
 |T_j|^2=2\sum_{i\le j}T_{i-1}\cdot\zeta_i+\sum_{i\le j}|\zeta_i|^2
\]
and orthogonality of the scalar martingale differences in its first sum give, with \(U=\max_{j\le k}\|T_j\|_4,\ V=\|\zeta_1\|_4\),
\(U^2\le2\sqrt{k}\,UV+kV^2\). Hence \(E|T_k|^4\le C''k^2t^2\).

For any unit direction \(v=v(X_0)\), conditional variance would involve \(E|m_X|^2\). This quantity is \(o(t)\) uniformly here, since Jensen and interpolation give
\(E|m_X|^2\le(E|m_X|)^{2/3}(E|\xi|^4)^{1/3}\le C' t^{4/3}\).
Thus orthogonality and stationarity give
\[
 E(v\cdot T_k)^2\ge k(E\lambda_{\min}(M_X)-E|m_X|^2)\ge ckt/2 .
\]
Interpolating the second and fourth moments gives \(E|v\cdot T_k|\ge c_2\sqrt{kt}\). Returning the drifts costs at most \(Ckt\). Choose a minimizing direction separately at every starting site to prove (F2b). This use of \(P^k\) is internal to the proof. No entries at gap \(k\) need recording.

### Step B. A localized convex inequality with coarse representatives

Fix \(k\) and \(\delta\ge0\). Let a nonnegative cutoff \(\phi\) be supported where the \(F\)-values lie within distance \(\delta\) of at most \(N\) representatives in \(\mathbb R^q\). Put
\[
          b'_x=(b_x^{(k)}-|m_x^{(k)}|-2\delta)_+ .
\]
Then
\[
 E(\phi b')\le 4 N^{1/q}\left(
 E(\phi|m^{(k)}|)+\tfrac12 E|\phi(X_k)-\phi(X_0)|\,|\xi^{(k)}|\right).
 \tag{F2c}
\]

To prove it use the convex construction in [Lemma R1](../reconstruction_20261226/atomic_rank.md). A convex 1-Lipschitz \(U\) on \(\mathbb R^q\) has two subgradients separated by at least \(N^{-1/q}\) at each representative. For clarity, minimize over heights \(h_z\) the integral of \(\max_z(v\cdot z-h_z)\) against uniform probability on the Euclidean unit ball of slopes plus the mean of the heights. After translating the smallest height to zero the objective is coercive. Ties are null for distinct representatives, so the height equations assign each winning set mass at least \(1/N\). Each has diameter at least \(N^{-1/q}\). The convex conjugate of the maximum restricted to that ball has the winning sets in its subgradients.

At \(F(x)\) use a unit-ball subgradient \(p\) and choose a subgradient \(p'\) at a nearby representative \(z\) with \(|p'-p|\ge N^{-1/q}/2\). The supporting-plane deficit at \(F(x)\) of the plane from \(z\) is at most \(|p'-p|\,|F(x)-z|\) by the supporting plane at \(F(x)\). With \(\Delta=\xi^{(k)}\), this gives
\[
 U(F(x)+\Delta)-U(F(x))\ge
 p\cdot\Delta+\big((p'-p)\cdot\Delta-|p'-p|\delta\big)_+ .
\]
The conditional expectation is at least \(-|m_x^{(k)}|+N^{-1/q}b'_x/4\), using \(2E Y_+=E|Y|+EY\) for a real random variable. Multiply by \(\pi_x\phi_x\), sum and use reversibility of \(P^k\) to symmetrize the left side. Lipschitz continuity proves (F2c). The factor \(|p'-p|\) multiplying \(\delta\) avoids a loss growing with the number of representatives.

### Step C. An adaptive cover removing any doubling or logarithmic loss

For (F2) let \(Z\) be all sites, each representing itself, and use \(\delta=0\). For (F2a) let \(Z\) be a maximal set of sites with mutual distances strictly greater than \(2s\). Assign each site to one representative within \(2s\), and use \(\delta=2Ls\sqrt t\). In the second case \(\#(Z\cap B(x,r))\le N_s(B(x,r))\), because each radius-\(s\) ball contains at most one representative.

For \(M\ge1\), let \(E_M\) consist of centers with \(\#(Z\cap B(x,r))\le M\). In the second case suppose \(M^{1/q}\le r/(64s)\). Set \(K=64^q,\ R_i=16^{-i}r,\ M_i=M/K^i\). Start with \(E_M\) unresolved. At stage \(i\), all unresolved points have at most \(M_i\) representatives in their radius-\(R_i\) balls. Select the ones having at least \(M_{i+1}\) representatives in their radius-\(R_{i+1}\) balls and mark them resolved. Continue to the first \(i\) with \(M_{i+1}\le1\). At this last stage \(R_{i+1}\ge r/(16M^{1/q})\), so even in the second case all remaining points see at least their assigned representative. Thus the process covers \(E_M\).

At each stage take a maximal subfamily of that stage's selected points with mutual distances strictly greater than \(R_i/8\). At these centers \(z\) use cutoffs
\[
                 \phi_z(x)=\min(1,(2-8\rho(x,z)/R_i)_+).
\]
Their unit regions cover the points selected at this stage. Their positive supports have multiplicity at most \(K\). Indeed centers whose supports contain one point are within \(R_i/2\) of one another. Their disjoint radius-\(R_{i+1}\) balls, each containing at least \(M_{i+1}\) representatives, all fit in the radius-\(R_i\) ball of any of these centers, containing at most \(M_i\). Every cutoff sees at most \(M_i\) assigned representatives on its positive support, by the radius margin. For any two sites,
\[
 \sum_z|\phi_z(x)-\phi_z(y)|^2
                    \le 2K(8/R_i)^2\rho(x,y)^2.
\]
Use the one-step bound on \(E\rho^2\), then reversibility and the same spectral inequality as in Step A for each cutoff, to obtain
\[
 E\sum_z|\phi_z(X_k)-\phi_z(X_0)|^2
                      \le 128Kk C_\rho^2/R_i^2 .
\]
At most \(2K\) summands are nonzero for a pair. By Cauchy–Schwarz and (F2b), summing (F2c) over the stage gives the upper bound \(C_K M_i^{1/q}(kt+k\sqrt t/R_i)\). Summing over all stages costs a geometric series of ratio at most \(16/K^{1/q}=1/4\). We have proved
\[
                 E(\mathbf1_{E_M} b')\le
                 C' M^{1/q}(kt+k\sqrt t/r). \tag{F2d}
\]

For (F2) take \(k=1\). For (F2a) take \(k=\lceil C_L s^2\rceil\), with \(C_L\) large enough that \(2\delta\le c_1\sqrt{kt}/4\). If \(kt>c_0\), the desired bound follows from a count of one after decreasing constants. Otherwise shrink \(c_0\) so that \(E b'\ge c_1\sqrt{kt}/2\) by (F2b). Choose
\[
                  M=\varepsilon(\min(r,H)/\sqrt{k})^q
\]
with fixed \(\varepsilon>0\) sufficiently small. If \(M<1\) the result is immediate. Otherwise the second-case radius condition holds and (F2d) is at most \(c_1\sqrt{kt}/4\). Since \(E(b')^2\le E|\xi^{(k)}|^2\le Ckt\), the complement of \(E_M\) has stationary mass bounded below by a fixed positive constant. This proves (F2) and (F2a).

## 2. All centers and all covering scales under stronger observable identities

The following upgrade is useful when short polynomial heat identities hold. Denote by \(Z\) the evaluation vector in \(\mathbb R^b\) transported by the unknown common band equivalence. Assume its values are forced to lie on a fixed closed smooth embedded \(d\)-manifold \(S\subset\mathbb R^b\). This can follow from polynomial identities of zero squared norm. No inverse map from sites to continuum points is specified. Suppose every conditional step \(\eta=Z(Y)-Z(x)\) at \(z=Z(x)\) satisfies
\[
 |E_x\eta|\le C t,\qquad
 E_x[(v\cdot\eta)^2]\ge c t\quad (v\in T_zS,\ |v|=1),\qquad
 E_x|\eta|^4\le C t^2 . \tag{F3}
\]

**Theorem F2.** There exist constants \(L,c_0,C_0>0\) with the following property for all sufficiently small positive \(t\). Keep only support edges with \(|Z(y)-Z(x)|\le L\sqrt t\). In this subgraph, for every center \(x\) and \(r\ge1\), the image of its radius-\(r\) graph ball is \(C_0\sqrt t\)-dense in the following set, restricted to the component of \(Z(x)\) in \(S\) if \(S\) is disconnected,
\[
                    S\cap B_{\mathbb R^b}(Z(x),c_0 r\sqrt t).
\]
Consequently each original radius-\(r\) ball contains at least \(c\min(r,t^{-1/2})^d\) distinct values. If every support edge has evaluation displacement at most \(L'\sqrt t\), the original support graph metric satisfies
\[
 N_s(B(x,r))\ \ge\ c'\left(\frac{\min(r,t^{-1/2})}{s}\right)^d,
                 \qquad 1\le s\le r. \tag{F4}
\]
Here \(N_s\) is the minimum number of radius-\(s\) balls, allowing arbitrary centers. A uniform positive lower bound on nonzero transition entries gives such an \(L'\) by (F3).

**Proof.** Interpolation as above shows that \(E_x|v\cdot\eta|\ge c_1\sqrt t\). The first moment bound gives \(E_x(v\cdot\eta)_+\ge c_2\sqrt t\) for small \(t\). Discarding \(|\eta|>L\sqrt t\) costs at most \(C\sqrt t/L^3\). Thus a retained edge exists with \(v\cdot\eta\ge c_3\sqrt t\) in every tangent direction. For a target \(z_*\in S\) sufficiently close to \(z\), the unit chord \((z_*-z)/|z_*-z|\) differs from some unit tangent at \(z\) by \(O(|z_*-z|)\), uniformly by compact smooth embedding. Choose a fixed small chord radius to retain a positive projection \(c_4\sqrt t\) along the chord. If \(|z_*-z|\ge C_0\sqrt t\), with \(C_0\) sufficiently large, the squared-distance identity then decreases distance by at least \(c_4\sqrt t/2\) in one retained edge.

This proves the density claim **within the fixed small chord radius**. For larger radii, assume \(S\) connected. Join to any target by a curve of length at most a fixed constant times chord distance, using compact connected smooth embedding. Subdivide into pieces shorter than half the small chord radius, using the least integer number of equal length pieces. Repeating the local argument costs at most \(C|z_*-Z(x)|/\sqrt t\) steps when the initial chord exceeds the small radius, absorbing the bounded number of subdivision errors. Reduce \(c_0\) accordingly. For disconnected \(S\) the density claim uses the component of \(Z(x)\) only. The count and (F4) need only the local claim. Indeed a radius-\(u\) patch has volume \(\asymp u^d\) for small \(u\), and a graph ball of radius \(s\) has image in a Euclidean ball of radius \(L's\sqrt t\). Enlarge those balls by the density error and compare volumes. The count follows by using the density error alone. The small-time restrictions are uniform positive intervals. At larger prescribed times the count and covering bounds hold after reducing constants.

**Examples forcing (F3).** Take the first coordinate functions of a round sphere or all sine-cosine pairs of a square flat torus, at any fixed dimension. The equations of unit length for the sphere or each individual phase pair follow at every site from the static fourth tensor. Heat preserves the space of polynomials of degree at most two in those coordinates, by the spherical harmonic or Fourier decomposition. With \(J\) the transported evaluation of those polynomials, static fourth makes \(J\) isometric. For each such polynomial \(u\) the fourth tensors with central gaps 1 and 2 determine \(\|PJu-JH_tu\|^2=0\) by expansion. Thus the drift and second conditional matrix are the smooth ones, with leading terms \(O(t)\) and \(2t\,dZ\,dZ^T\) on the tangent image. The squared norm \(|Z|^2\) is constant. Consequently \(|\eta|^4=4(Z(x)\cdot\eta)^2\), and its leading term of order \(t\) vanishes because \(Z(x)\) is normal. This proves (F3) with no fourth conditional tensor assumption. The same argument works on any constant-radius smooth embedded image with these polynomial and locus properties. If the pair products are already in the band, static fourth and its action suffice on these examples.

The first conclusion of F2 allows arbitrarily tiny edge probabilities. They can put remote new points one step away, hence the extra Lipschitz assumption in the support-metric covering conclusion. The lower bound on distinct evaluations does not require it. The [finite lifts](finite_lifts.md) give matching exponents and show how extra microscopic growth, even fractional growth with point-separating observations, can remain invisible.
