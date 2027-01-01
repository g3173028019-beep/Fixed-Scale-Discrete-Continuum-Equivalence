# Recovering a map from one scalar function

One continuous probe, fixed independently of the map, suffices to identify every analytic surjection on a given compact connected analytic manifold. The discounted sum is observed up to an unknown smooth change of vertical coordinate, additive Hölder error and bi-Hölder changes of the state coordinates. The measurement uses one value at each initial state. It does not require the function values along a chosen dense orbit or the ability to switch probes.

The tradeoff is precise. The probe is deliberately rough and contains a countable dense set of distinct local signatures. Their positions are recovered, not supplied. The probe is chosen once. The recovered propagation of the signatures, and hence the dynamics, is forced by the resulting scalar function. No claim of a preferred scalar function supplied by a bare dynamical system is involved.

## 1. One fixed continuous probe

Let \((X,d)\) be a compact metric space. Fix any countable dense sequence of distinct points \(p_1,p_2,\ldots\) and use \(a_i=2^{-i}\). For \(h>0\) put
\[
 L(h)=\log(e+\log^+(1/h)),\qquad
 \omega_i(h)=\frac{2+i^{-1}\sin(i\log L(h))}{L(h)},
 \qquad \omega_i(0)=0.
\]
Set
\[
 \phi(x)=\sum_{i\ge1}a_i\omega_i(d(x,p_i)),\qquad
 W(x)=\sum_{n\ge0}\lambda^n\phi(T^n x),\qquad 0<\lambda<1 .
\]
Both series converge uniformly to continuous functions for every continuous \(T\). The observed scalar is
\[
                          F(x)=H(W(x))+E(x),                        \tag{S1}
\]
where \(H\) is any \(C^1\) diffeomorphism on a neighborhood of the range, possibly decreasing, and \(E\) is any Hölder function of positive order. One may also add such an error before applying \(H\).

**Theorem S1.** Let \(X\) be a connected compact real analytic manifold of positive dimension without boundary, with any smooth Riemannian metric. For every real analytic surjection \(T:X\to X\), the single function (S1) determines \(T\) and, unless \(T\) is the identity, \(\lambda\). The point list and \(H,E\) need not be supplied. All reconstruction steps commute with bi-Hölder homeomorphisms of the state coordinates. Thus two measurements agreeing after such a coordinate change force that change to conjugate the maps.

More generally the result holds for a Hölder self-map of a compact metric space under these three assumptions.

