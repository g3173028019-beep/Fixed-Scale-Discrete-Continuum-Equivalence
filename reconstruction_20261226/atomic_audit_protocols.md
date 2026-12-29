# Exact local realization of finite repeated-observation protocols

26 December 2026. This extends [the bounded-degree theorem](bounded_degree.md) from static data or finitely supported reached spectra to **every fixed finite list of insertion and waiting patterns on a closed real-analytic Riemannian manifold**. Intermediate products can have infinite Laplace spectral support. The argument first gives a more general sufficient criterion for smooth metrics. The [audit of the underlying construction](atomic_audit.md) records the analytic inputs and the localization checks.

## 1. Result

Take a closed connected real-analytic \(d\)-manifold, \(d\ge2\), with a real-analytic Riemannian metric and probability volume \(\mu\). Let \(B\) be the entire real Laplace spectral space through a fixed \(\Lambda>0\), including 1. Fix a finite protocol of stationary correlations on **all** arguments from \(B\) of the form
\[
 \int f_1 H_\tau^{n_1}
       \big(f_2\cdots H_\tau^{n_{m-1}}f_m\big)\,d\mu,
 \qquad H_\tau=e^{-\tau\Delta},\quad n_i\in\mathbb N_0 ,
\]
with multiplication nested from the right. All the lists of integers are fixed before choosing the step. Also allow any fixed finite list of smooth static integrands. Write \(D=\operatorname{diam} M,\ \ell=\min(D,\sqrt\tau)\).

**Theorem UA.** For each fixed \(\tau>0\) there exists a single finite reversible stochastic matrix \(P\), with positive site weights, positive holding probabilities, and positive semidefinite as an operator, with the following properties.

1. The whole spectral subspace for multipliers at least \(e^{-\tau\Lambda}\) is the isometric image of \(B\) by evaluation, with precisely the prescribed action. All the specified tensors agree exactly and all the additional static integrands integrate exactly.
2. The sites have separation at least \(c\ell\), covering radius at most \(C\ell\), and individual masses between \(c(\ell/D)^d\) and \(C(\ell/D)^d\). The cardinal is comparable to \((D/\ell)^d\).
3. All jumps have length at most \(C\ell\), the maximum degree is bounded by \(C\), and the graph is connected. With edge length \(\ell\), graph and geodesic distances between sites are comparable.

Constants can depend on the fixed geometric data, band, protocol and extra functions, independently of the chosen positive step. For steps bounded below by any fixed positive number, the same conclusion holds on any closed **smooth** Riemannian manifold. In that range the sites can even be kept fixed, with weights and transition allowed to vary.

For example the warped four-torus with metric coefficients expressed using \(1+c\sin^2 x\) in [Proposition C](time_moments.md) is analytic for the indicated \(c>0\). It has such local models for every preassigned finite protocol, even though no finite transition can match the four-insertion tensor at **all** integer waits. The constants of UA are not uniform in the length or number of prescribed waiting patterns. The [smooth counterexample and positive-definite refinement](atomic_audit_obstruction.md) show both why the regularity issue matters and how to make the positive time step invertible.

## 2. The smooth criterion for short steps

Use \(t=\tau/2\), \(l=\sqrt t\), and an auxiliary half-step \(H_t\). Traverse each requested word on a real basis of \(B\), starting at 1. Record each multiplication by a basis function, and implement a delay \(n\) by \(2n\) successive applications of \(H_t\). Define finite-dimensional spaces
\[
 \begin{split}
 U_t&=B+\operatorname{span}\{\text{inputs to individual half-steps}\},\\
 X_t&=U_t+H_t U_t,\\
 W_t&=\operatorname{span}\{fg:f,g\in X_t\}
       +\operatorname{span}\{\text{terminal words and the extra static integrands}\}.
 \end{split}
\]
All three dimensions are uniformly bounded for the finite protocol. Here is a sufficient condition on a smooth manifold for all sufficiently small positive \(t\).

