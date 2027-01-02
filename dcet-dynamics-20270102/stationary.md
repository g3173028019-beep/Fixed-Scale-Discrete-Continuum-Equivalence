# The sharp number of sites for a finite-precision stationary process

Use the character-spanning finite trigonometric experiment [PC](predict.md), with any fixed positive step \(\tau\). Write \(k\) for the visible rank and \(V\) for the lattice volume of the unit sublevel of its cubic action. The law of the entire stationary output is \(P\). Set
\[
             m(u)= V(u/(2\tau))^{k/3}.
\]
All nonzero letter probabilities on the continuum are allowed, including trigonometric likelihoods with nonempty zero sets. Delete identically absent letters.

**Theorem SS.** For each sufficiently large \(u\) there is one stationary finite-state model \(P^{(u)}\) with ordinary site likelihoods, at most \((1+o(1))m(u)\) sites and all the following properties.

1. For every finite past and every letter, the log conditional probabilities differ from the target by at most \(e^{-u}\). The same holds in the opposite time direction and for infinite pasts in the versions given by uniform convergence.
2. The stationary mismatch distance \(\bar d\) is at most \(e^{-u}\), and both relative entropy rates, both calculated by taking limits of finite block divergences divided by their lengths, are at most \(e^{-2u}\). In fact both divergences on each horizon \(N\) are at most \(N e^{-2u}\).
3. The model can be chosen strictly positive in its transition matrix and uniformly mixing, with all fixed positive-order Rényi entropies of its stationary site distribution bounded independently of precision.

Together with [BD](bar-d.md) the leading site number is optimal for each accuracy in item 2. The same is true for the log conditional criterion by its implication for relative entropy rate, with a constant change of tolerance. For a horizon \(N\), the minimum count for total variation error \(e^{-u}\) is asymptotic to \(m(u+\tfrac12\log N)\) when \(N/(u+\log N)^{1/3}\to\infty\). For fixed total variation threshold strictly between zero and one this becomes \(m(\tfrac12\log N)\). These are estimates for the number of states. The dense transitions in this note do not have a common finite spatial jump bound as accuracy increases. For exact infinite-word placement with a common bound see [CT](cubic-tail.md).

## 1. Deleting large actions

Take the symmetric transfers \(T_i=K^{1/2}M_{f_i}K^{1/2}\) and the real Fourier projection \(\Pi\) onto \(A(p)\le R\). Write \(T'_i=\Pi T_i\Pi\). The sum over letters is \(\Pi K\Pi\), preserving the unit. All these kernels, including the individual \(T'_i\), have uniform upper and strictly positive lower bounds independent of large \(R\), since the full \(T_i\) have such bounds and their series converge absolutely uniformly. In particular the products between constants define a probability law \(P_R\) with an ordinary positive integral representation.

For either set of transfers let \(a_w\) be a word column applied to \(1\), divided by its positive integral. The same backward path bound as [PC §2](predict.md) yields, uniformly in \(w,R\),
\[
               |\widehat a_w(p)|\le
                        \exp(-\tau A(p)+o(|p|^3)).               \tag{SS1}
\]
Indeed at each step the normalization costs at most a fixed factor. Half heat at the two ends costs the sum of squared frequencies along the path with the endpoint weights halved. The difference from PC over \(O_\eta(|p|)\) steps is \(O_\eta(|p|^2)\), absorbed by the error. For short columns pad at the right by blank transfers of the same type, which fix 1. Deleting paths by the intermediate projections does not increase the absolute recursion bound. The same estimate holds for normalized rows since both sets are symmetric.

