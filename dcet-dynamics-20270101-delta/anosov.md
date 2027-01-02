# Single-state tests for invertible hyperbolic systems

For a continuous map \(T\) of a compact metrizable space let \(\mathcal R_T\) denote the leading dimension functional (O1) in [the expanding inverse](single-state.md). For invertible maps the functional cannot distinguish the two directions of time. In a smooth hyperbolic setting this is the only ambiguity.

**Theorem A.** Let \(T\) be a transitive Anosov diffeomorphism of a closed connected manifold \(M\) of positive dimension. Fix a Riemannian metric on \(M\). Let \(S\) be any Lipschitz self-map of \(M\). If \(\mathcal R_S(u)=\mathcal R_T(u)\) for every positive \(u\in C(M)\), then \(S=T\) or \(S=T^{-1}\). Both possibilities give equality. More generally the statement transports by any identification for which the competing map is Lipschitz after transport. In particular one can take an isomorphism of the smooth real function algebras as the identification. Smooth functions suffice as tests by uniform approximation. An arbitrary homeomorphism need not preserve the extra Lipschitz hypothesis.

The key is a rigidity statement with no commutation requirement.

**Lemma A1.** If a Lipschitz self-map \(S\) maps each periodic orbit of \(T\) into itself, then \(S=T^k\) for one integer \(k\), possibly zero or negative.