* The unit vectors of \(X_t\) in \(L^2(\mu)\) have bounded \(C^k\) norms for every fixed \(k\). There are a fixed integer \(J\) and \(c>0\) such that for every \(x\in M\), every such unit vector has the norm of its jets through order \(J\) at \(x\) at least \(c\).
* The \(L^2\) unit vectors of \(W_t\) have uniformly bounded \(C^k\) norms for every fixed \(k\). No jet lower bound on this product space is required.

**Proof under these conditions.** Use the high-order local cubature of [L1](local_realization.md) with the global correction on an orthonormal basis of \(W_t\). This works uniformly. The initial Gram of this basis differs from the identity by \(O(h^p)\) by the uniform \(C^p\) bounds for its elements and their products, so the final weight factors remain \(1+O(h^p)\), uniformly. Take \(h=K^{-2} l\), with the same order of choosing fixed parameters as in Theorem U.

Use the piecewise restrictions of **\(X_t\)** in the construction of the compression \(E\) in U. Uniform jets and \(C^k\) bounds give (U1) and (U2) with uniform constants for \(X_t\) and its subspace \(U_t\). In particular
\[
 \eta=C h^{p-2J},\quad
 \|E\|\le(1+\eta)^{1/2},\quad E^*E f=f+O_{L^2}(\eta\|f\|_2)
                 \quad(f\in X_t).
\]
The last equation holds because \(E^*E\) maps back into the piecewise space and is within \(\eta\) of the identity on that space. Let \(\Phi\) be evaluation of an orthonormal basis \(u_j\) of \(U_t\), and \(\Psi\) evaluation of \(H_t u_j\). These are the **input and output** matrices. They need not have the same span. For \(A_0=E H_t E^*\) one has
\[
 \|A_0\Phi-\Psi\|_{L^2(w)}\le C\eta,\qquad
             \Phi^*\Psi=(\langle u_i,H_tu_j\rangle)_{ij}.
\]
Indeed \(E\) on \(H_t U_t\subseteq X_t\) evaluates exactly and the global rule integrates the displayed products. Thus the defect is compatible with the local symmetric correction L2. It has entries bounded by \(C h^{-d/2}\eta\). Use L2 with radius \(l\), with the local Gram lower bound obtained by summing (U2) over cells inside a cutoff ball as in U. The correction enforces \(A\Phi=\Psi\) and has kernel size \(O(l^6)\) for order \(p>B_{\rm corr}+2J+d/2+6\), where \(B_{\rm corr}\) is the exponent in L2.

The spectral comparison still uses only the **original** \(b=\dim B\) and first omitted eigenvalue \(\lambda_+>\Lambda\). Removing the rank-at-most-\(b\) part of \(H_t\) before compression bounds \(\lambda_{b+1}^{\downarrow}(A_0)\) by \((1+\eta)e^{-t\lambda_+}\). The exact action on \(B\) follows since \(B\subset U_t\). The remainder of U applies verbatim to the row bounds and the spectral comparison. For clarity, the symmetric long-edge replacements need to annihilate only \(\Phi\). They do so by the uniform local interpolation bound for \(U_t\), with constants independent of \(t,K\). The resulting stochastic \(Q\) has \(Q\Phi=\Psi\), and both signs of the spectrum outside the observed band have modulus below \(e^{-t\Lambda}\). The target matrix is \(P=Q^2\). Every propagated intermediate state used in the protocol is then transported correctly at each site. Ordinary evaluation transports every multiplication, and the rule for \(W_t\) integrates the terminal states. This proves the finite tensor identities by multilinearity. No finite spectral support of \(X_t\) was used.

## 3. Why the smooth criterion holds for analytic metrics

The difficulty is that as \(t\) varies, individual words stay smooth but their span can become nearly linearly dependent. Bounds on the original functions alone do not control unit vectors in that span. The following argument excludes a loss of rank hidden in a term flat at \(t=0\). It does **not** assume convergence of the heat Taylor series there.