Change one transfer of a word from \(T_i\) to \(T'_i\) in a telescoping sequence, with all truncated factors grouped on one side. The relative change of its probability is bounded by a fixed multiple of
\[
                       |\langle a_u,(T_i-T'_i)a_v\rangle|,
\]
where each side is a normalized column of its own type. This follows by the uniform lower bound on the center kernel. At each deleted Fourier entry one endpoint has action \(>R\) and the displacement belongs to the fixed set \(S\). By (PC1) and its continuity estimate, the two actions differ by \(O(1+|p|^2)\). Summing (SS1) on the deleted entries gives
\[
             |\log P_R[w]-\log P[w]|
                     \le C |w|\,\exp(-(2\tau-o(1)) R).           \tag{SS2}
\]
The constants and the error in the exponent are independent of the word.

Both systems forget their pasts uniformly at an exponential rate. This follows by the ratio proof in [BC §8](bar-d.md). For a family of transfer kernels bounded between two common strictly positive constants, updating a ratio of two positive input densities averages it with weights dominating a common multiple of the normalized denominator density. The oscillation thus contracts uniformly after the first step. Normalizing initial densities first bounds the ratio above and away from zero after one letter. The next-letter probabilities also have a uniform positive floor, so logarithms obey the same forgetting bound. Consequently it suffices to apply (SS2) to the last \(O(R)\) letters with a sufficiently large constant. This yields for every past a log conditional error at most \(\exp(-(2\tau-o(1))R)\). The same argument works in reverse by symmetry.

A log ratio bounded by \(\gamma\le1\) gives relative entropy at most \((e^\gamma-1)^2\) in either direction by the chi-square inequality. Apply the chain rule, and use [BC2](bar-d.md) for the stationary mismatch bound. The rates exist by uniform convergence of log predictions. Thus we can take \(R=(1+o(1))u/(2\tau)\), approaching from above slowly enough to absorb all errors and fixed constants. It remains essential to realize \(P_R\) by an actual stationary model at the sharp matrix dimension.

## 2. A near-minimal finite positive factorization

The next construction works for **any** sequence of finite symmetric frequency sets \(\mathcal D\) containing all fixed balls eventually, with \(m=|\mathcal D|\to\infty\), satisfying
\[
 \#\{p\in\mathcal D:\operatorname{dist}(p,\Lambda\setminus\mathcal D)
                                      \le l\}=o(m)
                   \quad\text{for every fixed }l.                \tag{SS3}
\]
This includes the sublevels of (PC1) by Riemann sums and homogeneity, and the lattice intersections of arbitrary growing origin-symmetric convex bodies containing a ball of diverging radius, by volume comparison with the slightly contracted body. A uniform eccentricity bound is unnecessary.

In the following \(\Pi\) projects onto \(\mathcal D\), and the compression is always \(T'_i=\Pi T_i\Pi\). We seek a positive kernel decomposition
\[
                  T'_i=\sum_z l_z(i)\,u_z\otimes v_z,              \tag{SS4}
\]
with probability likelihood vectors \(l_z\) and positive real functions \(u_z,v_z\). We use kernels \(u(x)v(y)\). It is permissible that these functions leave the compressed space, since the kernel identities are exact on the whole \(L^2\). From such a decomposition form \(r_z=\int u_z,\ s_z=\int v_z\). Then
\[
          \pi_z=r_z s_z,\qquad
          P_{zw}=\frac{s_w}{s_z}\int v_z u_w .                   \tag{SS5}
\]
Indeed the sum over \(i\) of (SS4) preserves the unit on both sides. This verifies row sums, probability normalization and stationarity in (SS5). Direct multiplication gives precisely the compressed word law. Uniform positive lower and finite upper bounds on \(u_z/r_z,v_z/s_z\) give the same bounds on \(P_{zw}/\pi_w\).

### 2.1. The common Fourier boxes

Use integer coordinates for \(\Lambda\). Tile by disjoint lattice cubes of side \(l\), odd, centered at \(l\mathbb Z^k\), with \(l\) larger than twice the maximum coordinate shift. Fix a large symmetric head \(|p|_\infty\le h\), where \(h\) does not depend on \(m\). Choose \(l\to\infty\) sufficiently slowly that \(l^{3k}=o(m)\) and the set of uncovered boundary points in (SS3) at distance \(3\sqrt k\,l\) has size \(o(m)\). Let \(H_m=l^2\), increasing \(l\) if needed only after the previous conditions hold.

Retain all whole cubes inside \(\mathcal D\) with minimum sup norm \(>H_m\). Their complement in \(\mathcal D\) has size \(o(m)\), by (SS3) and the small size of the inner region. Whole cubes come in opposite pairs.

On each retained cube replace the compression of \(M_{f_i}\) by convolution in frequency **modulo the side length** \(l\). The simultaneous eigenvalues on the discrete Fourier basis are \(f_i\) evaluated at the \(l\)-grid, with a common sign convention for the grid argument. They are nonnegative and sum to one. The original complex conjugation reflects frequencies and conjugates coefficients, thereby exchanging opposite cubes. Paired eigenvectors give a real orthonormal eigenbasis for the whole replaced part, since the two sides have identical real eigenvalues at matched basis vectors. Insert the two factors of \(K^{1/2}\). This gives exactly one rank-one term per frequency of the retained cubes in the simultaneous decomposition,
\[
                          l_z(i) b_z\otimes b_z ,
\]
where \(b_z\) is the corresponding heat-damped eigenvector. Its mean is zero, and for a cube pair with minimum radius \(r\) one has \(\|b_z\|_\infty\le C l^{k/2}e^{-c r^2}\).

The difference from the true compressed kernel, after deleting the fixed head-by-head block, has \(o(m)\) scalar entries. Indeed an interior point farther than the maximal shift from all cube faces has its true row. Near faces there are \(O(m/l)\) points and only a fixed number of terms per row. The omitted region has \(o(m)\) rows. Passing to the real sine and cosine basis costs at most a fixed factor. Treat these residual terms separately by letter as \(\alpha_z b_z\otimes c_z\), with \(b_z,c_z\) real unit Fourier basis functions and
\[
                   |\alpha_z|\le C e^{-c(|p|^2+|q|^2)}
\]
for the corresponding indices. This is valid even for wrapped corrections since both heat factors act on their actual endpoints. At least one endpoint lies outside the fixed head.

### 2.2. Turning signed terms into positive terms

For the common square terms use a bound \(a_z\ge2\|b_z\|_\infty\) of the displayed Gaussian size, dropping zero terms. Replace \(b_z\otimes b_z\) by
\((a_z+b_z)\otimes(a_z+b_z)\), where scalars denote constant functions. This costs just one state per term. It creates a constant and two linear errors which we will pool for each letter. No positive floor is needed on the \(l_z(i)\).

For the individual signed entries we may use two states, since their total count is \(o(m)\). With \(b,c\) the bounded Fourier factors and \(a=4\), use
\[
     \frac{|\alpha|}{2}\sum_{\sigma=\pm1}
       (a+\sigma b)\otimes(a+\sigma\,\operatorname{sgn}(\alpha)c).
\]
Only a small constant error is added. For the common square terms the pooled linear errors in each letter have the form \(g_i\otimes1+1\otimes g_i\) where
\[
                 \|g_i\|_\infty\le \tfrac12\sum_z a_z^2.
\]
Add the two positive terms \((b_i-g_i)\otimes1+1\otimes(b_i-g_i)\) assigned to this letter alone with \(b_i=2\|g_i\|_\infty\), omitting zeros. All resulting unwanted contributions are constants. Their total can be made arbitrarily small by taking \(h\) large and then \(m\) large. Indeed the signed terms are controlled by the absolutely summable tails over pairs. For the common terms \(r>l^2\) absorbs every polynomial in \(l\), and the number of labels up to cube minimum \(r\) is polynomial in \(1+r\) with uniform constants.

The remaining kernel for each letter is its fixed head-by-head kernel less that constant. Choose the head once so this remains uniformly positive. Such a kernel has a positive rank-one expansion of uniformly bounded length and bounded normalized factors. Here is a direct justification. View the rows of the head kernel as a compact set of functions in a fixed finite-dimensional space. Cover it by finitely many small simplices of strictly positive functions, and use nonnegative barycentric coordinates on a Borel choice of simplex for each row. To obtain strictly positive left factors first subtract a sufficiently small constant multiple of the sum of all the chosen vertex functions from every row. This is allowed by making the original cover by simplex interiors with a uniform margin, including all allowed subtracted constants in the compact set. Use the coordinates for the shifted rows and add the small common constant to each coefficient. Bounds on both normalized factors follow. This proves (SS4).

The stationary weights outside the fixed head and fixed number of pooled terms are bounded by constants times the signed-entry sizes or \(a_z^2\). Their positive powers sum uniformly for each fixed exponent by the same Gaussian estimates. This implies the Shannon assertion also. The arguments so far prove items 1–3, including likelihoods with zeros.

## 3. Uniformity across horizons

Any one approximation constructed above gives all the finite horizon bounds simultaneously for its chosen \(u\). For a total variation threshold \(e^{-u}\) on a horizon \(N\), use SS with precision exponent \(u+\tfrac12\log N+C\) and apply Pinsker to the resulting divergence. The matching lower bound in the stated regime is BD. For total divergence \(e^{-u}\) in either direction use exponent \((u+\log N)/2+C\) instead, and again use BD for optimality. The single approximation at a given accuracy can use the same word kernels in both directions because the compressed transfers are symmetric, although the finite-state implementation (SS5) can be directed.

If the alphabet has a positive floor, subtract a small independent uniform refresh at the outset, using exactly the same span and action. Perform the factorization for the residual likelihoods and restore the refresh in the finite model. This commutes with compression and gives a common site likelihood floor.

In particular, even the leading constant of the number of states for uniform predictive approximation coincides with the constant for arbitrary signed product approximation across a single cut. This is stronger than matching the orders of the exponents. For a fixed number of hidden states the individual coefficients can be very poorly conditioned. There is no rational-bit or estimation cost bound here. Reversibility in a sharp multisymbol factorization is a separate issue.
