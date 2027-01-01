# A single plane curve recovers a stationary process

A full binary shift has identical topological dynamics for many laws. We discard the shift, the labels and even the coordinate axes, retaining the graph of **one** function up to an ambient \(C^1\) change of coordinates. For full-support ergodic binary processes with continuous positive conditional probabilities this object determines every word probability up to exchanging the two bits. The graph itself has Hausdorff dimension one throughout. The information is in its singular variation.

## 1. The invariant

Let \(\mu\) be the law of a stationary ergodic binary stream written as \(x=\sum_{j\ge1}2^{-j}s_j\) on \([0,1]\), \(s_j\in\{0,1\}\). Set \(F_\mu(x)=\mu[0,x]\) and \(\mathcal G_\mu=\{(x,F_\mu(x))\}\). Assume full symbolic support and continuous strictly positive conditional probabilities \(g_i(z)\) for the first symbol \(i\) given the remaining tail \(z\), in the symbolic topology.

**Theorem G.** The following are equivalent.

1. A \(C^1\) diffeomorphism of plane neighborhoods carries the unlabelled compact curve \(\mathcal G_\mu\) onto \(\mathcal G_\nu\) for two laws in the stated class.
2. The stationary word laws agree up to simultaneous bit complement.

Except for the fair independent law, the restriction to the graph must be either the identity or the half-turn \((x,y)\mapsto(1-x,1-y)\). For orientation-preserving ambient changes the result extends to all full-support binary ergodic laws of positive entropy.

