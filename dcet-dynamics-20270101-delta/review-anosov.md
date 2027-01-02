# Single-state rigidity with branching and stable directions

The [expanding theorem](single-state.md) and [invertible theorem](anosov.md) use quite different mechanisms. A third regime combines nonunique histories and genuine stable arcs. Here the single-state functional determines the direction and the full map against arbitrary **light** rivals. Neither Lipschitz regularity of the rival nor a prescribed degree is required.

**Theorem M.** Let \(T\) be a transitive \(C^1\) Anosov local diffeomorphism on a closed connected manifold, of covering degree at least two and with nonzero stable bundle. Let \(S\) be any continuous light self-map. If the two leading functionals \(\mathcal R\) of (O1) on positive continuous state costs agree, then \(S=T\). Equivalently every isomorphism of the unital real continuous function algebras preserving the functionals induces a conjugacy. Light means every point fiber is zero-dimensional. The statement includes every continuous finite-to-one competitor.

Two examples are the product of a cat automorphism and an expanding circle covering, and the toral endomorphism with matrix
\[
                       \begin{pmatrix}0&-2\\1&4\end{pmatrix}.
\]
The latter has irreducible characteristic polynomial \(t^2-4t+2\), one eigenvalue on each side of one, and degree two. In dimension four one can take the cat automorphism times multiplication by two on a two-torus. Transitivity in these toral examples follows directly by integrating trigonometric polynomials against their iterated translates. A nonzero frequency escapes every bounded set under the transposed powers, since it is integral, the matrix is nonsingular and any bounded subsequence would force a repetition and then a root of unity eigenvalue. This gives mixing for Haar measure, which has full support.

The dynamical statement behind Theorem M is stronger. A continuous light \(S\) mapping each periodic orbit of \(T\) into itself must equal \(T^k\) for one \(k\ge0\). The only final use of the constant scalar test is to fix \(k=1\).

## 1. Avoid one forbidden state by choosing a history

Work more generally with a transitive continuous surjection \(T\) of a compact metric space without isolated points. Assume the following.

1. At every point there are two predecessors a distance at least \(\gamma>0\) apart.
2. Full histories are expansive. There is \(r>0\) so that two bi-infinite orbits staying within \(r\) at every matched time coincide.
3. Every sufficiently accurate bi-infinite pseudo-orbit is traced to any prescribed positive accuracy, with the allowed step error depending only on this accuracy.

For tracing accuracy less than \(r/3\) the full tracer is unique. Periodic pseudo-orbits thus have periodic tracers. Also two matched orbit tails staying within \(r/2\) converge together in the tail direction. Otherwise shifting to times of separation and passing to a diagonal compactness limit would give distinct full histories staying within \(r\). This applies to both the past and the future.

**Lemma M1.** If a continuous map \(S\) carries each periodic orbit into itself then
\[
                         Sx\in\overline{\{T^nx:n\ge0\}}
                         \qquad(x\in X).                 \tag{M1}
\]

**Proof.** Suppose \(y=Sx\) misses this closed forward orbit. Choose a full history \(\beta\) through \(\beta_0=x\) such that \(y\) misses its entire closure and
\[
                        \omega(y)\not\subset K,\qquad
                        K=\alpha(\beta).
\]
Here \(\alpha\) denotes the limit set in the negative direction. The choice requires a little care when there are only two predecessors. Periodic containment already handles periodic \(x\). For nonperiodic \(x\) there is at most one positive \(j\) with \(T^j y=x\). If it exists choose predecessors through that depth avoiding \(y\) at the last step. Beyond the possible unique forbidden depth, choose every predecessor outside a fixed ball of radius \(\gamma/3\) about one chosen point \(y'\in\omega(y)\). This ensures \(y'\notin K\). Since \(K\) is forward invariant, \(y\in K\) would imply \(\omega(y)\subset K\). The same implication works when no depth was forbidden. Thus \(y\) misses the closed orbit of \(\beta\).

