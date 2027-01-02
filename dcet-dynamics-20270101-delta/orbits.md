# Unordered cycles, recovered orientation and the symbolic ambiguity

Here the identification of state algebras may induce an **arbitrary homeomorphism**. There is no modulus assumption. In transitive expansive systems with shadowing the single-state functional knows exactly the partition into periodic orbits, including every point of each orbit but forgetting the cyclic order. It also determines the direction, up to one global reversal, of every passage between disjoint past and future limit sets. On irreducible shifts of finite type the ambiguity has a group description and a sharp obstruction arbitrarily close to Lipschitz regularity.

## 1. A topological equivalence criterion

Let \(T:X\to X\) and \(S:Y\to Y\) be topologically transitive expansive homeomorphisms with shadowing on infinite finite-dimensional compact metric spaces. Write \(\mathcal P(T)\) for the collection of individual finite periodic orbits considered as subsets of \(X\). Use the leading positive state-cost response \(\mathcal R\) of [O1](single-state.md). The assumptions include the transitive Anosov examples and infinite irreducible two-sided shifts of finite type. The spaces have no isolated points: transitivity would force an isolated point to be recurrent and its finite orbit dense. Entropy is finite by expansivity, using names in a finite cover below its scale, and the meeting bound of a homeomorphism is its covering dimension.

**Theorem OR.** For a homeomorphism \(F:X\to Y\) the following are equivalent.

1. \(\mathcal R_T(u\circ F)=\mathcal R_S(u)\) for every positive continuous \(u\).
2. \(\{F(P):P\in\mathcal P(T)\}=\mathcal P(S)\).
3. \(P_T(g\circ F)=P_S(g)\) for every real continuous potential \(g\), where \(P\) is ordinary topological pressure.

In particular one positive scalar functional determines the full pressure functional under these hypotheses. Condition 2 matches actual subsets. Equality of period counts alone is much weaker.

**Proof.** Transport the maps to one space. Every periodic probability of either map is a weak limit of positive-entropy ergodic probabilities. Here are the details needed at this level of generality. Transitivity closes arbitrarily small returns by shadowing and expansivity, giving dense periodic points. Fix an orbit of period \(p\). At sufficiently small tracing tolerance take one pseudo-orbit loop from a phase of this orbit through a small open set away from it and back, using two transitive bridges. Repeat this loop \(p\) times, hence making its length divisible by \(p\). Use as a second loop the corresponding number of steps on the periodic orbit. Add equal long strings of complete periods to both loops. Every binary concatenation has a unique tracer, depending continuously on the concatenation by compactness and uniqueness. Different choices are separated at the excursion time. This embeds a full two-shift for the block power. Average its fair law over the block phases, obtaining an ergodic positive-entropy probability for the original map by invariance, affinity and the power rule. Sending the tolerance to zero and the padding proportion to one gives the desired limit.

Under condition 1 every positive-entropy ergodic probability of either map is invariant for both, by the order-minimal measure argument of [P7–P9](pressure.md). Thus the uniform probability of a \(T\)-cycle is \(S\)-invariant, so \(S\) permutes that cycle. Each component cycle for this permutation in turn has \(T\)-invariant uniform probability. Transitivity on the finite \(T\)-cycle precludes a proper component. Reversing the roles proves 2.

For clarity, the pressure formula used in the converse is
\[
 P_T(g)=\limsup_{n\to\infty}\frac1n
        \log\sum_{T^n x=x}\exp\left(\sum_{i<n}g(T^i x)\right),       \tag{OR1}
\]
with zero sum allowed. Indeed the fixed points are separated at each length by expansivity. For the other direction start with any length-\(n\) separated set at scale \(r\), and choose a tracing tolerance \(\epsilon<r/3\). A uniformly bounded bridge closes each segment to a periodic pseudo-orbit at the required accuracy. To see uniformity, take a finite cover by sufficiently small balls and a positive-length transitive segment for every ordered pair of balls. Join near \(T^n x\) and near \(x\). The tracing point has period dividing \(n+j\) for a bridge length \(1\le j\le L(\epsilon)\). Distinct inputs have distinct tracers by separation. The total weighted sum is bounded above by the sum of the periodic sums for these lengths times \(\exp(n\operatorname{osc}_\epsilon g+L\|g\|_\infty)\). Take exponential rates and then small scales. This proves (OR1), including systems with a nontrivial period. Under 2 every periodic sum agrees because it uses only the points of each cycle and its cardinality. This proves 3, which implies 1 by the pressure equation of P.

## 2. What direction survives?

