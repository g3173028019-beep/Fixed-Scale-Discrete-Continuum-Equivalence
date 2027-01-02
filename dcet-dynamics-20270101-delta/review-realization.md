# Linear resolution of multiplicities and uniform compression review

The [finite directed placement criterion](realization.md) survives the review. Its dimension guarantee improves to an absolute multiple of the intrinsic exponent, **independent of the multiplicity bound**. The price of resolving degeneracies enters the metric constants, the number of labels and the jump cap.

## 1. A linear weighted splitting lemma

Give each vertex \(v\) a nonzero finite-dimensional real Hilbert space \(E_v\) of dimension at most \(b\), and each arrow a nonzero linear map of positive integer cost, with all adjoints present at the same costs. A genuine path means one whose composite is nonzero. An entry path follows nonzero matrix entries of the arrows in specified orthonormal bases. Costs add.

**Theorem RS.** There are bases and a constant \(C_b\) depending only on \(b\) such that every entry path of cost \(m\) connects original spaces joined by a genuine path of cost at most \(C_b m\). No assertion is made about specified entry vectors of the genuine composite.

**Proof.** At \(b=1\) take \(C_1=1\). For larger \(b\) use the first split of [§3](realization.md). A good arrow is a nonzero multiple of an isometry between spaces of dimension \(b\). At a vertex of dimension \(b\) let \(t_v\) be the minimum cost of a string of good arrows followed by a nongood arrow. If no string exists the entire component is good, by the adjoint assumption. Any bases serve there. Otherwise let \(A\) be a minimizing composite. Its Gram matrix \(A^*A\) is nonscalar because the preceding good arrows are scaled isometries and the final arrow either drops dimension or has nonscalar Gram matrix. Split \(E_v\) into its distinct eigenspaces. Their dimensions are at most \(b-1\). Each orthogonal projection is a real linear combination of genuine return paths of cost at most
\[
                     c_v=2(b-1)t_v,
\]
including the identity, by interpolation in \(A^*A\). Leave smaller spaces intact with \(c_v=0\).

Before inducting, include as arrows **all finite nonempty composites of good arrows** in addition to the individual nongood arrows. Give each such composite the sum of its original costs. Restrict these maps to all pairs of split summands by projecting at both ends, retaining nonzero blocks. Charge each block the old cost plus \(c_u+c_v\) for the two endpoints. There is no internal projection charge. This enlarged system has adjoints and maximum dimension \(b-1\), so choose its bases by induction. Every genuine path in it expands into a linear combination of original paths at no greater cost by the projection formula. Some original composite must be nonzero.

Now fix an entry path of the original arrows in the resulting bases. If all arrows are good the claim holds by invertibility. Otherwise trim the initial and terminal good stretches for later reattachment. Keep each nongood arrow as a single projected block. At either endpoint of such an arrow of cost \(w\), \(c_v\le 2(b-1)w\) by using the arrow itself or its adjoint.

Consider any remaining maximal nonempty stretch of good arrows of total cost \(L\), followed by a nongood arrow of cost \(w\). Every vertex on the stretch satisfies \(c_v\le 2(b-1)(L+w)\). Transport the visited unit basis vectors to the first space of the stretch by undoing the orthogonal parts of the prefix products. Consecutive transported vectors have nonzero inner product. Moreover **any** two such vectors in increasing order with nonzero inner product give a nonzero matrix entry of the intervening composite, hence a valid projected arrow of the enlarged system.

Take a shortest increasing subsequence from first to last with consecutive inner products nonzero. Nonconsecutive vectors in it are pairwise orthogonal, since otherwise one could shorten the subsequence. Its odd-numbered vectors form an orthogonal family, so it has at most \(2b\) vectors. The stretch therefore costs at most
\[
                    L+8b(b-1)(L+w)
\]
in the enlarged system. Summing \(L+w\) over all internal good stretches costs at most \(m\), since each following nongood arrow is used at most once. Thus the entire trimmed entry path costs at most \([1+4(b-1)+8b(b-1)]m\) in that system. Induct, expand, and reattach the original trimmed invertible stretches. This proves the result, for example with
\[
                 C_b=1+[1+4(b-1)+8b(b-1)]C_{b-1}.
\]
The enlarged arrows were used only to select bases and prove the bound. The final entry graph has just the original arrows. \(\square\)