In specified coordinates the word probabilities are simply the dyadic increments of the function. The issue is rigidity after discarding those coordinates. The entropy \(h\) divided by \(\log2\) gives the dimension of the Stieltjes measure. Indeed Shannon–McMillan–Breiman gives the rate for dyadic cells. At a sampled point their mass and that of the same-radius ball have logarithms differing by \(o(j)\) at level \(j\), since the total mass of cells whose neighbors and themselves carry more than \(e^{\eta j}\) times the cell mass is at most \(3e^{-\eta j}\). Apply Borel–Cantelli for rational \(\eta>0\). For background see [Wu and Verdú](https://www.stat.yale.edu/~yw562/reprints/renyidim.pdf).

The conditional entropy formula gives \(h>0\) and equality \(h=\log2\) only for fair independent bits. Otherwise \(F_\mu\) is a strictly increasing singular homeomorphism. Its derivative is zero Lebesgue-almost everywhere. Its inverse is singular as well, since \((F_\mu)_*\mu\) is uniform and \(\mu\) is singular to length. The two projection measures of the graph parameterizing its increments are mutually singular with full support.

We use [Hochman's geometric rigidity theorem, Theorem 1.1](https://arxiv.org/abs/1008.3548). If \(\eta,\xi\) are ergodic for doubling and have intermediate dimension, the derivative of a local diffeomorphism taking a positive piece of \(\eta\) to an equivalent piece of \(\xi\) has absolute value in a discrete multiplicative coset \(c\,2^{\mathbb Z/N}\) there almost surely. For self-equivalence the coset is \(2^{\mathbb Z/N}\), with \(N\) depending only on the measure. That uniformity across different maps will matter.

## 2. The axes are intrinsic as a pair

Parametrize the graph by \(x\). Its coordinate increments are mutually singular positive measures \(dx,dF_\mu\) of full support. For a \(C^1\) plane map the chain rule along this continuous curve of bounded variation uses those increments with the two columns of the differential as coefficients. This follows by partitioning the curve into small subarcs, using the uniform first-order remainder and finite total variation. A map onto another such graph either preserves or reverses order. After a half-turn on the target assume order preservation.

The two transformed coordinate increments are mutually singular positive measures, being pullbacks by the same homeomorphism of \(dx,dF_\nu\). Each column of the differential consequently has nonnegative entries with product zero, first almost everywhere for its own source measure and then everywhere on the arc by continuity and full support. Invertibility forces a positive diagonal or a positive anti-diagonal matrix. The choice is constant by connectedness. The fair graph is a regular straight arc. A nonfair graph cannot be a regular \(C^1\) arc since the tangent axes would both have to occur densely by the two singular increments. Equivalently a map taking it onto the diagonal line would have two parallel columns everywhere.

In the diagonal case the coordinates on the graph are \(u(x),v(F_\mu(x))\) for increasing \(C^1\) interval diffeomorphisms with positive derivatives, by integration along the arc. Thus
\[
                       F_\nu(u(x))=v(F_\mu(x)).
\]
The measure \(u_*\mu\) is equivalent to \(\nu\), with density bounded above and below. Hochman's theorem puts \(u'\) in one discrete coset almost everywhere for \(\mu\). Its continuity and full support force it constant. Endpoints give \(u(x)=x\). Two equivalent ergodic invariant probabilities of the same doubling map coincide, so \(v\) too is the identity.

## 3. Interchanging the axes

In the anti-diagonal case there are increasing \(C^1\) diffeomorphisms \(u,v\) with \(F_\nu(u(F_\mu(x)))=v(x)\). Set \(h=u\circ F_\mu\). Then \(h_*dx\) is equivalent to \(\nu\). Define \(b_i(x)=(x+i)/2\) and \(B_i=h\circ b_i\circ h^{-1}\). These maps send \(\nu\) to measures equivalent to \(\nu\) on their respective image intervals because \(b_i\) has that property for length. At every nondyadic \(x\),
\[
          B_i'(h(x))=
              \frac{u'(F_\mu(b_i x))}{u'(F_\mu(x))}\, g_i(z(x)), \tag{G1}
\]
where \(z(x)\) is the binary expansion. Indeed the increment of \(F_\mu\) on \(b_i I\) is \(\int_I g_i(z(t))\,d\mu(t)\) by stationarity and conditioning. Shrinking intervals to \(x\) proves (G1) by continuity in the coding topology. The expression is bounded above and away from zero. Hence each \(B_i\) is bi-Lipschitz and \(C^1\) in the sense of a Whitney restriction on every compact subset of the domain avoiding the countable exceptional set. For this assertion, (G1) varies continuously away from those points and secant slopes converge uniformly there on compact subsets, by the increment formula.

Exhaust the nondyadic-image domain up to a \(\nu\)-null set by compact sets. On each compact set extend the restriction to a \(C^1\) increasing diffeomorphism of the line. On a complementary gap interpolate the endpoint derivatives by a positive continuous derivative of mean equal to the chord slope, using short linear ramps to a constant middle value. On small gaps a fixed ramp fraction works because both endpoint derivatives and the chord slope coalesce in difference and have a positive lower bound. Extend exterior rays linearly. The extension agrees also in inverse on the image of the compact set. Thus self-equivalence on that piece permits applying Hochman's theorem to (G1) with one common \(N\).

Pulling back by \(h\), the lattice relation holds length-almost everywhere in \(x\). The right hand side of (G1) is continuous on the full symbolic space, keeping both expansions of every dyadic point. Length has full symbolic support. Hence everywhere
\[
            \log g_i(z)+\beta(iz)-\beta(z)\in
                      (\log2)\mathbb Z/N,\qquad
            \beta(z)=\log u'(F_\mu(x(z))).                       \tag{G2}
\]
The left side is locally constant of a fixed finite depth by compactness. Write its exponential as \(a_i(z)\) and put \(w=e^{-\beta}\). Normalization gives \(w(z)=\sum_i a_i(z)w(iz)\). This positive continuous solution depends on only finitely many symbols. Indeed if two tails share the determining prefix of every \(a_i\), iteration over prepended words gives identical lists of positive weights. The ratio of the sums lies between the extreme ratios of \(w\) at tails with a common long prepended word. Both extremes tend to one uniformly. Thus \(w\) is finite valued. Since it descends to a continuous function on a connected interval, it is constant.

Now \(g_0,g_1\) are powers of \(2^{1/N}\) with negative integer exponents and sum to one. They must both equal \(1/2\). Indeed \(1,2^{1/N},\ldots,2^{(N-1)/N}\) are independent over the rationals by Eisenstein's criterion. Reducing exponents modulo \(N\) leaves only positive coefficients, so both exponents are multiples of \(N\). The only pair of ordinary negative powers of two summing to one consists of two halves. This forces fair independent bits, already excluded. Thus an axis exchange is impossible. The identity and half-turn give the converse and complete the proof.

## 4. A geometric inverse for a smooth heat observation

Take any nonconstant smooth sensor \(p\) on a closed connected Riemannian manifold, with \(0<p<1\), at any fixed positive time. Given the stationary heat process draw independent conditional bits with probability \(p\). The output is stationary and ergodic. Reversibility, strict heat positivity and the common-suffix estimate of [the earlier filter proof](../dcet-fractals-chaos/approximation.md) give continuous positive conditional probabilities for the first digit given its tail. It cannot be independent: its lag-one covariance is
\(\langle p-\bar p,K(p-\bar p)\rangle>0\)
by positive injective heat. Starting at \(\bar p=1/2\), zero strength gives the diagonal line while every nonzero strength gives singular variation. Thus these functions arise without inserting a Cantor alphabet into the domain.

By Theorem G the unlabelled curve already fixes the binary law up to complement. Apply [I1–I2](inverse.md) to a separating target. The curve determines its minimal manifold and sensor up to isometry and \(p\leftrightarrow1-p\) once the time unit is specified. Every other smooth realization at the same time projects to it by a Laplace-intertwining Riemannian submersion. This covers a generic direction in a sufficiently high finite complete band. No separation of scalar forecasts or measured hidden state is required.

For the one Fourier bit of [Theorem 24](../dcet-fractals-chaos/scalar-torus.md) the curve gives the active coefficients by the finite power-sum reconstruction, hence the exact minimum \(d+1\) for the stationary reversible word problem. If discrete marks fall outside the probability range, the curve is still determined by the shared word products, even though a pointwise implementation at that strength would require an additional positivity check.

## 5. Failure below differentiable equivalence

The regularity assumption on the ambient transformation has force. Every increasing continuous graph \(F\) from zero to one is a Lipschitz graph of \(v=F(x)-x\) over \(u=F(x)+x\in[0,2]\) with Lipschitz constant at most one. Extend this graph function \(v_F(u)\) constantly beyond the endpoints. For any two such functions the plane shear
\[
                      (u,v)\longmapsto (u,v+v_G(u)-v_F(u))
\]
is globally bi-Lipschitz and takes one graph to the other. Even the diagonal can be obtained this way. Thus in this inverse problem the ambient bi-Lipschitz class loses every bit of the law, whereas \(C^1\) equivalence retains it entirely up to simultaneous complement.
