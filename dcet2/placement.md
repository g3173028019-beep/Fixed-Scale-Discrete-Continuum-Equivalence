# Sharp integer bounds for separated placement

The [intrinsic dimension theorem](placement_realizations.md) and [joint spectrum](placement_lift.md) apply these bounds to exact words and closed spectral cutoffs. [Matched growth examples](placement_examples.md) and [transitive supports](placement_transitive.md) exhibit the two critical alternatives on the four-torus. [Equal-Hirsch rigidity](placement_degree.md) and [its manifold extension](placement_manifolds.md) address regular maps into more general targets.

## 1. The placement theorem

Let \(X\) be a connected graph, with path length one on each edge, and set
\[
 V_X(r)=\sup_{x\in X}|B_X(x,r)|,\qquad
 \rho(X)=\limsup_{r\to\infty}\frac{\log V_X(r)}{\log r}.
\]
Allow infinite values. Write \(e(X)\) for the least positive integer \(k\) for which the vertices admit a uniformly separated placement in \(\mathbb R^k\) with bounded edge jumps. Both constants are global. A rescaling gives any prescribed positive spacing. Equivalently there is an injective Lipschitz map into \(\mathbb Z^k\) for the maximum norm. Indeed, round a sufficiently dilated separated placement to its nearest lattice points. There is no required lower bound on the distance between images of distant pairs beyond uniform separation.

**Theorem P.** For any positive integer \(k\), either of the following conditions suffices for \(e(X)\le k\).

1. \(\rho(X)<k\).
2. For some \(b>2k+2\) and every sufficiently large \(r\),
   \[
       V_X(r)\le C r^k(\log r)^{-b}.
       \tag{P1}
   \]

In particular, for every connected graph of finite exponent,
\[
 \boxed{\quad \max(1,\lceil\rho(X)\rceil)\le e(X)
                    \le \lfloor\rho(X)\rfloor+1.\quad}
 \tag{P2}
\]
The lower bound is packing. Infinite exponent precludes finite placement. At every positive integer exponent \(k\), both \(k\) and \(k+1\) occur as the minimum, even among graphs with the uniform bound \(O(r^k)\). For \(k\ge2\), the latter value can still occur under (P1) with any specified \(0\le b<k\). See [the sharpness examples](placement_examples.md). The range \(k\le b\le 2k+2\) is left open by these estimates.

The first condition implies the second, since a strict power saving absorbs any fixed logarithm. The proof redistributes the images of vertices, one scale at a time, preserving a density bound on **every translate** of a cube. A correlated displacement gives each vertex a uniform marginal and has a deterministic Lipschitz bound. Concentration and the local lemma are used only for finitely many target cubes at one scale.