We recall precisely the hyperbolic facts used in the proof. On a compact Anosov manifold the local stable manifold theorem, expansivity and shadowing hold. See [Cooper, Theorems 2.6, 4.2 and 4.7](https://math.uchicago.edu/~may/REU2021/REUPapers/Cooper.pdf). Fix a small scale \(r>0\) and constants \(C\ge1,\ 0<\theta<1\) such that
\[
 \begin{split}
 d(T^{-j}x,T^{-j}y)\le r\ (j\ge0)
    &\ \Rightarrow\ d(T^{-n}x,T^{-n}y)\le C\theta^n d(x,y),\\
 d(T^jx,T^jy)\le r\ (j\ge0)
    &\ \Rightarrow\ d(T^nx,T^ny)\le C\theta^n d(x,y).
 \end{split}                                                      \tag{A1}
\]
Indeed the points are in common local unstable or stable plaques respectively, where intrinsic distances are uniformly comparable with ambient distance. Their iterates contract in the indicated direction. Use \(r\) below an expansivity constant. A bi-infinite sequence of states with successive errors \(d(Tx_j,x_{j+1})<\delta\) is called a pseudo-orbit. For any sufficiently small tracing tolerance \(\epsilon\), a sufficiently small \(\delta>0\) gives a unique tracing orbit within \(\epsilon\). Periodic pseudo-orbits have periodic tracers by uniqueness.

## 1. A dense supply of test points

Choose a periodic orbit \(P\). Its existence follows by closing a small return using shadowing and transitivity. The points \(z\notin P\) for which both tails tend in distance to \(P\) are dense. To see this, choose a target open ball disjoint from \(P\). For \(\epsilon\) sufficiently small, form a pseudo-orbit which follows \(P\) in the distant past, takes an orbit segment from near a chosen phase of \(P\) into the target ball, takes another segment from near the arrival point back near \(P\), then stays on \(P\). Transitivity supplies both segments. The jump errors can be made below \(\delta\) by choosing the starts and ends in sufficiently small neighborhoods of the prescribed states, using \(T\) of the arrival point as the second starting target. The tracer meets the ball and both tails converge by (A1). Transitivity on this manifold allows arbitrarily late visits between nonempty open sets, since a dense forward orbit has every tail dense.

For each such \(z\), periodic orbits pass arbitrarily close to it with all points converging in distance to the closed set
\[
                       P\cup\{T^j z:j\in\mathbb Z\}.
\]
Use a long segment of its actual orbit and the finitely many extra steps along \(P\) needed to join the end back to the beginning, making the endpoint errors tend to zero. Take tracing tolerances tending to zero and both endpoints sufficiently far out. Thus \(Sz\) belongs to that closed set, as \(S\) preserves each approximating periodic orbit.

Where \(Sz\notin P\), there is consequently one integer \(k(z)\) with \(Sz=T^{k(z)}z\). These points are dense. Indeed \(S^{-1}P\) is closed with empty interior since every open ball contains a periodic point off \(P\). The latter follows by the same periodic approximation or by closing a return.

## 2. A second excursion bounds the time displacement

Fix such a \(z\) and write \(k=k(z)\). Choose another point \(w\) with both tails tending to \(P\) but outside the entire orbit of \(z\). The previous density statement suffices since the closed set consisting of that orbit and \(P\) has empty interior. The point \(T^kz\) is isolated in
\[
            P\ \cup\ \{T^j z:j\in\mathbb Z\}\
               \cup\ \{T^j w:j\in\mathbb Z\}.                       \tag{A2}
\]
If \(k\ge0\), start a pseudo-orbit by following \(z\) at all times up to a large positive time, bridge along \(P\), then follow \(w\) from a large negative index onwards. If \(k<0\) do the reverse, keeping \(z\) aligned at index zero and following \(z\) for all times after the join, starting far in its past. Let the jump errors tend to zero and choose tracing tolerances \(\epsilon_l\to0\). The resulting states \(z_l\) at index zero tend to \(z\). Both tails approach \(P\) by (A1). Also \(z_l\ne z\) for large \(l\), by proximity to \(w\) at the center of the second excursion and separation of \(w\) from the first orbit closure. All points of each tracer are within \(\epsilon_l\) of their prescribed points in (A2).

By continuity \(Sz_l\to T^k z\). This rules out membership in \(P\). By §1, \(Sz_l\) is on the orbit of \(z_l\). At all sufficiently large \(l\) the only possible index is \(k\), since the reference pseudo-orbit has precisely one occurrence of the isolated point \(T^kz\) and every other reference state stays a positive distance away. Thus \(Sz_l=T^kz_l\).

When \(k\ge0\) the paired orbit follows \(z\) throughout the past of time \(k\). When \(k<0\) it does so throughout the future of that time. Apply the appropriate inequality of (A1) at time \(k\) for \(|k|\) steps. In either case
\[
 d(z_l,z)\le C\theta^{|k|} d(Sz_l,Sz)
           \le C\theta^{|k|}\operatorname{Lip}(S)\,d(z_l,z).
\]
Hence the possible \(k\)'s are uniformly bounded, with constants independent of \(z\). This proves that the manifold is covered by finitely many closed sets \(S=T^k\). Two distinct such sets intersect only at a point fixed by a bounded positive iterate of \(T\). There are finitely many of these points by expansivity and compactness. The manifold has dimension at least two, since a globally uniformly contracting or expanding diffeomorphism of a positive-dimensional connected compact manifold is impossible. Removing finitely many points leaves it connected. Hence one \(k\) suffices, and continuity gives \(S=T^k\) everywhere. This proves Lemma A1.

## 3. From dimensions to periodic containment

For completeness, positive-entropy ergodic measures approximate the uniform probability on each finite periodic orbit. This follows, for example, from [Abdenur, Bonatti and Crovisier, Theorem 3.5(c) and Remark 3.7](https://arxiv.org/pdf/0809.3309#page=8). Here is a short shadowing argument in this setting. Fix a periodic point \(p\). Choose \(z\) as in §1, using the orbit \(P\) of \(p\). Its tails may have different phases. A finite segment leaving near \(p\) and returning near \(p\) can thus have a length not divisible by the period \(l\) of \(p\). Use **\(l\) copies** of the excursion to make its total length divisible by \(l\). Choose a tracing tolerance much smaller than the distance of the central excursion point to \(P\), then the required jump tolerance, then fix the excursion endpoints accordingly. The two equal-length blocks are this repeated excursion and a pure segment of \(p\), each with the same arbitrarily long padding of whole periods of \(p\).

Every bi-infinite concatenation has a unique tracing point. By compactness and uniqueness this coding is continuous, and the central excursion separates the two possible blocks. Thus we have a full two-sided shift for the block power. Average its fair Bernoulli law over the phases as in [O](single-state.md). This gives an ergodic positive-entropy invariant measure. Long padding and small tolerance yield the desired approximation.

Now \(T,S\) both have finite meeting bound and entropy by Lipschitz regularity in a Riemannian metric of finite dimension. By [the order-minimal measure argument](pressure.md), equal data imply that every positive-entropy ergodic \(T\)-measure is \(S\)-invariant. Hence every uniform \(T\)-periodic probability is \(S\)-invariant, giving the hypothesis of Lemma A1. The constant test gives equal topological entropies. Since that of \(T\) is positive and \(h_{\rm top}(T^k)=|k|h_{\rm top}(T)\), we have \(|k|=1\). Conversely the variational formula (P6) is unchanged by inversion. This proves the theorem.

A unital real algebra isomorphism of smooth functions is induced by a diffeomorphism. The same finite sum of squares proof as for continuous functions identifies evaluation characters, and local coordinates multiplied by smooth cutoffs identify smoothness in both directions. Dense smooth tests suffice because of the relative comparison following (P2).

## 4. A coordinate-free distinction

Equality of a single number such as entropy would not justify inferring periodic containment. It is the full single-state penalty functional that detects it. By contrast the two-time experiment of Theorem Q separates even the two directions on this system. Its core is the entire manifold since periodic orbits are dense and each of their measures is a limit of positive-entropy ergodic measures. Thus the symmetry left by single-state penalties is removed by permitting one perturbed rectangle at a time.