For the spectral system write \(G(m)\) for the maximal ball size in that final entry graph. Then
\[
          D(m)\le bG(m),\qquad G(m)\le bD(\lceil C_bm\rceil).
          \tag{RS1}
\]
For the first inequality expand a nonzero composite, starting at one of the at most \(b\) basis vectors of the prescribed spectral space. The second follows from RS. Thus both graphs have exactly the same uniform growth exponent, and even every endpoint power bound agrees. The genuine path growth is defined from the experiment without choosing bases. Combining (RS1) with the grid embedding input and positive implementation of [realization](realization.md), in the infinite bounded-multiplicity case both minima there lie in
\[
                        [\,\rho,C_*\rho\,].
\]
The absolute constant comes only from the grid embedding. No factor growing with \(b\) multiplies the dimension.


## 2. An operator rank bound at arbitrary starting energies

Let \(\mathcal A_e(m)\) be the real linear span of the operators in (RZ1), over all choices of endpoint energy and intermediate data, viewed as maps \(E_e\to L^2\). Write \(r=\dim E_e\). Under the hypotheses of (RZ3), without any uniform multiplicity bound,
\[
                 \dim \mathcal A_e(m)
                     \le r^{3/2}\,V(2m+2).
                 \tag{RS2}
\]
For a simple starting energy this counts **all independently propagated vectors**, including independent vectors ending at the same degenerate energy. For general \(r\), retain (RZ3) as well, since (RS2) and (RZ3) count different quantities.

**Proof.** Choose \(D\) Hilbert–Schmidt orthonormal real maps \(A_i\) in this span. Extend by zero on \(E_e^\perp\). Write \(H=L^2\), and let \(J:\mathbb R^D\to H\otimes E_e\) send the \(i\)-th unit vector to the tensor of \(A_i\) in a fixed orthonormal basis. It is an isometry. The matrices on \(\mathbb R^D\otimes E_e\) have bounds
\[
 \|[A_i^*A_j]_{ij}\|\le r,\qquad
 \|[A_j^*A_i]_{ij}\|\le1 .
 \tag{RS3}
\]
Indeed they are compressions by \(J\otimes I\) of \(I_H\) tensored, respectively, with the rank-one operator \(\Omega\Omega^*\), \(\Omega=\sum_{\alpha=1}^r e_\alpha\otimes e_\alpha\), and with the flip on \(E_e\otimes E_e\). In coordinates the latter contraction is
\(\langle A_i e_\beta,A_j e_\alpha\rangle=(A_j^*A_i)_{\alpha\beta}\). This uses real scalars. The sum \(\sum_i A_i^*A_i\) has trace \(D\) on \(E_e\), hence a unit vector of quadratic form at least \(D/r\).

Run the signed approximation and alternating-cut proof of (RZ3) with these \(A_i\). For clarity, each is a finite linear combination of lists having at most \(m+1\) spectral projections, with projections on both ends. Approximating them in norm by measured signed one-step combinations preserves the same jump count. Approximate the selected unit vector by a normalized finite signed preparation from the constant, using cyclicity. With small fixed error \(\delta\), for even \(k\) the scalar matrix of the \(k\) alternating block expectations has
\[
 \operatorname{tr} H_k\ge(D/r-\delta)^k,\qquad
 \|H_k\|\le[(r+\delta)(1+\delta)]^{k/2}.
\]
The first assertion uses Jensen for the spectral measure of the positive sum of the approximating squared maps. The second follows by (RS3) and continuity, since half the blocks have each orientation.

The reversed lists on the hidden side use the given forward Markov steps. Cutting at the \(k\) pair centers gives a sum of outer products. Restricting the first cut to \(F_k\) of complement mass at most \(e^{-Ak}\) costs rank at most \(|F_k| V(2m+2)^{k-1}\) since adjacent cuts are at most \(2m+2\) jumps apart. The end preparation is independent of \(k\). The norm error is at most \(C_\delta^k e^{-Ak}\) by stationarity, bounded marks and the fixed finite signed lists, including the matrix-size factor in the constant. Choose \(A\) large enough that this error, even multiplied by \(D^k\), is negligible compared with the lower trace bound. The concentration hypothesis gives \(|F_k|=\exp(o(k))\). Bounding the retained absolute trace by rank times norm and taking even \(k\)-th roots gives
\[
            D/r-\delta\le V(2m+2)\sqrt{(r+\delta)(1+\delta)} .
\]
Send \(\delta\) to zero and take arbitrary finite \(D\). \(\square\)