Choose \(v\in\omega(x)\) and \(w\in K\), and full orbits through them in those two compact invariant sets, respectively. There is a full bridge orbit \(h\) whose past is asymptotic to the first orbit and whose future is asymptotic to the second, up to independent phase shifts. To see this, join the two orbits by a finite transitive segment, starting sufficiently near the next point of the first and ending sufficiently near the prescribed second point. Shadow once with accuracy below \(r/3\) and use tail convergence. Consequently \(\alpha(h)\subseteq\omega(x)\) and \(\omega(h)\subseteq K\). No point of \(h\) can equal \(y\), since then \(\omega(y)\subseteq K\). Its **entire closure** misses \(y\).

We now close to arbitrarily high accuracy with this one fixed bridge. At the forward join we need a distant positive point of \(\beta\) close to a distant negative point of \(h\). This is possible since any point of \(\alpha(h)\) lies in \(\omega(x)\). At the other join use any point of \(\omega(h)\subseteq K=\alpha(\beta)\). Truncate immediately before each outgoing join point and include the corresponding incoming point. This yields periodic pseudo-orbits through \(x\) with step errors tending to zero, all contained in the two fixed orbit closures avoiding \(y\). Periodic tracers through points approaching \(x\) consequently stay a uniform positive distance from \(y\). Periodic containment contradicts continuity of \(S\) at \(x\). \(\square\)

This proof does not assume a dense tree of preimages or a single-valued unstable subspace.


## 2. Stable arcs force bounded displacement

Periodic points are dense, by closing a return between two sufficiently close points in an arbitrary open ball and taking a periodic tracer there. Assume in addition that \(X\) is a connected closed manifold of dimension at least two, \(T\) is a finite covering, and for each periodic point \(p\) there is a compact arc \(I_p\) with endpoint \(p\), of diameter bounded below independently of \(p\), such that
\[
               \sup_{p}\sup_{z\in I_p}d(T^jz,T^jp)\longrightarrow0 .
               \tag{M2}
\]
Take these arcs sufficiently local that \(T^j\) is injective on each of them for every \(j\ge0\). This holds if all the image arcs have diameter less than the uniform separation of distinct preimages.

**Lemma M2.** Under these hypotheses a continuous light \(S\) carrying each periodic orbit into itself equals \(T^k\) for one \(k\ge0\).

Let \(P\) be the orbit of \(p\). Every \(z\in I_p\setminus\{p\}\) is nonpreperiodic. Otherwise its eventually periodic trajectory asymptotic to that of \(p\) must eventually agree in phase, contradicting injectivity on the arc. By (M1), \(Sz\) is either in \(P\) or equals \(T^kz\) for some \(k\ge0\). On the punctured arc each set \(S=T^k\) is closed and open. Indeed at a point of this set the value lies outside the finite set \(P\), and by uniform convergence (M2) only finitely many other iterates could supply values close to it in a neighborhood. These are excluded by continuity and nonpreperiodicity. At least one such set is nonempty since mapping the arc into \(P\) would collapse a nondegenerate continuum. Connectedness gives a single \(k(p)\) on the arc, including its endpoint by continuity.

Unbounded \(k(p)\) along a sequence would force the diameters of the images \(S I_p\) to tend to zero by (M2). A Hausdorff-convergent subsequence of the compact arcs would then yield a nondegenerate continuum in a point fiber, impossible for a light map. Hence a finite set of exponents works at the dense periodic points, and by closedness covers the manifold. Two sets \(S=T^k\) and \(S=T^\ell\) for \(k<\ell\) meet only in the finite set \(T^{-k}\operatorname{Fix}(T^{\ell-k})\). Fixed sets of a given positive iterate are finite by full-history expansivity and compactness. Removing all these intersections leaves the manifold connected. One closed piece therefore suffices, and continuity gives the assertion. \(\square\)