Identify the spaces under Theorem OR. Both maps have precisely the same closed invariant subsets and every point has the same closed two-sided orbit for both. Indeed the orbit-closure argument of [HY, §1](hyperbolic.md) uses only transitivity, expansivity and shadowing in this step. Two orbit tails remaining within strictly less than the expansivity constant converge together, by taking a shifted compactness limit if they do not. This supplies the asymptotic bridges of that proof. Periodic containment thus puts each of \(Sx,S^{-1}x\) in the closed \(T\)-orbit, and conversely. In particular if a point is isolated in its own orbit closure, the actual two-sided orbits agree: each isolated member must be visited, and both homeomorphisms permute the isolated members.

A second intrinsic family consists of the nonempty compact invariant sets on which the restriction is chain transitive. These are exactly the Hausdorff limits of single periodic orbits. For the forward implication take a finite net in the set, connect its successive members in a cycle by arbitrarily accurate chains inside the set, and periodically shadow the result. The reverse follows by projecting pieces of sufficiently near periodic orbits to the limiting set, using uniform continuity. Thus this family too is common. In particular maximal closed invariant subsets inside any prescribed open set and the locally maximal invariant sets agree. Here maximal means the union of all compact invariant subsets contained in the open set, allowing this union itself to be noncompact.

**Theorem OD.** After possibly replacing \(S\) by \(S^{-1}\) once, for **every** \(x\) with \(\alpha_T(x)\cap\omega_T(x)=\varnothing\),
\[
 \mathcal O_S(x)=\mathcal O_T(x),\qquad
       \alpha_S(x)=\alpha_T(x),\qquad \omega_S(x)=\omega_T(x).      \tag{OD1}
\]
Here \(\mathcal O\) is the actual two-sided orbit. The tail order within each connecting orbit need not agree.

**Proof.** Such an orbit is isolated point by point inside its closure. Its nonisolated part is the union of the two limit sets. Both sets are invariant under both maps. The \(S\)-limits must each lie entirely in one of them, by separation, continuity and invariance, since sufficiently late or early steps remain near their union. The two limits together contain every accumulation point of the orbit, so exactly the original unordered pair is recovered.

For disjoint periodic orbits \(P,Q\) there exist orbits directed from \(P\) to \(Q\), by shadowing a bridge with the prescribed periodic tails. For any three distinct periodic orbits choose three connecting orbits forming a directed triangle. Their closures together are chain transitive for \(T\), by following the connections and jumping arbitrarily near each periodic node. Thus the triangle must remain directed for \(S\). A mixed reversal would yield a sink node. To spell out the obstruction, adjoin to that sink the two closed incoming tails starting at any two finite cuts. This gives a nonempty proper relatively clopen subset of the finite graph of orbits which maps into itself. The positive distance to its complement prevents fine chains from leaving. Therefore all three edges have the same reversal status. Varying the third vertex and each choice of edge shows that **all** connections between distinct periodic orbits have one common status. There are infinitely many periodic orbits by density. Fix the orientation accordingly.

Now put \(K=\alpha_T(x)\), \(L=\omega_T(x)\). These are internally chain transitive, since sufficiently distant pieces of the corresponding tail project to arbitrarily accurate chains between any two of their points. Choose two distinct periodic orbits \(P,Q\) disjoint from \(K\cup L\). Indeed that complement is open and contains the isolated orbit, and periodic orbits meeting it lie wholly outside the invariant union. Form a directed cycle of connections
\[
                       K\to L\to P\to Q\to K
\]
using the original orbit for the first arrow. For the second arrow shadow the past of a point of \(L\), then bridge to \(P\), and similarly for the last arrow. The resulting past or future limit sets inside \(K,L\) may be smaller, which suffices by internal chain transitivity of the nodes. All connecting orbits are outside the nodes and disjoint from each other, by their limits. The compact union of nodes and connections is chain transitive. Each connecting orbit retains its two limit sets up to reversal by the first paragraph. A mixed reversal would again give a relatively clopen forward-trapping sink together with its incoming tails. Since the \(P\to Q\) edge is already oriented, no edge reverses. This proves (OD1).

## 3. Exact symbolic group description

Let \(T\) be the shift on an infinite irreducible two-sided shift of finite type \(X\). Its topological full group \([[T]]\) consists of homeomorphisms \(H\) with \(Hx=T^{n(x)}x\) for a continuous integer-valued \(n\), necessarily bounded. Take the closure in the topology of uniform convergence of maps and inverses.