At the constant \(r=1\), this also supplies the round sphere lower bound in §5 of [realization](realization.md). The endpoint count on the unsplit round sphere alone is only \(m+1\), while the propagated vector rank is of order \(m^d\). Indeed products of coordinates of degree at most \(m\) arise by inserting sums of intermediate spectral projections, all finite since multiplication raises the degree by at most one. The distinction matters precisely where the target spaces have high multiplicity.


## 3. Checks on the grid, tails and exactness of the implementation

* **Grid theorem.** [Bernshteyn and Yu, Corollary 1.7](https://arxiv.org/pdf/2302.04727#page=7) applies directly to the connected countable entry graph, ignoring loops and multiple entries. Fix the theorem's exponent tolerance at \(1/2\). Its dimension is \(O(\rho)\) by (RS1). The lower control for large graph distances puts every fiber in a graph ball of a common finite radius, so the uniform size bound follows. Corollary 1.9 there also permits an injective grid map before folding at the cost of a larger bounded edge length.
* **Uniform heat convergence.** For any \(t>0\) and integer \(l\ge1\), the smoothing bound at \(t/(2l)\) gives \(\|\phi_j\|_\infty^l\le C_{t,l}e^{tE_j/2}\). Hilbert–Schmidt summability at \(t/4\) gives \(\sum_j e^{-tE_j/2}<\infty\). This proves absolute uniform convergence of the kernel series on \([t,\infty)\times X^2\) regardless of the enumeration used for the finite cutoff. At each time it agrees with the original continuous kernel everywhere since the reference measure has full support. Joint continuity then gives a strictly positive common lower bound on the required compact time interval. For the tail estimates one uses \(l=1\) with the smaller time \(a/2\), independently of the quadratic kernel estimate at \(a\).
* **Common carrier edge bound.** At fixed grid dimension the reversible chain of [January §10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) with \(D=1\) uses two scalar steps per coordinate. This covers both adjacent all-plus cells and the move from either signed root to a radius-one all-plus cell, including coordinates with zero displacement. All involved step probabilities have a positive lower bound independent of the truncation. The remaining carrier edges need no lower bound, since the perturbation there vanishes.
* **Sender weights.** The first perturbation in (C16) has absolute value at most \(h_m\) before its terminal weight. For the second, after division by \(\zeta_j=e^{-aE_j/2}\), a single summand is bounded before its terminal weight by
\[
        C e^{-aE_j/2} e^{-aE_k}(1+\|\phi_k\|_\infty)
\]
with \(j,k\) in the tail and \(C\) independent of \(m\). Summing this product over the two tail indices and finitely many marks costs \(O(h_m^2)\). Repetition of a low frequency at many carrier sites does not enter the estimate, which holds separately at each site pair. Combined with the preceding lower bounds these are vanishing relative errors on every affected edge.
* **Exact identities.** The two sender weights cancel in (C17) since sign orthogonality forces the same sender. Their dependence only on the sender keeps the right-frequency factor \(e^{-(s-a)E_k}\) in the second kernel. Thus the commutation proof remains valid. Orthogonality against the measured band and its adjoint identities in (C18) require only that both tail indices be outside that band. This holds for large fixed cutoffs. Domination of the perturbations by a small multiple of the respective baseline kernels bounds their weighted operator norms by the same multiple via Jensen, preserving the strict gap on the reducing complement uniformly in time. The argument needs no growth relation between energy and grid distance.

A further consequence is arbitrarily small relative flux asymmetry at the same placement dimension. The product of the baseline kernels is reversible for the stated site weights. If both relative errors are at most \(\delta<1\), the positive entries of the actual product lie between \((1-\delta)^2\) and \((1+\delta)^2\) times baseline, with unchanged support. Hence the absolute log ratio of opposite stationary edge flows is at most \(2\log((1+\delta)/(1-\delta))\). Taking larger finite truncations sends this bound to zero while retaining exactness at each truncation. This is a family of fixed-spacing realizations with possibly increasing jump caps and label counts. It implies no exactly reversible realization.