### 3.1 Analytic vectors and multiplication

Let \(\mathcal E_a\) be the complex Hilbert space with norm
\(\|f\|_a=\|e^{a\sqrt\Delta}f\|_2\), \(a>0\). On a compact analytic Riemannian manifold the real-analytic functions, complex values permitted, form \(\bigcup_{a>0}\mathcal E_a\). This is Seeley's characterization for a positive analytic elliptic operator of order two, recalled in [Dasgupta and Ruzhansky, equation (2.6)](https://arxiv.org/pdf/1410.2637#page=4). One may use \(1+\Delta\) to ensure strict positivity. Replacing the exponentially weighted coefficient supremum by the weighted square sum changes only the positive weight parameter, since \(\sum_j e^{-c\sqrt{\lambda_j}}<\infty\) by the polynomial eigenvalue count. The latter also follows by bounding the number of eigenvalues through \(L\) by \(e\,\operatorname{tr} H_{1/L}\) and the diagonal heat estimate. Each \(\mathcal E_a\) embeds continuously into every \(C^k\) by elliptic regularity and Sobolev embedding.

For each \(a>0\), multiplication is bounded from \(\mathcal E_a\times\mathcal E_a\) to some \(\mathcal E_b,\ b>0\). Here is a direct argument for the uniformity. The closed sets
\[
       \{(f,g):\ \|fg\|_{1/n}\le n\},\qquad n=1,2,\ldots,
\]
cover the Banach product because analytic functions form an algebra. Closedness follows by testing each finite partial weighted square sum, continuous by the embeddings. By Baire one set contains a product of open balls. Taking the alternating difference of the four products at the corners of a sufficiently small rectangle in those balls gives a bound for \(\|uv\|_{1/n}\) for all \(u,v\) in fixed balls about zero. Scaling gives the asserted bilinear estimate. This elementary step does not assume an algebra property at a fixed exponential weight.

For \(|\operatorname{Im} z|<a/2\) the wave multiplier \(\cos(z\sqrt\Delta)\) is a bounded holomorphic family \(\mathcal E_a\to\mathcal E_{a/2}\). Its norm is bounded throughout that strip by the scalar bound on cosine. Holomorphy follows from the spectral series with a uniform exponential margin on smaller strips.

### 3.2 A Gaussian representation and a nonflatness lemma

Consider finite expressions built from analytic inputs, addition, pointwise multiplication, and applications of \(H_{ct}\) for fixed \(c>0\). Also permit scalar integration and multiplication by the scalar expressions so obtained. For any such expression \(F(t)\) there exist an integer \(k\ge1\), a standard Gaussian vector \(G\in\mathbb R^k\), and a function \(\mathcal F\) such that
\[
                 F(t)=\mathbb E\,\mathcal F(\sqrt{2t}\,G).
\tag{UA1}
\]
The function \(\mathcal F\) is bounded holomorphic on a fixed complex strip about \(\mathbb R^k\), with values in some \(\mathcal E_b\) or in the scalars. For this, express each heat operation by
\[
 H_{ct}=\mathbb E\,\cos(\sqrt{2ct}\,g\sqrt\Delta)
\]
for an independent standard scalar Gaussian \(g\), by the Gaussian characteristic function. Use disjoint Gaussian variables for the two factors of every product, including repeated expressions. Apply the mapping results above a finite number of times, shrinking the strip and the exponential weight as needed. Fixed linear integrals commute with the bounded integrals in (UA1). This proves the representation by induction. An unused Gaussian coordinate may be added to a constant expression.

For \(W_t\) one may also take fixed smooth extra integrands. They enter only through finite linear combinations, products and integrals **after** the heat operations. For expressions involving them the same representation is bounded holomorphic in every fixed \(C^k\) norm, with output only required to be smooth. Indeed multiplication by a fixed smooth function is bounded in each of those norms. No wave operator on a merely smooth extra integrand is needed.