**Theorem OF.** One has
\[
     \boxed{\ \overline{[[T]]}
        =\{H\in\operatorname{Homeo}(X):H(P)=P
                          \text{ for every }P\in\mathcal P(T)\}.\ } \tag{OF1}
\]
Consequently a homeomorphism \(F\) between two such shifts identifies their single-state data if and only if
\[
                    F\overline{[[T]]}F^{-1}=\overline{[[S]]}.
\]
Equivalently, after transport, each generator belongs to the other's closed group. This describes the full group of algebra identifications in this symbolic setting. The subgroup fixing every cycle individually is the kernel of its permutation action on the cycles. For comparison, [Boyle and Handelman](https://math.umd.edu/~mboyle/papers/bhoemaster.pdf) study the ordered cohomology and flow equivalence of irreducible shifts. We give the clopen matching argument directly.

**Proof.** Only approximation in (OF1) requires proof. Fix a target clopen set \(V\), put \(U=H^{-1}V\) and let \(u,v\) be their indicators. The locally constant integer function \(u-v\) sums to zero on every periodic orbit. Thus
\[
                         u-v=g-g\circ T                            \tag{OF2}
\]
for a locally constant integer function \(g\). Indeed pass to an irreducible higher-block graph on whose edges the function is constant. Every directed circuit has zero weight. Path weights from a fixed vertex to any given vertex are independent of path by appending the same return, giving the potential with appropriate sign.

One must address arbitrarily long gaps between visits. Equation (OF2) by itself does not supply a bounded matching. On the subshift \(Z\) avoiding \(U\cup V\) at all times, \(g\) is constant along each orbit. It has the **same** value on all periodic orbits there. To see this, join any two of those orbits by a heteroclinic orbit of \(T\). Its intersections with \(U,V\) are finite. The argument of HY, §1 applied to \(H,H^{-1}\) puts both images of each connecting point in its closed \(T\)-orbit. Neither image can belong to an endpoint orbit, since \(H\) permutes each of those. Thus \(H\) permutes the actual connecting orbit. Its two visit counts agree, so telescoping (OF2) proves equality of the endpoint values of \(g\). Every nonempty level of \(g\) on \(Z\) contains a periodic point: it is itself a shift of finite type, by forbidding the clopen sets of the other levels. Subtract this common value from \(g\). Compactness now gives an integer \(M\) such that
\[
       T^i x\notin U\cup V\quad(-M\le i\le M)
                   \quad\Longrightarrow\quad g(x)=0 .            \tag{OF3}
\]
If \(Z\) is empty this is vacuous for a sufficiently large \(M\).

On an orbit use cumulative integer indices \(a_i,b_i\) with
\[
     a_0=0,\quad b_0=g(x),\qquad
     a_{i+1}-a_i=u(T^i x),\quad b_{i+1}-b_i=v(T^i x).
\]
Then \(b_i-a_i=g(T^i x)\). Match a visit to \(U\) at index \(i\) to the visit to \(V\) whose starting index value \(b_j\) equals \(a_i\). Here is a uniform existence check. If \(g(T^i x)\le0\), seek the \(1-g(T^i x)\)-th visit to \(V\) at or after \(i\). Until it occurs, after the initial step one has \(a_t\ge a_i+1\), \(b_t\le a_i\), hence \(g(T^t x)<0\). There are only boundedly many visits to \(V\) during this search, and likewise to \(U\) since the difference of the counts on every interval is bounded by \(2\|g\|_\infty\). By (OF3) there cannot be an unbounded gap between visits while \(g\) stays nonzero. Hence the search ends within a uniform number of steps. If \(g(T^i x)>0\), seek the \(g(T^i x)\)-th visit to \(V\) strictly before \(i\), scanning backwards. Before reaching it \(b_t>a_i\ge a_t\), and the same bound applies. Exchanging the roles gives the inverse matching with the same rule.

The pairing is independent of the time origin because a reindexing adds a common constant to the two counters. It therefore descends also on periodic orbits. Its bounded search uses clopen tests, giving a homeomorphism \(U\to V\) by locally constant powers. Applying this construction separately to a finite clopen target partition and its preimages gives a single element of \([[T]]\) uniformly close to \(H\) to within the partition mesh. The inverses are close too by uniform continuity of \(H^{-1}\). This proves (OF1). The finite orbits of the closed group are exactly the individual periodic orbits of the generator, since the generator itself belongs and the group preserves each such orbit. The final claims now follow from OR.

## 4. The symbolic Lipschitz boundary is sharp

Use the standard metric \(d(x,y)=2^{-\min\{|j|:x_j\ne y_j\}}\). On any infinite irreducible shift of finite type, every Lipschitz member of the group in (OF1) has **bounded time displacement**: some \(N\) satisfies \(Hx\in\{T^i x:|i|\le N\}\) for all \(x\). This statement does not require a globally continuous choice of exponent.