For context, [Krauthgamer and Lee](https://homes.cs.washington.edu/~jrl/papers/pdf/dim.pdf) treat unit jumps, where local congestion alone can require many coordinates. [Bernshteyn and Yu, Corollary 1.9](https://arxiv.org/pdf/2302.04727#page=7) give an injective coarse embedding in \(O_\epsilon(\rho)\) coordinates with lower compression of order \(r^{1-\epsilon}\). Theorem P optimizes the integer bound with an arbitrary finite jump cap and positive separation. It does not assert a coarse lower compression or a Borel choice over families of components.

## 2. Local fields with uniform marginals

**Lemma P1.** Let \(Y\) be a nonempty finite metric space and \(H>0\). Write \(N=\sup_x|B_Y(x,H)|\), \(a=\log(1+N)\). There are random variables \(U(x)\), each uniform on \([0,1]\), with the following two properties.

* \(U(x)\) depends only on independent seeds in \(B_Y(x,H)\).
* Every realization satisfies
  \[
        |U(x)-U(y)|\le 4a\,d(x,y)/H.
        \tag{P3}
  \]

**Proof.** Give every \(z\) an independent exponential variable \(T_z\) of rate one conditioned to belong to \([0,a]\). Form
\[
        W(x)=\max_z \{T_z-(a/H)d(x,z)\}.
\]
The self term is nonnegative. Terms from distance greater than \(H\) cannot affect the maximum. Every realization of \(W\) is \(a/H\)-Lipschitz.

Write \(F_x\) for the distribution function of \(W(x)\). It is continuous and \(2\)-Lipschitz. To see this, differentiate the finite product of the distribution functions of the shifted variables at a regular threshold \(t\in(0,a)\). Write \(p_z\) for the probability that the corresponding shifted variable exceeds \(t\). Where its density is nonzero, the density equals
\[
           p_z+\frac{1}{e^a-1}.
\]
Thus the derivative of the product is at most the probability that exactly one variable exceeds \(t\), plus \(N/(e^a-1)=1\). There are no atoms at the finitely many breakpoints.

Now put \(U(x)=F_x(W(x))\). Its law is uniform. If \(h=(a/H)d(x,y)\), the pathwise bound implies \(F_y(t-h)\le F_x(t)\le F_y(t+h)\). The \(2\)-Lipschitz bound gives \(\|F_x-F_y\|_\infty\le 2h\). Evaluation at \(W(x),W(y)\) proves (P3). The distribution functions are deterministic, so the seed dependence has not increased. \(\square\)

## 3. A density bound at successively smaller scales

Work on an arbitrary finite subset \(Y\subset X\) with the ambient metric. Constants below are uniform in this subset. For a map \(f:Y\to\mathbb R^k\) use the maximum norm and define
\[
 D_R(f)=\sup_{z\in\mathbb R^k}
          R^{-k}\#\{x:f(x)\in z+[0,R]^k\}.
\]
Choose \(\eta>0\) so small that \(b>(2+\eta)k+2+2\eta\). At integer levels \(j\) use
\[
 R=2^j,\qquad r=R/2,\qquad H=R j^{2+\eta},\qquad
 \delta=j^{-1-\eta}.
\]
A cap \(A\ge1\) with \(D_R(f)\le A\) will be replaced by \(A(1+\delta)^{k+1}\) at radius \(r\).

Take \(k\) independent copies of the field in Lemma P1 on \(Y\) and form
\[
      f'(x)=f(x)+R\, (U_1(x),\ldots,U_k(x)).
\]
By (P1) the Lipschitz constant increases by at most
\[
       4R\log(1+V_X(H))/H\le C_1 j^{-1-\eta}.
       \tag{P4}
\]
In particular, starting from a constant map at any larger level, the Lipschitz constants are bounded by the fixed number \(L=1+C_1\sum_{i\ge2}i^{-1-\eta}\). This bound holds for every displacement choice.

For a cube \(Q\) of side \(s=(1+\delta)r\) let \(Z_Q=\#\{x:f'(x)\in Q\}\). The marginal laws and Fubini give the exact mean estimate
\[
 \mathbb E Z_Q
 =R^{-k}\int_Q
      \#\{x:f(x)\in u-[0,R]^k\}\,du
 \le A s^k=:M.
 \tag{P5}
\]
Using all translates in \(D_R\) avoids a constant factor of density loss at each step.

The indicators of contributions to \(Z_Q\) depend only on seeds at distance at most \(H\) from their respective vertices. A greedy coloring of the vertices, declaring distances \(\le 2H\) to be conflicts, uses at most \(m=V_X(2H)\) colors. The variables in each color class are jointly independent. For \(t>0\), Hölder's inequality applied to the \(m\) classes gives
\[
 \mathbb E\exp(tZ_Q/m)\le
      \exp((e^t-1)\mathbb E Z_Q/m).
\]
Indeed each Bernoulli variable of mean \(p\) contributes \(1+p(e^t-1)\le\exp(p(e^t-1))\) before taking the \(m\)-th root. Taking \(t=\log(1+\delta)\) and using \(0<\delta\le1\),
\[
 \Pr[Z_Q>(1+\delta)M]
 \le\exp(-\delta^2 M/(3m))
 \le\exp(-c j^{b-(2+\eta)k-2-2\eta}).
 \tag{P6}
\]
The last inequality uses \(M\ge r^k\) and (P1).

Take the cubes \(Q=z+[0,s]^k\) based at \(z\in\delta r\,\mathbb Z^k\). Every translate of \([0,r]^k\) is contained in such a cube. Omit the cubes with no candidates \(x\) satisfying \(f(x)\in Q-[0,R]^k\). Only finitely many remain. An event in (P6) depends on seeds within distance \(H\) of its candidates. Events with overlapping seed sets have candidates \(x,y\) with \(d(x,y)\le2H\), so their base points are within \(2LH+2(R+s)\) in the maximum norm. Their dependency degree is at most
\[
        \left(3+\frac{4LH+4(R+s)}{\delta r}\right)^k
          \le C_2 j^{(3+2\eta)k}.
        \tag{P7}
\]
Crucially this is polynomial in the **level** \(j\), independent of \(|Y|\). Since the exponent in (P6) is positive, the symmetric Lovász local lemma avoids all these events at once whenever \(j\ge j_0\) for a fixed \(j_0\). In the usual notation the condition is \(e p(D+1)\le1\), with the probability cap \(p\) from (P6) and dependency degree \(D\) from (P7). It follows that
\[
             D_r(f')\le A(1+\delta)^{k+1}.
             \tag{P8}
\]

Choose \(J\ge j_0\) so large that \(|Y|\le2^{Jk}\). The zero map satisfies the first cap \(A=1\) at level \(J\). Apply the finite construction successively for \(j=J,\ldots,j_0\), making a new choice with the previous map fixed at every step. By (P4) and (P8) the last map has Lipschitz constant at most \(L\) and satisfies
\[
       D_{2^{j_0-1}}(f_{\rm last})
          \le \prod_{j\ge j_0}(1+j^{-1-\eta})^{k+1}<\infty .
\]
Consequently every unit lattice cube contains at most a fixed integer \(M_0\) images, counted with multiplicity. In each half-open unit cube, assign its occupants distinct integers \(q_x\in\{0,\ldots,M_0-1\}\). The map
\[
       x\longmapsto M_0\lfloor f_{\rm last}(x)\rfloor+q_x e_1
\]
is an injection into \(\mathbb Z^k\), with jumps at most \(M_0(L+2)\) on edges. The floor acts coordinatewise.

For the infinite graph take finite balls increasing from a root and translate each resulting injection to send the root to zero. On each fixed ball all image points now belong to a single finite lattice box, by the common jump cap along shortest paths. A diagonal subsequence gives an injection of \(X\) with the same cap. This is compactness of placement of the fixed vertices and edges. No elementary spacing is taken to zero. \(\square\)

## 4. Consequences for exact observations

For a fixed observation record, first consider all admissible countable realizations **before** Euclidean placement. Include all of the required mass, symmetry, cutoff, multiplication and word conditions in this class. Write \(\rho_*\) for the infimum of the uniform growth exponents of their connected support graphs, using the union of the supports for any finite list of steps. An empty class has infimum \(+\infty\). Provided the geometric requirement is only positive separation and bounded jumps, the minimum positive Euclidean dimension \(n_*\) satisfies
\[
  \max(1,\lceil\rho_*\rceil)\le n_*\le \lfloor\rho_*\rfloor+1
             \quad(\rho_*<\infty).
       \tag{P9}
\]
Indeed an integer strictly greater than the infimum strictly exceeds the exponent of at least one realization. No attainment of the infimum is necessary. If \(\rho_*=\infty\), no finite dimension works. When \(n_*\) is finite every larger dimension works by inclusion. In particular nonintegral \(\rho_*\) determines the minimum exactly. At a positive integer \(k=\rho_*\), any realization satisfying (P1) gives \(n_*=k\). If every realization violates \(V_X(r)=O(r^k)\), then \(n_*=k+1\).

The exponent in (P9) may be formed directly from the [phase-rank criterion](../equivalence_20261227b/universal_struct_phase.md) or the [rooted criterion](../equivalence_20261227b/universal_struct.md) whenever their record hypotheses apply. Theorem P controls the geometry of an already valid extension. It does not turn arbitrary finite-rank arrays into a stochastic extension.

For example, [EV](../equivalence_20261227b/end_volume.md) has graph exponent \(3d+2\), hence embeds with bounded jumps in \(3d+3\) coordinates by this proof. The nonabelian product obstruction there excludes \(3d+2\) for that graph. A different admissible compact-error graph with growth \(O(r^{14}/(\log r)^b)\) for \(b>30\) would already imply a fourteen-coordinate upper bound on the first four-torus band. Nothing in Theorem P constructs that graph or rules out other admissible comparisons in thirteen coordinates.

## 5. Placement within fibers, with sublinear displacement

The same argument controls the size of the auxiliary coordinates measured from an arbitrary origin. The given labels here may be any set-valued invariant of a separate construction, with no metric on their range.

**Theorem PF.** Let \(V_X(t)=O(t^q)\) for some finite \(q\), and let \(\xi:X\to A\) be any function. Suppose
\[
 W_\xi(t)=\sup_{x\in X,\ a\in A}|B_X(x,t)\cap\xi^{-1}(a)|=O(t^p).
\]
If \(k>p\) is an integer and \(p/k<\gamma<1\), there is a map \(J:X\to\mathbb Z^k\), zero at a chosen root, such that
\[
 (\xi,J)\text{ is injective},\qquad
 \|J(x)-J(y)\|_\infty\le C_\gamma d_X(x,y)^\gamma .
 \tag{PF1}
\]
If \(\xi\) already uses some Euclidean coordinates with separated distinct values and bounded jumps, the new coordinates complete a placement while keeping \(\xi\). For \(p=0\) bounded additional coordinates suffice.

**Proof.** In Section 3 take the supremum defining \(D_R\) separately on each fiber, and require (P8) on every fiber simultaneously. For \(R=2^j\), use \(H=j R^{1/\gamma}\), \(\delta=j^{-2}\). Each target event counts only candidates in its own fiber. In (P6) the number of colors may now be taken to be \(W_\xi(2H)\), since each concentration estimate concerns one fiber. Consequently the probability cap becomes
\[
        \exp(-c R^{k-p/\gamma}j^{-4-p}).
\]
For the local lemma, a given event has \(O(A R^k)\) candidates, by covering its candidate cube by boundedly many \(R\)-cubes and using the fiber cap. A candidate can share seeds only with \(O(H^q)\) other vertices. Each such vertex is a candidate in \(O_k(\delta^{-k})\) events, all indexed by its own fiber. Hence the dependency degree is at most \(O(A R^k H^q\delta^{-k})\), polynomial in \(R\). The caps \(A\) stay bounded by the product in Section 3. The probability cap beats this polynomial at all sufficiently large levels by \(k>p/\gamma\).

Each added displacement has oscillation between a pair at distance \(t\ge1\) bounded by
\[
       C\min\{R,R^{1-1/\gamma} t\},
\]
using (P3) and \(\log(1+V_X(H))=O(j)\). Sum over the dyadic \(R\le t^\gamma\) and then over \(R>t^\gamma\). The two geometric sums are \(O_\gamma(t^\gamma)\). The final integer coding uses distinct residues only within a given fiber and a given unit cube. It adds a bounded error to a fixed multiple of the oscillation. The same rooted subsequence gives (PF1). When \(p=0\), each fiber itself has bounded size by exhausting balls, so distinct bounded residues suffice. \(\square\)

Conversely (PF1) implies \(W_\xi(t)=O(t^{k\gamma})\) by packing. Thus for \(k>\limsup\log W_\xi(t)/\log t\) the infimum of achievable positive exponents in (PF1) is exactly
\[
        k^{-1}\limsup_{t\to\infty}\frac{\log W_\xi(t)}{\log t}.
\]
This includes the constant label, where it gives the sharp infimum \(\rho(X)/k\) for the upper displacement exponent of a separated injective placement. Attainment at the infimum is a separate question.