**Lemma UA2.** Each expression in (UA1) is either identically zero for all \(t>0\), or has a finite leading order \(F(t)=t^j(f_*+O(t))\) in every \(C^k\) norm for some nonzero \(f_*\). For the analytic-input expressions \(f_*\) is analytic.

**Proof.** Average \(\mathcal F(z\omega)\) over the unit sphere of Gaussian directions to obtain \(A(z)\), including the two signs in dimension one. It is an even bounded holomorphic function on a strip containing the entire real axis. Put \(R=|G|\). Then \(F(t)=\mathbb E A(\sqrt{2t}\,R)\). For each fixed finite order \(m\),
\[
 F(t)=\sum_{j=0}^m (2t)^j\,\mathbb E R^{2j}\,[z^{2j}]A(z)
                      +O(t^{m+1}).
\]
For a direct error bound, on the real axis every derivative of any fixed order of \(A\) is bounded by the Cauchy estimates on the strip, and the Gaussian has every moment. Taylor's theorem through degree \(2m+1\) gives the claimed remainder. If every coefficient vanishes then \(A\equiv0\) by analytic continuation, hence \(F(t)\equiv0\) for every positive \(t\). Otherwise the first nonzero coefficient gives exactly the assertion. For smooth output the coefficients in the nested \(C^k\) spaces represent the same smooth functions by continuity of the embeddings. \(\square\)

### 3.3 Uniformly well-conditioned bases of the varying spaces

Apply the following argument separately to \(X_t\) and \(W_t\). Write down the finite generating list \(\psi_i(t)\) from Section 2 in terms of the original words. Choose a sublist attaining the maximum dimension of its span over all \(t>0\), at one such value. Call that sublist \(\psi_1,\ldots,\psi_n\). Its Gram determinant and all prefix Gram determinants are nonzero there. As expressions of the permitted kind, they are nonflat by UA2 and hence nonzero for **all sufficiently small** positive \(t\). The sublist then spans by maximality.

For the \(j\)-th Gram–Schmidt residual, clear the denominator by multiplying by the preceding Gram determinant. Explicitly, with the previous columns as a row of functions \(C\), \(G=C^*C\), take
\[
            R_j=(\det G)\psi_j-C\,\operatorname{adj}(G)\,C^*\psi_j ,
\]
with \(R_1=\psi_1\). The adjoints are real \(L^2\) pairings. These are finite expressions to which UA2 applies. They are nonzero at the selected value. Dividing each by its \(L^2\) norm thus yields an orthonormal basis for small \(t\) converging in every \(C^k\) to an orthonormal list. For \(X_t\) the limiting functions are analytic, since all its words start from band eigenfunctions and no extra smooth integrands occur in this list.

On the connected manifold no nonzero combination of these limiting analytic functions can vanish to infinite order at a point. Compactness of the coefficient unit sphere times the manifold supplies a uniform finite \(J\) and a positive jet lower bound. Convergence in \(C^J\) transfers that bound, halved if needed, to \(X_t\) at every sufficiently small positive \(t\). All \(C^k\) bounds for unit vectors in each space follow from their respective bases. This proves the hypotheses of Section 2 and the short-step assertion of UA.

## 4. Uniformity for steps bounded away from zero, with smooth metrics