1. The image of every nonempty open set has nonempty interior.
2. For every \(N\ge1\) and \(x\in X\), there exist \(c,q>0\), depending on \(x,N\), such that
\[
           \sup_{d(x',x)\le h}d(T^N x',T^N x)\ \ge\ c h^q
\]
for all sufficiently small \(h>0\).
3. Points with infinite forward orbit are dense, or \(T\) has finite order \(m\) with points of exact period \(m\) dense.

The metric assumptions allow arbitrary bounded distortion of the radii by powers. They do not require invertibility of \(T\). In particular singular derivatives and finite-order critical points are permitted.

## 2. Extracting the visits

For \(s\in[0,2\pi]\) let \(h_k(s)\) be the small positive radius satisfying \(\log L(h_k(s))=2\pi k+s\). Observe the local oscillation
\[
       B_x(s)=\lim_{k\to\infty}L(h_k(s))
             \sup_{d(x',x)\le h_k(s)}|F(x')-F(x)| .
\]
The result is
\[
 \begin{split}
 B_x(s)&=b(x)\sum_{i\ge1}a_i
                  \left(2+\frac{\sin(i s)}i\right)R_i(x),\\
 b(x)&=|H'(W(x))|,\qquad
 R_i(x)=\sum_{\{n\ge0:T^n x=p_i\}}\lambda^n .
 \end{split}                                                        \tag{S2}
\]
Thus the entire matrix of discounted visits is recovered up to one unknown continuous positive multiplier per row.

**Proof.** For every \(i\), \(\omega_i\) is increasing up to one and constant afterwards. Its derivative with respect to \(L\) has numerator \(\cos(i\log L)-2-i^{-1}\sin(i\log L)\) over \(L^2\), strictly negative. Uniformly in \(i\),
\[
 |\omega_i(u)-\omega_i(v)|\le C/L(|u-v|),\qquad u\ne v .
\]
For small \(\delta=|u-v|\), if the smaller argument is at most \(\sqrt\delta\), bound both values using \(2\sqrt\delta\). Otherwise the derivative in distance is at most \(4/\sqrt\delta\) along the interval, including the one-sided bounds at one. This gives the claim.

Write \(d(Tx,Ty)\le C_0 d(x,y)^\beta\), \(C_0\ge1\), \(0<\beta\le1\). Then \(L(d(x,y))\le L(d(Tx,Ty))+C_1\), with the right side interpreted as infinite at a collision. This follows by taking logarithms twice. Hence the normalized oscillation at radius \(h\) of the term with indices \(i,n\) is bounded by
\[
                             C a_i\lambda^n(1+C_1 n).
\]
This is summable. It suffices to prove the formula for any fixed finite rectangle of indices and then let it increase.

If \(T^n x\ne p_i\), the radial function is Lipschitz near the relevant positive distance and \(T^n\) is Hölder, giving normalized variation tending to zero. At a hit, its value at \(x\) is zero and every variation is nonnegative. For any fixed \(c,q>0\),
\[
      L(c h^q)=L(h)+O_{c,q}(1),\qquad
      L(h)\omega_i(c h^q)=2+i^{-1}\sin(i\log L(h))+o(1).
\]
The Hölder upper bound and monotonicity of the modulus give the required upper bound at every hit. For a simultaneous lower bound choose \(N\ge1\) beyond the last selected iterate. By assumption 2 there is \(x'\) in the \(h\)-ball with the \(N\)-th displacement at least \(c h^q\). Applying the upper Hölder bounds for \(T^{N-n}\) backwards as inequalities gives a lower bound by a fixed positive power of \(h\), times a constant, for every earlier displacement. Thus the same \(x'\) realizes all hit contributions to leading order. This argument avoids assuming that the expanding directions of different iterates agree.

The tail estimate proves (S2) before the vertical change. Uniform continuity, first-order expansion of \(H\), and \(L(h)h^\gamma\to0\) for each \(\gamma>0\) prove it as stated. Replacing the domain ball by the image or preimage under a bi-Hölder homeomorphism sandwiches it between two balls with radii comparable to powers of \(h\). The two normalized limits agree by the displayed slow variation. This proves coordinate covariance.

## 3. Removing the unknown row factor

Fourier integration gives observable functions
\[
        Q_i(x)=\frac{i}{\pi a_i}\int_0^{2\pi} B_x(s)\sin(i s)\,ds
                                      =b(x) R_i(x) .                \tag{S3}
\]
The weights may be known only up to a common positive scalar. Define an upper envelope followed by a lower envelope
\[
 \begin{aligned}
 U(x)&=\lim_{\delta\downarrow0}
                \sup_{d(y,x)<\delta,\ i\ge1} Q_i(y),\\
 V(x)&=\lim_{\delta\downarrow0}\inf_{d(y,x)<\delta} U(y).
 \end{aligned}
\]
Then \(V(x)=C b(x)\) with the same constant \(C>0\) at every point.

In the infinite-orbit case, \(U(x)\ge b(x)\) since \(Q_i(p_i)\ge b(p_i)\) and the centers are dense. If \(x\) has infinite forward orbit, the first \(N+1\) images of every nearby \(y\) are pairwise distinct. Thus \(R_i(y)\le 1+\lambda^{N+1}/(1-\lambda)\) for all \(i\). Letting \(N\to\infty\) gives \(U(x)=b(x)\) on this dense set. Continuity gives \(V=b\) everywhere.

In the finite-order case, every tag visits itself at times divisible by \(m\). Thus \(U(x)\ge b(x)/(1-\lambda^m)\). Near a point of exact period \(m\), the first \(m\) iterates are distinct, then repeat, giving equality there. Now \(V=b/(1-\lambda^m)\) everywhere. One need not tell the two cases apart to perform the reconstruction.

## 4. Recovering the first step

Set \(J_i=Q_i/V\). Each \(J_i\) has a unique maximizer, precisely \(p_i\). Indeed if the first hit of \(p_i\) from \(x\) occurs at time \(n\), then \(R_i(x)=\lambda^n R_i(p_i)\). Without a hit it is zero. The ratio to the maximum therefore gives the discount to the first hitting time.

If all columns vanish outside their maximizers, \(T\) is the identity. Otherwise
\[
              \lambda=\max_{i,\ x\ne p_i}
                                    \frac{J_i(x)}{J_i(p_i)} .
\]
To see both assertions, the nonfixed locus \(M=\{x:T(x)\ne x\}\) is open. For every nonempty open \(O\subset M\), the image \(T(O)\) has interior and contains a tag. Thus points in \(M\) mapping in one step to a tag are dense in \(M\). At exactly these points for that tag the ratio equals \(\lambda\). The corresponding pairs \((x,p_i)\) give the graph over a dense subset of \(M\). Take its closure, then set \(T(x)=x\) outside the closure of its domain. This recovers the map everywhere by continuity. For the identity, \(W=\phi/(1-\lambda)\), so vertical scaling really does lose the discount.

For an analytic surjection every iterate is nonconstant. The full-rank locus is dense, since a full-rank point exists by Sard's theorem and the analytic Jacobian cannot vanish on an open set without vanishing identically. Local invertibility there gives assumption 1. At every point each nonconstant analytic iterate has a first nonzero term of finite order in local coordinates. A direction detecting that term proves assumption 2. If two powers agree as maps, surjectivity gives finite order. Otherwise delete all coincidence sets of iterates. They are closed and nowhere dense by analyticity, leaving dense infinite orbits. In the finite-order case the same argument gives dense points of full period. This proves S1.

## 5. What this measurement does and does not identify

The logarithmic oscillations were deliberately placed in \(\phi\). Already at time zero they prevent local Hölder continuity at every tag, so the function has no nonempty open region of Hölder regularity. The experiment uses no hypothesis of positive entropy. It can also tell a zero-entropy map from a positive-entropy one by recovering the map itself. The individual lack of smoothness is not evidence for chaos. The same construction with \(T\) the identity makes this explicit.

The measurement is intrinsic in the limited sense that its recovered graph is independent of the dense center sequence and equivariant under coordinate changes. Choosing any one center sequence canonically would conflict with the symmetry obstruction in [W7](weierstrass.md). The function is measured on the state space, with arbitrary initializations available. A stationary distribution of its values would discard this information. The proof is an exact identifiability result, with no numerical stability for extracting the arbitrarily fine oscillations.

## 6. A single binary probe and one step suffice on analytic manifolds

There is a quite different way to dispense with the entire discounted series. It uses analyticity more strongly. The measured bit must remain attached to its **initial state**.

**Theorem S2.** Let \(X\) be as in S1, with normalized smooth positive volume \(\nu\). There is a single open set \(A\subset X\), \(0<\nu(A)<1/2\), chosen independently of the dynamics, such that for any two analytic surjections \(T,S:X\to X\),
\[
             T^{-1}A=S^{-1}A\pmod{\nu}
                          \quad\Longrightarrow\quad T=S .         \tag{S4}
\]
Thus one bit read after one tick from almost every initialized state determines the map. One can implement the bit as positivity of a fixed nonnegative \(C^\infty\) probe. Alternatively read the same bit at times zero and one, in which case its defining set need not be supplied. The latter two-time experiment determines the dynamics up to analytic conjugacy under analytic changes of the state coordinates.

**Construction.** In a coordinate ball choose a compact perfect nowhere dense set \(K\) of positive volume, for instance a product of positive-length Cantor sets. Choose pairwise disjoint closed coordinate balls \(\overline B(p_i,R_i)\) outside \(K\) in the chart, with total volume less than \(1/2\), diameters tending to zero, and with the accumulation set of their centers exactly \(K\). To do this cover \(K\) by finer and finer finite nets and, near each net point, choose a new center outside \(K\) and all earlier closed balls. This is possible since finitely many earlier balls are positively separated from \(K\). Choose radii at step \(i\) small enough to keep disjointness and volume below \(2^{-i-2}\).

Fix pairwise distinct \(b_i>1\). Inside the \(i\)-th ball put alternating open spherical shells in \(A\) with boundary radii
\[
                        r_{ik}=R_i\exp(-b_i^k),\qquad k\ge1.
\]
Explicitly take \(r_{i,2j}<|x-p_i|<r_{i,2j-1}\) for every \(j\ge1\), and no other points. The set is open and has positive measure. On any smooth manifold an open set is the positivity set of a smooth nonnegative function. Here take a countable cover of \(A\) by relatively compact balls in \(A\), sum nonnegative bumps positive on these balls and supported in \(A\), and scale the \(i\)-th bump to have \(C^i\) norm at most \(2^{-i}\).

**A local rigidity property of \(A\).** Let a local smooth diffeomorphism \(f:U\to V\) satisfy \(1_A=1_A\circ f\) almost everywhere on \(U\). Then \(f(p_i)=p_i\) for every \(p_i\in U\).

Indeed consider the essential boundary, the set of points where every open neighborhood has positive volume from \(A\) and its complement. This is determined by the event modulo null sets and preserved locally by \(f\). Its points here are exactly the spheres, the centers and \(K\). At points of \(K\), arbitrarily small neighboring balls carrying both kinds of shells give the assertion. Away from the centers and \(K\) only finitely many spheres meet a sufficiently small neighborhood. On a sphere the essential boundary is locally a smooth hypersurface. At a center the infinitely many accumulating spheres preclude that property. At a point of \(K\) the accumulation of centers precludes it too. Thus the centers are precisely the isolated points of the set where the essential boundary is not locally a smooth hypersurface.

Consequently \(f(p_i)=p_j\) for some \(j\). The sphere sequences about the two centers must be identified in radial order near the centers, up to a fixed integer shift. In dimension at least two, each sufficiently small sphere maps onto an entire target sphere. It is connected and the image is relatively open and closed in that sphere. The same argument for the inverse covers all sufficiently small target spheres. The order follows by nesting of the inside components containing the centers. In dimension one use just one side of the center and monotonicity. Thus for large \(k\), \(r_{j,k+l}\) is comparable to \(r_{ik}\) for a fixed integer \(l\), by the local Lipschitz bounds on \(f\) and its inverse. Taking the \(k\)-th root of the negative logarithm gives \(b_i=b_j\), proving \(i=j\).

**Identifying the map.** The regular loci of both analytic surjections have full measure. Indeed the critical determinant is analytic in charts, not identically zero by surjectivity and Sard's theorem, and a nonzero analytic function has null zero set. For the last assertion one can apply Fubini on a product box. Vanishing on a positive-measure set gives a positive-measure family of line restrictions vanishing on positive-length sets and hence identically. Induction in the other variables and analytic continuation finish the proof.

Write \(U\) for the common regular locus. Its image \(T(U)\) has full volume, since the smooth Lipschitz map \(T\) sends null sets to null sets in equal dimension and is onto. On a small neighborhood \(O\) of each \(x\in U\) both maps are diffeomorphisms onto their images. Under (S4) the local map \(S\circ(T|_O)^{-1}\) preserves \(A\) modulo null sets. It fixes all the \(p_i\) in \(T(O)\), hence by continuity every point of \(K\cap T(O)\). Thus \(T=S\) on \(U\cap T^{-1}K\). This set has positive volume because its image contains \(K\cap T(U)\). The analytic identity principle gives equality on all of \(X\).

For the two-time version, the bit at time zero identifies the set modulo null sets. Transport by an analytic diffeomorphism aligning the two bit fields at times zero and one. Apply (S4) on the original space to \(T\) and the transported analytic competitor. This proves the conjugacy assertion.

**A single four-level function without numerical calibration.** On the subclass preserving the common probability \(\nu\), one may retain only the ordered levels of
\[
                      2\,1_A(x)+1_A(Tx).
\]
If the events \(01\) and \(10\) have positive mass, their masses agree by invariance, and \(00\) has positive mass by \(\nu(A)<1/2\). The possible missing level is \(11\). Thus the labels are recovered from the order alone. Otherwise \(01,10\) both vanish and (S4) forces the identity. In this case the two levels are \(00,11\). In both cases the paired bit field, hence the map, is recovered. An unknown increasing vertical coordinate change is harmless.

## 7. A stable inverse on finite-dimensional analytic families

**Theorem S3.** Let \(\Theta\) be a compact connected smooth parameter manifold, and let \(\theta\mapsto T_\theta\) be an injective \(C^1\) immersion into the \(C^1\) maps on \(X\), all of whose maps are analytic surjections. Suppose every parameter derivative is a real analytic vector field along the corresponding map, as for a jointly analytic family. For the **same** binary probe as in S2 there is a constant \(C\) such that
\[
         d_\Theta(\theta,\eta)
           \le C\,\nu(T_\theta^{-1}A\mathbin{\triangle}T_\eta^{-1}A).
                                                                    \tag{S5}
\]
Here \(d_\Theta\) is any smooth Riemannian distance. No bound uniform over families is asserted.

**Continuity.** If \(T_j\to T\) in \(C^1\) and \(T\) is an analytic surjection, then \(1_A\circ T_j\to1_A\circ T\) in \(L^1(\nu)\). The boundary of \(A\) can have positive volume, so simple pointwise convergence would not suffice. Cover all but an arbitrarily small volume of \(X\) by finitely many small regular charts of \(T\), on each of which all sufficiently late \(T_j\) are injective with Jacobian bounded below uniformly. Such charts exist by taking convex coordinate balls where the derivatives are close to one fixed invertible matrix. On each chart the integrals of \(|g|\circ T_j\) are then bounded by a uniform multiple of \(\|g\|_1\). Approximate \(1_A\) in \(L^1\) by a continuous function bounded between zero and one. Its pullbacks converge uniformly. This proves the assertion.

**Lower bound.** If (S5) fails, take pairs with discrepancy \(o(\epsilon_j)\) for \(\epsilon_j=d_\Theta(\theta_j,\eta_j)>0\). Compactness, continuity and S2 give a subsequence with both parameters approaching the same \(\theta\), hence \(\epsilon_j\to0\). Pass to a limiting unit difference direction in parameter coordinates. In local target coordinates,
\[
           (T_{\eta_j}-T_{\theta_j})/\epsilon_j\longrightarrow V
\]
in \(C^1\) on compact subcharts, where \(V\) is an analytic field along \(T=T_\theta\), not identically zero by immersion.

On a regular inverse chart of \(T\), in coordinates \(y=T_{\theta_j}(x)\), the comparison is between \(y\) and
\[
                  y+\epsilon_j V(T^{-1}y)+o(\epsilon_j).
\]
Here \(T^{-1}\) denotes just the chosen local branch. This relation holds uniformly on each smaller compact subchart, by the inverse function theorem. The transported densities of \(\nu\) are bounded below by a positive constant there.

At every point of each shell sphere in this image, the vector field \(V(T^{-1}y)\) must be tangent to that sphere. Otherwise the normal component is bounded away from zero with constant sign on a smaller patch. A strip on the appropriate side of that patch of width \(c\epsilon_j\) then crosses the sphere and changes its bit. To see this take signed distance as a local coordinate and bound its increment below by half the limiting normal component times \(\epsilon_j\), changing sign if needed. The patch can be chosen disjoint from every other sphere and from the singular part of the boundary. The strip has volume at least \(c'\epsilon_j\), contrary to the discrepancy assumption.

For every center \(p_i\) in the chart, all sufficiently small spheres around it lie there. Taking points \(p_i+r_{ik}v\) for every unit direction \(v\) and passing to the limit forces \(V(T^{-1}p_i)\) to be orthogonal to every \(v\). Thus it vanishes. By continuity it vanishes over \(K\) in every regular chart. As in S2 this gives a positive-volume set of zeros of the analytic field \(V\), contradicting immersion. This proves (S5).

## 8. Limits of the one-bit result

The fixed set has complicated small-scale geometry. Its construction uses the analytic uniqueness of positive-volume sets. On the unrestricted smooth class it fails. Any nonidentity smooth diffeomorphism supported in a small ball inside one shell preserves the bit everywhere, hence is indistinguishable from the identity by the test.

If only a stationary word law is given, a binary observation cannot in general recover even the entropy of the hidden dynamics. Product with an unobserved Bernoulli shift preserves every observed probability and increases entropy. Even on an automorphism where the observation is required to generate the entire probability algebra under its iterates, the entropy cannot exceed \(\log 2\), by the generating-partition entropy formula. Thus the absence of an entropy ceiling in S2 is specific to observing a field indexed by initial states. It does not transfer to arbitrary stationary records.

## 9. A measurable bit that also identifies smooth maps

The analytic assumption in S2 can be removed at the price of changing the event. Give up openness of \(A\), use one common sequence of scales, and put distinguishable local patterns at **dense** points. The mechanism is independent of shell accumulation at a positive-volume uniqueness set.

**Theorem S4.** On a connected compact smooth manifold of positive dimension without boundary, with normalized smooth positive volume \(\nu\), there is a single Borel event \(A_*\), \(0<\nu(A_*)<1/2\), with the following properties.

1. Every locally bi-Lipschitz homeomorphism \(f:U\to V\) between open sets preserving the event modulo null sets on \(U\) is the identity on \(U\).
2. Among continuous self-maps \(T\) locally bi-Lipschitz onto open sets on a dense open locus, the single field \(1_{A_*}\circ T\) modulo null sets determines \(T\). This covers every \(C^1\) self-map with dense full-rank locus. The paired time-zero and time-one version needs no public specification of the event and is equivariant under bi-Lipschitz changes of coordinates.
3. For every injective \(C^1\) immersion of a compact connected finite-dimensional parameter manifold into the \(C^1\) maps of part 2, (S5) holds with \(A_*\) in place of \(A\). No analytic parameter derivatives are required.

A rigid bit must have both colors present in positive measure in every nonempty open set. Our event does. It cannot be read as strict positivity of a continuous function. The open event in S2 is useful when that feature is wanted.

### 9.1. Tangents at a common sequence of scales

Fix a finite smooth atlas with compact cores covering \(X\) and lying inside their charts. Distances, coordinate distances and volume densities on slightly larger closed patches are uniformly comparable at small scales. Choose distinct dense points \(p_i\), each with a designated chart containing it in its core. For each \(i\) choose \(i\) open intervals with pairwise disjoint closures contained in \((1,2)\), and call their union \(D_i\). Write
\[
                 U_i(z)=1_{\{|z|\in D_i\}},\qquad z\in\mathbb R^d .
\]
Begin with an empty event. At stage \(k\) choose a sufficiently small common \(t_k>0\), decreasing to zero with \(t_0=1\). For each \(i\le k\) replace the current event inside the designated coordinate ball of radius \((k+3)t_k\) about \(p_i\) by the rescaled pattern \(U_i((y-p_i)/t_k)\), in these coordinates. The event is unchanged elsewhere. Require the following choices.

* All new closed balls are disjoint and avoid all existing boundary spheres. Every sphere used, including outer boundaries, misses **all** centers \(p_j\). For the latter one need only exclude countably many radii. The previous finite list of spheres already misses all current centers.
* Let \(\Delta_k\) be the minimum distance among the first \(k+1\) centers. All new balls lie in metric balls of radius less than \(\Delta_k/20\), and \(t_k<\Delta_k/(20k)\). Their combined volume is below \(2^{-k-3}t_{k-1}^d\).
* In every core chart, at every base point of its core, the previous event rescaled by \(t_k\) differs on the coordinate \(k\)-ball in \(L^1\) by less than \(1/k\) from a constant bit or an affine half-space indicator.

The last condition is possible because the previous boundary is contained in a **finite disjoint** family of smooth spheres, with constant bits on the two local sides. For fixed \(k\), if it failed at arbitrarily small scales, take a convergent subsequence of the base points in one core. A rescaled ball meeting no boundary sees a constant. Otherwise the centers are within \(O(k t)\) of a single boundary sphere. In coordinates the nearby normals have a convergent subsequence and the scaled offsets are bounded. The rescaled defining functions divided by the scale converge, after a subsequence, to a nonconstant affine function on the \(k\)-ball by differentiability with continuous derivatives. The indicators converge in \(L^1\) since the limiting plane is null. This is the required contradiction. The same argument in dimension one uses single boundary points.

Take the liminf of the stage events as \(A_*\). The combined volume of all later changes after stage \(k\) is at most \(2^{-k-3}t_k^d\). Thus the final bit differs from the stage-\(k\) bit by \(o(1)\) in rescaled \(L^1\) on every fixed coordinate ball at scale \(t_k\), uniformly over core points. Its total mass is less than \(1/2\). At each \(p_i\), in its designated coordinates,
\[
                  1_{A_*}(p_i+t_k z)\longrightarrow U_i(z)
                       \quad\text{in }L^1_{\rm loc}(\mathbb R^d).  \tag{S6}
\]
This also proves positivity of both colors in every nonempty open set.

At every nontag point \(x\), some subsequence of these rescalings converges on all compact sets to a constant or a half-space. Indeed for infinitely many \(k\), \(x\) lies outside every metric ball of radius \(\Delta_k/5\) around the first \(k\) centers. Otherwise the selected centers in all successive stages eventually coincide, since consecutive choices would be at distance at most \((\Delta_k+\Delta_{k+1})/5<\Delta_k\), and both belong to the first \(k+1\). Their common point would be \(x\) since \(\Delta_k\to0\). On the indicated subsequence each fixed rescaled ball eventually misses all current modifications by the chosen margins. Use the half-space approximation for the previous event, then take a subsequence of its normals and offsets, allowing offsets to tend to infinity. Later changes have negligible rescaled mass. This proves the assertion.

### 9.2. Rigidity of the bit

Suppose \(1_{A_*}=1_{A_*}\circ f\) almost everywhere on the domain of a locally bi-Lipschitz homeomorphism. Fix \(p_i\) in the domain. In chosen charts the rescaled maps at \(p_i\) have the same local bi-Lipschitz bounds on every fixed compact set for all sufficiently large \(k\). From **any** subsequence one may extract a further subsequence converging uniformly on compact sets to a bi-Lipschitz map \(L\) of \(\mathbb R^d\) onto itself. Apply Arzelà–Ascoli on successively larger balls to the rescaled maps and their inverses, both fixing the origin. Along that subsequence the rescaled event at \(f(p_i)\) converges in local \(L^1\) to \(U_i(L^{-1}z)\). Indeed the uniform Lipschitz volume distortion bound transports the \(L^1\) errors in (S6), and the limiting sphere images are null, so composition of the fixed pattern with the converging inverse maps converges in local \(L^1\).

The limiting set has positive finite volume, excluding a half-space or constant indicator on all of \(\mathbb R^d\). Applying the argument to the nontag subsequence therefore forces \(f(p_i)=p_j\) for some \(j\). The two limiting patterns agree almost everywhere. Their open sets equal the interiors of their closures, so equality almost everywhere implies equality of the open sets. Count components. In dimensions at least two they have respectively \(i\) and \(j\) components. In dimension one the counts are \(2i,2j\). Thus \(i=j\) and density proves part 1.

For part 2, both maps have a common open dense regular locus. On every sufficiently small simultaneous inverse chart use part 1 for \(S\circ T^{-1}\) exactly as in S2. Equality on a dense set and continuity give equality everywhere. When the fields are compared by a bi-Lipschitz coordinate change, equality of the two time-zero events modulo null sets suffices in these regular charts because bi-Lipschitz maps preserve null sets in both directions. No assertion about preimages of null sets on a singular locus is needed.

### 9.3. Linear stability without analytic continuation

Suppose (S5) fails for \(A_*\). As in S3 pass to limits of the two parameter sequences. Even if a limiting map has a positive-volume singular locus, the local \(L^1\) pullback convergence argument there works on every compact subchart of the common regular locus. The discrepancy tends to zero, so the limiting maps agree there by part 1 and hence everywhere. Injection forces a common limiting parameter.

Normalize by the parameter distances \(\epsilon_j\) as in S3, with limiting nonzero derivative field \(V\). In each fixed regular image chart, on smaller compact subcharts the comparison map is
\[
          f_j=T_{\eta_j}\circ(T_{\theta_j}|_O)^{-1}
                 ={\rm id}+\epsilon_j Z+o_{C^1}(\epsilon_j),
                 \qquad Z=V\circ(T|_O)^{-1}.
\]
This follows by composing the converging normalized difference with the inverses, which converge in \(C^1\). The discrepancy bound and the locally positive lower bound on the transported density imply, in Lebesgue chart coordinates,
\[
                   \int |1_{A_*}(f_j(y))-1_{A_*}(y)|\,dy
                                      =o(\epsilon_j)
\]
on every such compact subchart. Multiply the signed difference by a compactly supported smooth test function \(\xi\) and change variables in the first integral. The inverse maps are \({\rm id}-\epsilon_j Z+o_{C^1}(\epsilon_j)\) there. After division by \(\epsilon_j\) the result is
\[
                     \int 1_{A_*}\operatorname{div}(\xi Z)\,dy=0.   \tag{S7}
\]
The use of ordinary coordinate volume is justified by comparability of the densities. The test support is strictly inside the common charts.

Near any \(p_i\) in the image use the designated coordinates, in which the same comparison argument gives (S7). Take \(\xi(y)=\zeta((y-p_i)/t_k)\) for fixed smooth compactly supported \(\zeta\). Divide the integral by \(t_k^{d-1}\), then use (S6) and bounded first derivatives of \(Z\). This gives
\[
                     \int U_i(z)\,\nabla\zeta(z)\cdot Z(p_i)\,dz=0 .
\]
A nonzero constant vector cannot satisfy this for every \(\zeta\). Take \(\zeta(z)=z\cdot Z(p_i)\) on the closed ball of radius two, with a compact cutoff. Therefore \(Z(p_i)=0\). Density and continuity show that \(V\) vanishes on every regular chart, hence everywhere, contradicting immersion. This proves S4.

The rank hypothesis still matters. For example no fixed finite-valued sensor could distinguish all constant self-maps by one initialized observation, because distinct constant values can belong to the same atom. The successful bit exploits the full-rank regions of the map and the fine-scale geometry of the selected measurement.