Indeed choose \(l\) so that every sufficiently long legal word has more than \(l\) different right extensions by \(l\) symbols, and likewise to the left. In a finite irreducible graph that is not a single cycle, one reaches a vertex with two choices in bounded time from everywhere, so the extension counts grow at least exponentially, also in the reversed graph. Take \(N\) larger than the memory of the shift. If \(y=Hx\) disagrees with all shifts by \(|i|\le N\), set \(2^{-r}=\min_{|i|\le N}d(T^i x,y)\). Keep the central block of \(x\) through radius \(N+r\). Extend it to a full point \(x'\) so that **no** shift agrees with \(y\) through radius \(r+l\). To handle the next \(l\) positive centers, append \(l\) symbols: each possible agreement would prescribe the whole appended word, so at most \(l\) words are forbidden. Repeat and use the same argument to the left. The original centers already had a mismatch through radius \(r\). By orbit-closure containment,
\[
            2^{-r-l}\le d(Hx',y)
                \le \operatorname{Lip}(H)2^{-N-r-1}.
\]
This is impossible for a fixed sufficiently large \(N\).

**Theorem OS.** Even on the binary full shift there exist single-state-equivalent identifications for which a whole actual orbit is not preserved as an orbit. The ambiguity can have **arbitrarily slow unbounded loss from Lipschitz regularity**. More precisely, given any nondecreasing sequence \(L(n)\to\infty\), one can find a homeomorphism \(F\) fixing each periodic orbit setwise and, on the same space, a generator \(S=F^{-1}TF\) with the same data as \(T\), such that
\[
 d(Gz,Gz')\le 2^{-n}L(n)\quad\text{when }d(z,z')=2^{-n}
                     \text{ and }n\text{ is sufficiently large}
\]
for \(G=F,F^{-1},S,S^{-1}\), yet \(Sx\notin\mathcal O_T(x)\) for some \(x\). In particular the four maps can be Hölder for every exponent strictly below one simultaneously. Both generators are expansive with shadowing, and both have full positive-entropy core. The failure concerns the given identification and even actual orbit membership, without claiming a pair of nonconjugate generators.

**Construction.** Choose an unbounded nondecreasing sequence \(a(n)\ge1\) with \(a(n+1)\le\sqrt2\,a(n)\) and \(2a(n)^2\le L(n)\) for all sufficiently large \(n\). For instance start sufficiently late and use successive minima of this growth allowance and the target bound. Put \(k_0=0\). We construct a point \(x\), positive periods \(p_i\), radii \(R_i\), and cumulative lags \(k_i=k_{i-1}+p_i\).

Start with a nonzero primitive periodic binary sequence \(x_1\) of period \(p_1\). Once \(x_i,p_i\) are fixed, choose \(R_i\) arbitrarily large with
\[
           R_i>10 k_i,\qquad a(\lfloor R_i/2\rfloor)\ge 2^{4k_i}.
\]
Take \(p_{i+1}>10R_i\) and let \(x_{i+1}\) be the periodic sequence of that period given by copying \(x_i\) on \([-R_i,R_i]\) and filling all remaining residues by zeros. This is primitive: its nonempty set of ones lies in a circular interval shorter than half the period, impossible for a union of cosets of any nontrivial translation subgroup. The stabilized central blocks define \(x\). It is nonperiodic since arbitrarily long central segments agree with primitive sequences of increasing periods over many full periods.

Set \(z_i=T^{k_i}x\) and \(d_i\) equal to the least absolute coordinate of disagreement of \(z_{i-1},z_i\). The points agree through radius \(R_i-k_i\) by the period \(p_i\) of the copied central block. Also \(d_i\le p_{i+1}\), since the central copy of \(x_{i+1}\) contains a full period with both offsets and \(p_i\) is not a period of that sequence. Thus \(d_i\) increases and \(z_i\) converges to some \(y\). This limit is outside the orbit of \(x\): if \(y=T^m x\), the agreement with \(z_{i-1}\) through radius \(R_i-k_i\) forces \(m\equiv k_{i-1}\pmod{p_i}\) for all large \(i\), by primitivity. But \(k_{i-1}\to\infty\) and \(k_{i-1}<p_i/10\).

Let \(U_i\) be the cylinder of radius \(d_i+p_i\) centered at \(z_{i-1}\), and \(V_i=T^{p_i}U_i\). They are disjoint since each prescribes coordinates through radius \(d_i\) and the prescriptions differ there. Swap them by \(T^{p_i}\) and \(T^{-p_i}\), fixing the complement, to obtain an involution \(\tau_i\in[[T]]\). Its support lies in a cylinder of diameter \(2^{-d_i}\) containing \(y\). Membership in either piece is decided through radius \(d_i+2p_i\). Therefore \(\operatorname{Lip}(\tau_i)\le 2^{2p_i}\): within one piece this follows from the shift bound, and across pieces the displacement is at most \(2^{-d_i}\) while input distance is at least \(2^{-d_i-2p_i}\).

The partial compositions \(F_i=\tau_i\cdots\tau_1\) and their inverses have Lipschitz constants at most \(2^{2k_i}\). The forward and inverse tails after stage \(i\) move points by at most \(2^{-d_{i+1}}\) and \(2^{2k_i-d_{i+1}}\) respectively, by ultrametricity and application of \(F_i^{-1}\) in the inverse case. Both limits exist uniformly and are inverse homeomorphisms. Each periodic orbit is preserved setwise. For \(d_i\le n<d_{i+1}\), the bound for \(F,F^{-1}\) on pairs at distance \(2^{-n}\) is \(2^{2k_i-n}\le 2^{-n}a(n)\). The sequence \(2^{-n}a(n)\) is decreasing. After the first map and a shift in either direction the distance is at most \(2^{1-n}a(n)\). If it did not grow, apply the monotone bound at \(n\); if it grew, the second loss factor is at most \(a(n)\). Thus the conjugated generators satisfy the asserted bound.

Finally \(F(x)=y\), while \(F^{-1}\) agrees pointwise with some finite inverse composition at every point other than \(y\), since the supports shrink to \(y\). The limit point \(y\) cannot be periodic since \(F\) preserves every periodic orbit and \(x\) is nonperiodic. Thus \(F^{-1}Ty\) lies on the orbit of \(y\), disjoint from that of \(x\). This proves the claim. For simultaneous near-unit Hölder bounds choose \(a(n)\) additionally below \(1+n\).

## 5. Connected fibers remove every modulus assumption

**Theorem OQ.** Let \(T\) be as in OR on a closed connected manifold of dimension at least two. Suppose some power \(T^q\) has a factor \(\pi:X\to Z\), \(\pi T^q=R\pi\), where \(R\) is a homeomorphism. Suppose a family of nonempty fibers has dense union, each of these fibers is path connected and lies over a nonperiodic point isolated in its two-sided \(R\)-orbit, and each contains

* a pair at distance at least \(c>0\) whose forward images under \(T\) converge together uniformly over the family,
* a possibly different pair at distance at least \(c\) whose backward images converge together uniformly.

Then **any homeomorphism** \(H\) preserving each \(T\)-periodic orbit setwise is \(T^k\) for a single integer \(k\). In particular any homeomorphism \(F\) identifying the single-state data of \(T\) with another system as in OR conjugates the maps up to reversal. In this last assertion it is sufficient that the rival generator be any homeomorphism with the same leading state functional after transport.

**Proof.** Every point in a designated fiber is nonperiodic and isolated in its actual two-sided \(T\)-orbit. To justify passage to a power, a forward recurrent point for a homeomorphism is recurrent for every positive power. Indeed, if arbitrarily late return times to shrinking neighborhoods have one common residue \(r\) modulo \(q\), one can concatenate any fixed number of such returns to obtain arbitrarily late returns of that multiple residue. Given a return to a chosen neighborhood, take a still later return sufficiently close to the starting point that its image under the first return time remains in the chosen neighborhood. Iterate this construction, or induct by adding a residue-\(r\) return to the previously constructed one. After \(q\) additions the residue is zero. The same holds for the inverse. Either recurrence would therefore project to recurrence under \(R\) or its inverse, impossible. Nonperiodicity also follows by projection.

By the argument of HY, §1, \(H\) and \(H^{-1}\) preserve every closed two-sided orbit. They thus permute its isolated points. Consequently \(Hx=T^{k(x)}x\) on the designated fibers. The integer is unique there. Along a path in one fiber the closed level sets of this integer partition the parameter interval. Only one is nonempty. Here is the interval argument. If a compact interval meets at least two of a countable disjoint closed partition, it has a compact subinterval meeting at least two and avoiding the first piece. If the first piece meets it, any nonempty complementary interval abutting that piece cannot be monochromatic, by closedness. Otherwise keep the interval. Repeat successively avoiding the enumerated pieces. Nested compactness gives a contradiction. Hence there is one exponent per fiber.

Unbounded positive exponents along a sequence of fibers would send the respective forward pairs a distance tending to zero apart under the single map \(H\), contradicting uniform continuity of \(H^{-1}\). Negative exponents are excluded in the same way by the backward pairs. A finite set of exponents therefore works on a dense set and hence on the whole manifold by closedness. Distinct closed equalities \(H=T^i\) and \(H=T^j\) meet only at points of \(\mathrm{Fix}(T^{|i-j|})\), a finite set by expansivity. The complement of these finitely many intersections is connected. Thus one exponent works everywhere.

For the rival assertion put \(H=F^{-1}SF\). The first part of the proof of OR needs the periodic approximation only on the source side to show that every \(T\)-periodic probability is \(H\)-invariant. This implies setwise preservation, even if the rival does not have shadowing. Indeed a homeomorphism of the finite-dimensional manifold has finite meeting bound, and equality at the constant test forces finite entropy. The conclusion \(H=T^k\) now forces \(|k|=1\) by positive entropy. This proves the assertion.

**Corollary.** For every hyperbolic toral automorphism \(A\) such that \(A^q\) has a proper nonzero rational invariant subspace for some \(q\ge1\), equality of the leading state functional under **arbitrary homeomorphic identification** forces conjugacy or reversal by that identification.

Indeed the subspace defines a closed connected subtorus \(K\). Its lattice is preserved in both directions since the ambient integer matrix is unimodular and the subspace is invariant. The restriction of \(A^q\) to \(K\) and the quotient action on the complementary quotient torus are hyperbolic automorphisms of positive dimension. Both have nontrivial stable and unstable parts by the determinant condition. The quotient is transitive by the elementary Haar Fourier argument. Its nonperiodic points homoclinic to the origin are dense by the excursion construction of A, §1, and each is isolated in its orbit. Their coset fibers have dense union by openness of the quotient. Translating a fixed small nonzero stable and a fixed small nonzero unstable vector of the restriction gives the required pairs on every coset. Convergence for the power implies convergence for the original map by uniform continuity of the finitely many remaining iterates. The factor need not be a product splitting.

For example every product of two cat automorphisms on the four-torus is covered, with no restrictions on their relative expansion rates. So is the upper triangular integral block matrix with cat matrices on the diagonal and an arbitrary integral off-diagonal block. An example irreducible before taking a power is the companion matrix of \(z^4-4z^2+1\). It has no rational root, and a factorization into integral monic quadratics would require either integer constant terms of sum \(-4\) and product one, or an integer square equal to two or six, by comparing odd coefficients. Its squared roots are \(2\pm\sqrt3\), so it is hyperbolic. The square \(B=A^2\) satisfies \(B^2-4B+I=0\), so the span of a nonzero rational vector and its image under \(B\) is an invariant rational plane.

More generally if a positive power is topologically conjugate to a product of transitive positive-dimensional Anosov maps, the fibers of projection to one factor contain the required pairs from local stable and unstable plaques on the other. All properties survive the coordinate homeomorphism by compactness.


## 6. Full topological rigidity in dimensions at least three

The quotient in Section 5 is unnecessary for Anosov maps in the main dimension of interest. Instead of taking fibers of a factor we construct long paths of points isolated in their own orbits. The construction uses a transverse detour inside a single stable or unstable leaf, without any transverse regularity of the foliation.

**Theorem OA.** Let \(T\) be a transitive \(C^1\) Anosov diffeomorphism of a closed connected manifold of dimension \(d\ge3\). Every **continuous self-map** \(H\) carrying each periodic orbit of \(T\) into itself is a single iterate \(T^k\). In particular the single-state functional determines this system up to reversal against **any continuous rival**, with an arbitrary homeomorphism of the state spaces as the identification. Every such identification conjugates the maps or conjugates one to the other's inverse. No Hölder, volume, spectral or product assumption is needed. This includes dimension four.

The proof uses the uniform local plaques and intrinsic contraction estimates of [A](anosov.md). Both stable and unstable dimensions are positive since an invertible map of a nonsingleton compact manifold cannot be uniformly contracting in all directions in either time. Replace \(T\) by its inverse if necessary so that unstable dimension \(u\ge2\). Write \(d_u\) for intrinsic length distance on an unstable leaf. For fixed constants \(C\ge1,0<\theta<1\),
\[
       d_u(T^{-n}x,T^{-n}y)\le C\theta^n d_u(x,y)
\]
by integrating the derivative on the leaf. Each point has a uniform intrinsic neighborhood with coordinates bi-Lipschitz for intrinsic distance, and intrinsic and ambient distances there are comparable by a common constant. Use smaller concentric neighborhoods whenever necessary. These bounds follow by taking the plaques as graphs with uniformly small slopes in tangent coordinates. A path leaving the larger plaque from its center must first traverse a fixed positive ambient distance, so shortcut paths do not affect the comparisons on the smaller plaques.

### 6.1. A detour lemma

Fix any target point \(p\). For every sufficiently small \(\epsilon>0\) every continuous path in an unstable leaf, continuous for the intrinsic metric, has a continuous approximation in the same leaf at uniform intrinsic distance at most \(\epsilon\), whose **entire forward orbit of the path** misses an ambient open ball about \(p\). The radius may depend on \(\epsilon\), but is positive. Moreover the initial endpoint can be kept fixed whenever its forward orbit has positive distance from \(p\).

First fix a block length \(m\). On any unstable leaf \(L\) put
\[
        F_L=\{x\in L:d(T^i x,p)<\delta
                                 \text{ for some }0\le i<m\}.
\]
There is a constant \(C_1\), independent of \(m\), such that on every intrinsic ball of sufficiently small fixed radius \(R_m\), the set \(F_L\) is covered by at most \(m\) intrinsic balls of radius \(C_1\delta\). Indeed choose \(R_m\) so that for each \(i<m\) the whole image lies in a common small intrinsic chart, by the finite derivative bounds. Two points hitting the target at that same time have image distance at most \(2\delta\) ambiently, hence at most a fixed multiple intrinsically. Pull back using contraction. The constants for the radius of each obstruction have no exponential dependence on \(m\). Only the allowed chart size \(R_m\) shrinks.

**Finite block claim.** Every intrinsic path can be changed by at most \(C_2m^2\delta\) uniformly so as to stay at intrinsic distance at least \(\delta\) from \(F_L\), provided \(\delta\) is sufficiently small depending on \(m\). The constant \(C_2\) is independent of the path, leaf and block length.

Here are explicit geometric details. Write \(B\) for a common local bi-Lipschitz constant. At any point, within intrinsic distance \(r=Dm^2\delta\), one can choose a new point at distance at least \(A m\delta\) from \(F_L\). Along a coordinate line of intrinsic reach at most \(r\) take a Euclidean interval of length \(r/B\). The excluded neighborhoods project to intervals of total length at most \(2Bm(C_1+A m)\delta\). First fix a large \(A\) as below, then \(D\) sufficiently large. The estimate uses the obstruction cover on the larger fixed ball of radius \(R_m\), with \(\delta\) so small that \(r+A m\delta\ll R_m\).

Subdivide the original path into finitely many subpaths of diameter below \(r\) and move the vertices as just described. For a single subpath take a chart centered at its original initial vertex. The two new endpoints are in the coordinate ball of radius \(2Br\). Choose an intermediate point in the coordinate ball of radius \(3Br\), and use two straight segments in the chart. Within this larger region, the forbidden \(\delta\)-neighborhood is covered by at most \(m\) Euclidean balls of radii \(B(C_1+1)\delta\), using centers in \(F_L\) whenever the respective hit set is nonempty. Each endpoint has coordinate distance at least \(A m\delta/B\) from all such centers. The proportion of intermediate points whose segment from one endpoint meets a specified ball is at most
\[
              C_u\left(\frac{B^2(C_1+1)}{A m}\right)^{u-1}.
\]
Indeed the directions are in a spherical cap of that angular order, and integration in the ball of radius \(5Br\) about the endpoint changes the volume ratio only by a dimension-dependent constant. Increase \(A\) until the sum over both endpoints and \(m\) balls is less than one for every \(m\); here \(u\ge2\) is essential. Take \(\delta\) small enough that the chart and the ball of radius \(R_m\) contain the whole construction with the indicated buffers. The resulting path avoids every forbidden neighborhood. Parametrize the two segments over the original subinterval. Since both old and new subpaths stay within \(O_B(r)\) of the same original vertex, their uniform distance is at most \(C_2m^2\delta\). This proves the claim.

Now choose \(m\) so large that
\[
                    C C_2m^2\sum_{j\ge1}\theta^{jm}<1/2,
\]
then take \(\delta\) sufficiently small for the finite block claim and \((C_2m^2+1)\delta<\epsilon\). Modify the initial path at time zero by the claim, then at time \(m\) modify its image in that unstable leaf by the same claim and pull the result back to time zero. Continue at times \(2m,3m,\ldots\), always using the current image and the same path parameter. The total later changes seen at any already treated block start are at most \(\delta/2\) intrinsically by the displayed geometric sum. At time zero the paths therefore converge uniformly in intrinsic distance to a continuous path within \(\epsilon\) of the original one. Completeness here also follows directly from the uniform local plaques: each sufficiently small intrinsic Cauchy tail stays in a compact smaller plaque. At each fixed block start its limiting image has intrinsic distance at least \(\delta/2\) from the corresponding \(F_L\), by continuity of finite iterates on the leaves. Consequently the entire forward path misses the ambient \(\delta\)-ball about \(p\). This proves the detour lemma.

**Fixing an endpoint.** Suppose the initial endpoint \(z\) satisfies \(\inf_{i\ge0}d(T^iz,p)=d_0>0\). At the start of every block, \(T^{jm}z\) has intrinsic distance at least \((d_0-\delta)/\max_{0\le i<m}\operatorname{Lip}(T^i)\) from the block's forbidden set. Decrease \(\delta\) once so this exceeds \(A m\delta\). Thus the initial vertex already satisfies the clearance needed in the polygon argument and can be left unchanged at **every** stage. All preceding bounds still hold.

### 6.2. Rigidity along a leaf

Fix a periodic orbit \(P\), a target phase \(p\in P\), and another periodic orbit \(Q\) disjoint from it. The union of the global unstable leaves of the finitely many phases of \(P\) is dense by transitivity and shadowing. On any one such leaf \(L\), the points whose futures tend to \(Q\) are dense in the ambient relative topology. Indeed for any \(x\in L\) follow its past through time zero, bridge by transitivity to \(Q\), then follow that orbit forever. The shadow starts arbitrarily near \(x\) and is asymptotic to it with matched phase in the past, so belongs to the **same** leaf. This argument uses only the local plaque criterion and shadowing.

If \(H\) maps every such point into \(P\cup Q\), then \(H(\overline L)\subset P\cup Q\) by continuity. The closure \(\overline L\) has empty interior in this case. Otherwise that interior would contain a periodic point outside \(P\cup Q\), contradicting periodic containment. For any remaining leaf choose one of the indicated points \(z\in L\) with \(Hz\notin P\cup Q\). Its closed two-sided orbit consists only of its actual orbit and \(P\cup Q\). The orbit-closure argument of [HY, §1](hyperbolic.md) uses **continuity alone** for the inclusion of \(Hz\) in that closure, hence
\[
                              Hz=T^k z
\]
for a unique integer \(k\). The forward orbit of \(z\) has positive distance from \(p\), since its only limit points are in \(Q\) and it never enters \(P\).

Join \(z\) to any other point of \(L\) by an intrinsic path. Use the detour lemma with the initial endpoint fixed. On such a modified path \(\gamma\), all points have past limit set \(P\), uniformly approach \(P\) in negative time by contraction on the bounded intrinsic path, and all forward orbits avoid one common ball \(B(p,\delta)\). No point on the path is periodic. The set
\[
                \{t:H\gamma(t)=T^k\gamma(t)\}
\]
is closed, contains zero, and is **open** in the parameter interval. To prove openness at \(t_0\) put \(w=T^k\gamma(t_0)\notin P\). Choose \(R>0\) with \(T^{-R}w\in B(p,\delta)\), using the past limit set. There is a neighborhood \(V\) of \(w\) with closure disjoint from \(P\) and with \(T^{-R}\overline V\subset B(p,\delta)\). No \(T^j\gamma(t)\) for \(j\ge R\) can meet \(\overline V\), by forward avoidance. Sufficiently negative indices miss it as well, uniformly in \(t\). Thus for every \(t\) the closed orbit inside \(V\) contains only points of one fixed finite list of iterates. Near \(t_0\), \(H\gamma(t)\) lies there by continuity and orbit-closure containment. All indices in the list except \(k\) are locally excluded by nonperiodicity at \(t_0\). This proves openness. Connectedness gives equality on the whole path.

Let the approximation tolerance go to zero, keeping the same anchor \(z\) and exponent \(k\). The arbitrary original endpoint now satisfies \(H=T^k\) there by continuity. Thus **one exponent suffices on the entire global leaf**, and on its closure. No uniform control on the radius of the avoided ball as paths vary is needed.

### 6.3. Finishing the proof

The finitely many leaf closures cover the manifold. Those mapped into \(P\cup Q\) have empty interior, so the remaining finite union of closed pieces already covers the manifold. On each piece \(H\) is a single iterate. Distinct exponents can agree only on the finite fixed sets of bounded nonzero powers by expansivity. Removing these finitely many points leaves the manifold connected. One exponent therefore suffices everywhere by continuity.

For the scalar assertion, a continuous rival with equal functional has finite entropy and finite meeting bound: either failure makes all its positive constant-cap dimensions infinite by [C](caps.md). Periodic containment follows by the source-side positive-entropy approximation of OR and the order-minimal measure argument, with no shadowing or injectivity required on the rival side. The constant test then forces \(|k|=1\). Inversion does leave the response unchanged by the variational formula. This proves OA.

The distinction left by this argument is a surface with two one-dimensional leaves. A small forbidden interval can separate the endpoints on such a leaf, so the detour step does not extend directly. The conclusions in [HY](hyperbolic.md) continue to apply in their stated regularity ranges there.