This part needs no real analyticity assumption on the geometry. Fix \(\tau_0>0\). Let \(F_\tau\) be the span of \(B\) and all intermediate and terminal states of the requested finite protocol, implemented now with individual full steps \(H_\tau\). Put \(S_\tau=H_{\tau/2}\). Take a fixed finite spectral space \(E_0\supset B\) with its diagonal heat tail at \(\tau_0\) smaller than the positive minimum of \(p_{\tau_0}\). Enlarge it to dimension at least two. The diagonal tail only decreases as \(\tau\) increases, and the kernel minimum cannot decrease by the semigroup property. Then
\[
 E_\tau=E_0+S_\tau F_\tau,\qquad
 L_\tau=S_\tau\Pi_{E_\tau} S_\tau
\]
has strictly positive kernel, is positive semidefinite, agrees with \(H_\tau\) on \(F_\tau\), and obeys \(0\le L_\tau\le H_\tau\). These are the projection and kernel estimates of [Lemma A](time_moments.md). Its range lies in \(E_0+H_\tau F_\tau\). It suffices to integrate products of
\[
                  Z_\tau=F_\tau+E_0+H_\tau F_\tau
\]
and the fixed extra functions. Evaluation then gives a positive finite transition by [Lemma B](time_moments.md), with exactly the required propagated inputs and full spectral cutoff.

We prove that a **single sufficiently fine net** suffices over \(\tau\ge\tau_0\), with weights that can depend on \(\tau\). The product-and-extra function space just indicated has a finite generating list \(\chi_i(\tau)\) real analytic in \(\tau>0\) into every \(C^k\). This follows by the holomorphic heat series for \(\operatorname{Re}\tau>0\), multiplication and the finite expression trees. On a compact positive interval its unit vectors have uniform \(C^k\) bounds. Indeed choose a maximal-rank sublist as in Section 3.3. Its maximal Gram determinant has only finitely many zeros on that interval, being real analytic on an open neighborhood. At each such point, factor the finite vanishing order from every nonzero cleared residual and normalize as before. This controls the nearby unit vectors, and the possibly smaller span at the point itself is finite-dimensional.

For \(\tau\) arbitrarily large each generating expression, and each cleared residual, has an expansion
\[
                 \sum_{\nu\in S} e^{-\tau\nu} u_\nu
\]
absolutely convergent in every fixed \(C^k\) for \(\tau\ge\tau_0\), with a locally finite set \(S\subset[0,\infty)\) of rates. To check this, the individual heat expansion as an operator \(L^2\to C^k\) has a summable series of norms at \(\tau_0\), since the spectral projectors have at most polynomial growth in these norms by elliptic regularity and the eigenvalue count is polynomial. Multiplying and applying further heat steps takes finite sums of rates, still locally finite, and preserves absolute convergence by the product norm bounds. Integration and sums pose no additional issue. Every residual nonzero at some parameter has a least rate with nonzero coefficient, by analytic continuation and the expansion. Multiplication by the inverse exponential of that rate yields convergence in all \(C^k\) to this nonzero coefficient by dominated convergence. The Gram determinants have the same property. This again bounds the normalized bases uniformly, now throughout the unbounded tail.

In particular the \(C^1\) norms of all \(L^2\) unit vectors of the exact integration spaces are uniformly bounded. A single sufficiently fine separated net with Voronoi masses has uniformly small integration errors on any orthonormal basis and its pair products by the elementary Lipschitz estimate. The Gram correction of L1 with this basis then makes the integrals exact, changing every mass by a factor in \([1/2,3/2]\) uniformly. This gives the asserted uniform model on common sites. Since \(\ell\) is bounded above and below by positive constants here, the finite connected complete graph satisfies all remaining comparability bounds. This proves Theorem UA.

## 5. Scope and a testable extension

The wave argument supplies a sufficient nonflatness mechanism. On a merely smooth metric one can use the direct criterion of Section 2 whenever the normalized word spaces and their products satisfy those bounds. In particular the proof works if maximal generating sublists have nonflat Gram determinants at \(t=0\), their first nonzero cleared residuals in \(X_t\) span a space with no nonzero member flat at any point, and the words have their usual smooth Taylor expansions. For a fixed smooth finite tree these expansions to each finite order follow by differentiating the heat semigroup on smooth functions. Arbitrary smooth data need not satisfy this nonflatness argument. No assertion of failure for such metrics is implied.

All uses of short-time estimates prove uniform existence on a positive interval. The evaluation identities at each selected step are exact. A single graph for unboundedly many delays requires further conditions, as the four-torus example demonstrates.