Only a uniform prohibition on collapsing the indicated arcs and their Hausdorff limits enters the proof. Lightness is a convenient intrinsic sufficient condition. Even a one-dimensional stable bundle is enough.

## 3. Why Anosov local diffeomorphisms meet the hypotheses

Use the ordinary hyperbolic splitting over full histories, with continuity there and uniform exponential estimates, as in [Definition 2.8 and Theorem 2.10 in the survey of preliminaries here](https://arxiv.org/pdf/2606.15542#page=7). The unstable summands may depend on the entire history. For clarity the needed shadowing and arc statements can be obtained directly as follows.

Choose adapted norms on the two continuous summands over the compact full-history space so that the stable derivative and the inverse unstable derivative have norm \(\le\theta<1\). For example on stable vectors sum the norms of their forward derivative iterates weighted by \(\theta^{-j}\), with \(\theta\) larger than the uniform exponential rate. Use the backward analogue on unstable vectors and the maximum across summands. These norms are continuous and uniformly equivalent to the original norms.

For a sufficiently accurate bi-infinite pseudo-orbit \(x_j\) use small exponential-coordinate charts about \(x_j\). At each time choose the splitting and norm from some exact history approximating the shifted pseudo-orbit in the product topology, transporting the two summands isometrically to the nearby tangent space in the original Riemannian metric. The approximation can be made uniformly as close as desired. Otherwise a sequence of shifted pseudo-orbits with errors tending to zero would have a product limit which itself is an exact history. Consecutive chosen histories are thus uniformly close after shifting the first by one. For the coordinate map from time \(j\) to \(j+1\) write
\[
                   f_j(v)=A_j v+g_j(v)
\]
with \(A_j\) the block diagonal part of \(Df_j(0)\) for the selected splittings. By compactness and continuity, for any fixed \(\theta<\theta'<1\) the stable blocks and inverse unstable blocks have norm at most \(\theta'\), and the off-diagonal entries are arbitrarily small. Indeed any contrary sequence of histories limits to an exact pair of consecutive histories. Uniform \(C^1\) control makes \(\operatorname{Lip}(g_j)\) arbitrarily small on a sufficiently small common ball, and \(\sup_j|g_j(0)|\) tends to zero with the step error. The maps need only be defined there with values in a larger chart.

On bounded sequences the inhomogeneous recurrence \(v_{j+1}=A_jv_j+w_j\) has a unique bounded solution \(v=Gw\), with norm bound \(1/(1-\theta')\). Sum past stable inputs forward and future unstable inputs backward with the negative sign, both geometric series. Taking \(\sup_j\operatorname{Lip} g_j<(1-\theta')/2\) makes \(v\mapsto G(g_j(v_j))\) a contraction on the small closed sequence ball when the step error is small enough. This supplies shadowing with arbitrarily small accuracy. Uniqueness for an exact reference orbit gives full-history expansivity by uniform equivalence of the chart sizes. Local covering sheets on a compact manifold give uniform separation of distinct preimages.

On an exact periodic reference orbit use its actual splitting, and solve the same recurrence only for \(j\ge0\), prescribing \(v_0^s=\xi\) on a small stable ball. In the stable formula sum inputs only from time zero and add \(A^s_{j-1}\cdots A^s_0\xi\). The unstable formula is unchanged. The same contraction works uniformly for \(\xi\) of size at most half the sequence-ball radius. The solutions depend continuously on \(\xi\), uniformly in the periodic orbit. Vary \(\xi\) along a radial segment of fixed positive length. The initial states form an arc with uniform positive diameter because their stable projections recover \(\xi\). Choose the sequence-ball radius small enough that the image arcs have diameters below the separation of distinct preimages and stay within \(r/2\) of the periodic orbits. The uniform convergence in (M2) follows by the same shifted compactness argument as in §1, now allowing the reference periodic orbits to vary. The ambient dimension is at least two since an everywhere uniformly contracting iterate could not be surjective. This proves all needed facts.


## 4. From the scalar functional to periodic containment

As in [P6–P9](pressure.md), equality of the functionals makes every positive-entropy ergodic \(T\)-probability invariant under \(S\). Indeed the order-minimal measures of the common upward hull are invariant under both maps, and include a positive multiple of every such probability. Both meeting bounds are finite by lightness. The entropy of \(T\) is finite by smooth compactness, and equality on the constant test forces the same for \(S\). Infinite entropy would make every admissible dimension infinite by the entropy lower bound.

Each uniform periodic probability is a limit of positive-entropy ergodic probabilities in the present setting. Here are details taking account of possible multiple histories through one point. Fix an orbit \(P\) of period \(l\) starting at \(p\), and an open ball away from \(P\). For a small tracing tolerance choose the required step error and make a finite pseudo-orbit loop based at \(p\) visiting that ball by two transitive segments, the second leaving near the image of the first arrival. Repeat the loop \(l\) times, so its length is a multiple of \(l\). A second loop of equal length follows \(P\) alone. Pad both with the same arbitrarily large number of full periods of \(P\). Concatenate bi-infinitely and shadow. Uniqueness and compactness give a continuous map of the two-sided binary shift into full histories intertwining one shift with the block power.

Project the fair Bernoulli image to the present state. This measure is ergodic for the block power. It has positive entropy for that power because a finite measurable partition observing a fixed offset of each *future* block distinguishes the excursion from the pure periodic segment. The offset observation depends only on the initial state and its forward orbit. Thus loss of past symbols on projection is harmless. Average over block phases to obtain an ergodic invariant probability of positive entropy for \(T\), by affinity and the power rule. Tiny tolerance and long padding give the required approximation. Hence the uniform probability of every \(P\) is \(S\)-invariant, so \(S(P)=P\). Lemma M2 now gives \(S=T^k\). The constant test and positive entropy imply \(k=1\). This proves Theorem M.

## 5. Independent checks and a broader counting version

* The [invertible proof](anosov.md) correctly applies the stable or unstable estimate **at time \(k\)** according to its sign. The added excursion allows comparison with a distinct point agreeing to arbitrarily small error on the entire requisite half-orbit. Isolation of \(T^kz\) in the two-excursion reference set forces the same index by continuity for each fixed \(z\), and the Lipschitz bound then makes the index bound uniform. This argument remains valid for Lipschitz competitors. The branch choice in M1 fails at degree one, so Theorem M leaves removal of Lipschitz regularity from that invertible statement open.
* The [expanding proof](single-state.md) chooses distinct first inverse sheets into the two long inverse words. Disjointness follows also simply by applying the forward iterate that reduces them to those sheets. The contracting branches through an eventually periodic state have disjoint negative tails by strict tree depth. The counting proof uses the correct unique periodic predecessor and does not need a prescribed cyclic ordering by the competitor. The strict fixed-point exclusion follows from equal invariant simplexes, or from the stated finite fixed-point alternative after omitting the finitely many terminal cycles reached by those points.
* Under just the hypotheses of M1 with a \(q\)-sheeted finite covering, periodic containment and absence of \(S\)-fixed points at nonperiodic preperiodic states already imply \(S=T\) if every \(S\)-fiber has **at most** \(q\) points and \(S\) permutes each \(T\)-periodic orbit. In fact (M1) and the counting proof of O force equality at depth two over each cycle. The union of these depth-two points is dense even without exactness. In an arbitrary open set choose \(z\), and choose a predecessor \(w_0\ne Tz\) of \(T^2z\). Take a periodic \(w\) sufficiently near \(w_0\) and lift \(Tw\) through the local sheet of \(T^2\) at \(z\), giving \(z'\) in the open set. Then \(Tz'\ne w\), so \(Tz'\) is not periodic since \(w\) is the unique periodic predecessor of \(Tw\). Hence \(z'\) has exact depth two. The same proof works if the fixed-point exclusion fails over finitely many cycles, choosing \(w\) off those cycles.
