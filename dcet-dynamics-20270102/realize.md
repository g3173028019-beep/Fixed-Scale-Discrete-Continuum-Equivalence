# Unrestricted stationary placement and universal bounded degree

A fixed finite alphabet of ordinary heat observations forces a divergent jump ratio in certain dimensions. The mechanism is the small probability of a Brownian path meeting the observable images of successive spatial boundaries. A prediction computed from the hidden model supplies the comparison. No correspondence between sites and smooth points is given.

Three conclusions address different restrictions on the same word table.

* **Euclidean placement.** Sections 2–9 remove all tail hypotheses. For a fixed immersive alphabet in dimension four, Theorem RD forces a line jump ratio at least \(c_\varepsilon t^{-1/2+\varepsilon}\). Theorem RL excludes a uniform line ratio already in dimension two. Theorem RE treats improving observation resolution and its critical logarithmic obstruction.
* **Information at a cut.** Theorem RC gives matching product-mass and mutual-information bounds. Section 10 attains the corresponding stationary entropy with all words on a block clock and no jump restriction.
* **Bounded degree.** Sections 11–13 address existence directly at arbitrary fixed positive times. The four-port recursion of Theorem RP gives one concentrated countable realization with bounded degree for every finite collection of heat clocks. Dense spectral blocks are allowed in the interval extension RM. The support in this construction can grow exponentially.

## 1. Results

Let \(M\) be a closed connected Riemannian manifold of dimension \(d\), with normalized volume \(\mu\). Use stationary ordinary heat \(K_t=\exp(t\Delta)\), one tick of duration \(t>0\), and independent readings with a fixed smooth likelihood tuple \(f:M\to\Delta^{q-1}\) of differential rank \(d\) everywhere. Neither global injectivity nor a positive likelihood floor is required. A fixed tuple of real marks can also be encoded by weak positive probabilities if the corresponding hidden marks have a common bound.

Suppose all stationary words agree with a stationary countable directed Markov chain \(X\) with independent site readings. The chain and readout may depend arbitrarily on \(t\). If placed in \(n\) Euclidean coordinates with separation \(a>0\) and jump cap \(b\), put \(J=1+b/a\). Write \(L=\lceil1/t\rceil\) and \(r=t^{1/4}\). Constants below may depend on the fixed smooth experiment and \(n\). No concentration, reversibility or spatial regularity is assumed.

**Theorem RB.** For every sufficiently small fixed positive \(t\),

\[
 H(X_L\mid X_0)\ \ge\ d\log(1/r)-C .                                      \tag{RB1}
\]

If \(d>2n\), the placement also satisfies

\[
 J\ \ge\ c\,t^{-\left(d/(4n)-1+1/d\right)}
                 \big(\log(1/t)\big)^{-(d-2)/d}.                           \tag{RB2}
\]

For instance the line requires \(J\ge c\,t^{-1/4}/\sqrt{\log(1/t)}\) in dimension four and \(J\ge c\,t^{-1/12}/(\log(1/t))^{1/3}\) in dimension three. Thus even allowing completely different stationary laws at the different positive ticks, a common jump ratio requires \(d\le4n-2\). This does not exclude a finite jump bound chosen separately for each experiment. A simpler bound from (RB1) and packing is \(J\ge c t^{-(d/(4n)-1)}\).

A separate sharp test on the common word table uses the probability \(Q_t\) of the two infinite strict half histories in reverse and forward order, omitting the present. Define

\[
 \beta(Q)=\sup\{b:\ Q\ge b\,u\otimes v\text{ for probabilities }u,v\}.
\]

**Theorem RC.** Under the same smooth hypotheses,

\[
 \beta(Q_t)\asymp t^{d/4},\qquad
 I(\text{strict past};\text{strict future})
         =\tfrac d4\log(1/t)+O(1).                                         \tag{RC1}
\]

Every hidden atom has mass at most \(C t^{d/4}\). In particular no one stationary countable model, even with unrestricted jumps, matches positive ticks arbitrarily close to zero with one common stationary distribution. The lower bound for \(\beta\) is sharp for the cut problem. It makes no assertion that an atom of that mass can be placed consistently at all cuts at once.

These estimates compare exact word agreement at positive sampling times. The elementary spacing stays fixed.

## 2. Estimates and an intrinsic hidden prediction

Use the heat estimates, for \(0<s\le3\),

\[
 \|K_s\|_{1\to\infty}\le C s^{-d/2},\qquad
 \|\nabla K_s h\|_\infty\le C s^{-1/2}\|h\|_\infty.                        \tag{RB3}
\]

For the first, in a finite coordinate partition apply the Euclidean Fourier split at radius \(R\ge1\) to each localized function. Its low part has squared \(L^2\) norm at most \(C R^d\|u\|_1^2\), its high part at most \(R^{-2}\|\nabla u\|_2^2\). Summing with uniformly comparable metric densities and absorbing cutoff terms for large \(R\) gives the manifold Nash inequality
\(\|u\|_2^{2+4/d}\le C(\|\nabla u\|_2^2+\|u\|_2^2)\|u\|_1^{4/d}\)
by optimization. Apply it to \(e^{-s}K_s u\) using \(L^1\) contraction. Differentiating its squared \(L^2\) norm gives the \(1\)-to-\(2\) estimate \(C s^{-d/4}\), then use self-adjointness and two half times. For the second, Bochner's identity and the compact Ricci lower bound give
\(|\nabla K_s h|^2\le e^{Cs}K_{s-u}|\nabla K_u h|^2\)
for \(0<u<s\), by differentiating in \(u\). Integrate and use
\(2\int_0^s K_{s-u}|\nabla K_u h|^2du=K_s h^2-(K_s h)^2\).
Smoothing at positive times gives the bounded measurable version.

A ball of radius \(v\le1\) in mark space has inverse image of volume at most \(C v^d\). Indeed finitely many charts suffice on which some \(d\) components have Lipschitz inverse on the restricted image. This estimate is uniform in the center, including centers off the image. For the stationary smooth state sampled at ticks write \(Z_i\). Any smooth scalar \(h\) along the continuous heat path has drift \(\Delta h\) and martingale quadratic variation rate \(2|\nabla h|^2\). Consequently the maximum change up to time \(s\le1\) has tail at most \(C\exp(-c v^2/s)\) at distance \(v\), by the exponential martingale inequality and bounded drift. This applies to \(f\), and to the Riemannian distance from the start by taking a finite smooth embedding with Lipschitz inverse on its image. Such an embedding follows directly by taking bump functions equal to one on a finite smaller chart cover together with their products with the coordinates of the larger charts. Local Lipschitz inverse bounds and compactness away from the diagonal suffice.

Let \(N=\lceil t^{-1/2}\rceil\). Write \(U_i^\pm\) for the empirical probability vectors of the next and preceding \(N\) letters, omitting time \(i\). Conditional on the smooth path the emission deviations are sums of independent bounded variables. The preceding heat estimate in each orientation and the bounded-sum exponential inequality give

\[
 \Pr\{|U_i^\pm-f(Z_i)|>v\}\le C e^{-c v^2/r^2}.                            \tag{RB4}
\]

All constants are uniform for small \(t\), including conditional on \(Z_i\).

In the hidden model define \(z_x=\mathbb E[U_i^-\mid X_i=x]\). Couple the two stationary models by taking the hidden and smooth trajectories conditionally independent given their common whole observation record. This is a stationary coupling by uniqueness of conditional laws up to null sets. Given \(X_i,U_i^+\) the conditional mean of \(U_i^-\) is \(z_{X_i}\) by hidden conditional independence. By Jensen for the exponential of a squared norm, applied to \(U_i^- - U_i^+\), (RB4) implies

\[
              \Pr\{|z_{X_i}-f(Z_i)|>v\}\le C e^{-c v^2/r^2}.              \tag{RB5}
\]

The conditional expectation identity here concerns the marginal hidden and observed process alone. No conditional independence given the hidden site is claimed for the coupled smooth path.

## 3. Entropy per macroscopic interval

Let \(B_j\) be the integer cube index of \(f(Z_{jL})\) at side \(r\) in the ambient mark space. Its conditional law given all earlier sampled smooth positions has maximal atom at most \(C r^d\), by the volume estimate and (RB3) at time \(Lt\). Therefore for a string of length \(s\),

\[
 H(B_1,\ldots,B_s)\ge s(d\log(1/r)-C).
\]

Given \(X_{jL}\), the index relative to the known cube of \(z_{X_{jL}}\) has uniformly bounded expected norm by (RB5). Comparison with a discrete probability proportional to \(e^{-|v|}\) on integer vectors gives \(H(B_j\mid X_{jL})\le C\). Hence

\[
 H(B_1,\ldots,B_s)\le I(X_0;B_1,\ldots,B_s)+sH(X_L\mid X_0)+Cs.
\]

The initial mutual information is \(o(s)\) for each fixed \(t\). Truncate \(X_0\) to a fixed finite set and its complement. The information on the set costs at most its log cardinality plus one bit. The complementary cost is at most its probability times \(s\) times the log size of the finite cube alphabet. First let \(s\) grow and then let the complementary probability decrease to zero. This proves (RB1) even if the initial entropy is infinite.

## 4. A hitting estimate for successive spatial cuts

Round the placement after a fixed rescaling into \(\mathbb Z^n\), using cubes of diameter strictly smaller than the separation. Each site has one integer address. Enlarge \(J\) by a dimensional constant and round up so that every jump has sup norm at most \(J\). Continue to write \(X_i\) for the address. No two original sites have the same address.

Put \(\delta=A r\sqrt{\log L}\) for a sufficiently large fixed \(A\). Call a block of \(L\) consecutive steps good if every tick, including both ends, satisfies \(|z_{X_i}-f(Z_i)|\le\delta\). The probability of a bad block is at most \(L^{-3}\) by (RB5).

For \(d>2\), uniformly in the smooth start, in any mark center \(v\), and in \(1\le m\le L\), the probability of hitting \(\{|f-v|\le\delta\}\) at some sampled time between ticks \(m\) and \(L\) is at most

\[
                  C\left(\frac{\delta}{\sqrt{m t}}\right)^{d-2}.          \tag{RB6}
\]

Indeed, on hitting, for each of the next \(0\le j\le c\delta^2/t\) ticks the conditional probability of staying within the doubled radius at that tick is at least one half by the increment estimate. The expected number of visits after a hit is thus at least \(c'\delta^2/t\), counting through \(L+\lfloor c\delta^2/t\rfloor\). Unconditionally the expectation from \(m\) through this later endpoint is at most \(C\delta^d t^{-d/2}\sum_{j\ge m}j^{-d/2}\) by (RB3) and the volume estimate. Division proves (RB6). Only the finite time interval in the visit count uses (RB3).

Fix an integer \(R\ge8J\). During one block start with a center \(c\) given by rounding the initial hidden address to \(R\mathbb Z^n\) in the sup norm. At the first tick at which \(|X_i-c|_\infty\ge2R\), record an exit and replace the center by the rounding of this address. Iterate and reset by rounding at the next block boundary. A new center has a bounded number \(D_n\) of choices from the preceding one, including at the reset. All exits are at least \(m=\lfloor R/J\rfloor\) ticks apart, including the time from the start of a block to its first exit. The exit site is in the shell between radii \(2R\) and \(2R+J\), with at most \(C J R^{n-1}\) integer addresses.

For any prescribed sequence of centers and exit counts, a good block with \(k\) exits forces \(k\) successive hits of the unions of the corresponding radius-\(\delta\) mark balls centered at the \(z_x\) of the shell sites. The hits are separated by at least \(m\) ticks. Take the earliest eligible hit each time, starting \(m\) ticks after the block begins. If any admissible list exists, this greedy list exists as well by induction on its times. These are stopping times of the smooth path for the prescribed sequence. The Markov property and (RB6) give the following bound conditional on any smooth starting point,

\[
      p^k,\qquad
      p=C J R^{n-1}\left(\frac{\delta}{\sqrt{m t}}\right)^{d-2}.           \tag{RB7}
\]

If \(m>L\), no exit can occur. In particular the list of actual hit times never has to be counted.

## 5. Spatial entropy bound and proof of RB

If \(p\) in (RB7) is sufficiently small depending on \(n\), the stationary expected number of exits per block is bounded by a dimensional constant. Here are the details needed because the actual shell choices can depend on the whole coupled trajectory.

Prescribe the initial center, the counts for \(s\) consecutive blocks, the good flags and the sequence of centers, including the resets. With total count \(k\), the number of these descriptions at a given initial center is at most \(C_n^{s+k}\), by counting compositions, flags and neighbors. If at least half the exits are in good blocks, the smooth requirements have probability at most \(p^{k/2}\). Indeed apply the uniform conditional bound (RB7) in time order, ignoring all constraints in blocks declared bad. This uses the unconditional smooth path law for each fixed description.

For a finite set of permitted initial centers, a union bound over \(k\ge s\) now tends to zero exponentially in \(s\) when \(p\) is sufficiently small. For arbitrary initial law truncate to such a set, with arbitrarily small omitted probability at this fixed \(t\). The count per block is bounded by \(L\), so in expectation the exceptional contribution per block tends to zero as \(s\to\infty\) and the truncation is removed. Otherwise the total count is at most \(s\) plus twice the number of exits in bad blocks. The latter has expectation at most \(s L\Pr(\mathrm{bad})\). Stationarity therefore proves the asserted bounded expectation.

The displacement in a block is bounded by \(C R\) times one plus the exit count. Thus \(\mathbb E|X_L-X_0|_\infty\le C R\). Comparison with a lattice probability proportional to \(\exp(-|v|_\infty/R)\) gives

\[
                H(X_L\mid X_0)\le n\log R+C.                           \tag{RB8}
\]

For \(d>2n\), use the ceiling of

\[
      R=C_* J^{d/(d-2n)}
                L^{(d-2)/(2(d-2n))}
                (\log L)^{(d-2)/(d-2n)} .
\]

This is at least \(8J\) for large \(L\). If \(m\le L\), substitution in (RB7) gives \(p\le C C_*^{n-d/2}\), which can be made sufficiently small once for all. If \(m>L\), (RB8) follows directly from the jump cap. Combining with (RB1) forces \(R\ge c L^{d/(4n)}\), giving (RB2).

The argument uses the conditional entropy of a block endpoint and the number of sites in a shell. No estimate for the probability mass far from any chosen origin enters the bound.

## 6. Sharp cut estimates and proof of RC

**Upper bound for product mass.** Quantize each \(U_0^\pm\) by the same \(r\)-cubes as in Section 3. Denote the resulting joint probabilities by \(P_{ij}\). Conditional on \(Z_0\) the two halves are independent. Splitting according to the cube \(k\) of \(f(Z_0)\), (RB4) and the volume bound give

\[
 P_{ij}\le C r^d\sum_{k\in\mathbb Z^q}
    e^{-c|i-k|^2-c|j-k|^2}\le C' r^d e^{-c'|i-j|^2}.
\]

The matrix with entries \(\sqrt{P_{ij}}\) therefore has Euclidean operator norm at most \(C r^{d/2}\) by its row and column sums. If a product submeasure of mass \(b\) exists, this matrix dominates entrywise \(\sqrt b(\sqrt{u_i}\sqrt{v_j})_{ij}\), where the factors are the square roots of the quantized marginal probabilities. Testing against those unit vectors gives \(b\le C r^d\). Every positive-mass site gives a product component of exactly its mass by the two-sided Markov property.

**A product submeasure at the same scale.** Write \(p_x\) for the conditional law of either outward half history given \(Z_0=x\). The two laws coincide by reversibility. For any fixed \(\varepsilon>0\) there is \(\eta>0\) such that, uniformly at sufficiently small \(t\),

\[
 \operatorname{dist}(x,y)\le\eta r
       \quad\Longrightarrow\quad \|p_x-p_y\|_{\rm TV}\le\varepsilon.      \tag{RC2}
\]

Here and below total variation of probabilities is the supremum over events. To see this, take \(m=\lfloor\gamma/\sqrt t\rfloor\) for a small fixed \(\gamma>0\), with \(s=mt\). Couple the endpoints at time \(s\) maximally. Their disagreement probability is at most \(C\eta r/\sqrt{s}\) by (RB3). Use the respective conditional path laws up to those endpoints. When the endpoints agree, couple all subsequent observations identically.

Each \(\sqrt{f_i}\) is Lipschitz. Indeed bounded second derivative along geodesics and nonnegativity give \(|\nabla f_i|^2\le C f_i\) by testing at the minimum of the bounding quadratic. One may first differentiate \(\sqrt{f_i+\alpha}\) and then decrease \(\alpha\) to zero. The squared Hellinger distance of the first \(m\) observations conditional on the two paths is thus bounded by \(C\sum_{j=1}^m\operatorname{dist}(Z_j,Z'_j)^2\) by multiplication of Hellinger affinities. In expectation this is at most \(C m(s+\eta^2r^2)\) by the increment bound for both marginal paths. Coupling the observations optimally costs at most the square root of this estimate times an absolute constant. Overall the disagreement probability is at most \(C(\eta/\sqrt\gamma+\gamma+\eta\sqrt\gamma)\). Choose \(\gamma\) and then \(\eta\) small. This proves (RC2) for the entire half history.

Take a geodesic ball \(D\) of diameter at most \(\eta r\) with \(\mu(D)\ge c r^d\), and let \(\nu\) be normalized volume there. Write \(\bar p=\int p_x\,d\nu(x)\) and \(h_x=dp_x/d\bar p\). These densities exist since at the fixed positive time the first-step heat densities are uniformly positive and bounded on the compact manifold. Jointly measurable versions follow, for example, by conditioning the first-state likelihood ratios on the observations. From (RC2),

\[
 \int\!\int |h_x(z)-1|\,d\nu(x)d\bar p(z)\le2\varepsilon .
\]

Take \(\varepsilon\le1/16\). The set \(G\) of histories with inner integral at most \(1/4\) has \(\bar p(G)\ge1/2\). For two histories in \(G\), the integral of \(h_x(z)h_x(w)\) over \(\nu\) is at least \(1/2\), by first truncating both factors to one. Since \(Q_t=\int p_x\otimes p_x\,d\mu(x)\), this supplies a product of the normalized restrictions of \(\bar p\) to \(G\) of mass at least \(\mu(D)/8\). This proves the matching lower bound for \(\beta\).

**Mutual information.** The empirical cube marginals have largest atom at most \(C r^d\) by the bound on \(P_{ij}\). Their integer index difference has bounded expected norm by (RB4), hence entropy at most a constant. Data processing yields the lower bound in (RC1).

For the upper bound let \(Y^+\) be the strict future, \(s=Nt\), and use conditional independence at the smooth cut. Then

\[
 I(\text{strict past};Y^+)
 \le I(Z_0;Y^+)\le I(Z_0;Z_N)+I(Z_0;Y_{1:N}\mid Z_N).
\]

The first term is at most \(\log(C s^{-d/2})\) by (RB3) and stationarity. For the second enlarge the first argument to the path through tick \(N\). Compare the conditional observation law to independent draws from \(g_i=(f_i(Z_N)+s)/(1+qs)\). The averaged relative entropy to this reference dominates the conditional mutual information, by subtracting the relative entropy of the conditional marginal to the same reference. Given the path, the relative entropy adds over ticks. With \(v_j=\operatorname{dist}(Z_j,Z_N)\), Lipschitz square roots imply

\[
 |f_i(Z_j)-f_i(Z_N)|\le C(\sqrt{f_i(Z_N)}\, v_j+v_j^2).
\]

The inequality \(\mathrm{KL}(p\Vert g)\le\sum_i(p_i-g_i)^2/g_i\) thus bounds each summand by \(C(v_j^2+v_j^4/s+s)\). Its expectation is \(O(s)\) by the increment bound. Since \(Ns=O(1)\), the second term is bounded. This proves (RC1), including at zeros of individual likelihoods.

## 7. A stronger bound from many spatial scales

The preceding exit estimate bounds the mean displacement. A second argument compresses the increments of a coarse address process simultaneously at many spatial resolutions. This improves the power of the jump ratio.

**Theorem RD.** Under the hypotheses of RB, if \(d>2n\) then for every \(\varepsilon>0\)

\[
 J\ \ge\ c_\varepsilon\,L^{(d-4n+2)/(4n)-\varepsilon}.                    \tag{RD1}
\]

For the line this gives exponent \(1/2\) in smooth dimension four and \(1/4\) in dimension three, each up to an arbitrarily small loss. In (RD1) the factor \(L^{-\varepsilon}\) can be replaced by \(\exp(-C\sqrt{\log L})\) for the line and by \((\log L)^{-C}\) for \(n>1\). These are lower bounds. Matching upper constructions are not claimed.

### 7.1. The information in choosing a boundary

Work in the integer addresses of Section 4. Set \(D=|X_L-X_0|_\infty\) and for a real scale \(S\ge J\) put

\[
 I_j=\lfloor X_{jL}/S\rfloor,\qquad W_j=I_{j+1}-I_j,\qquad
 q_S=\Pr(W_j\ne0).
\]

The floor acts componentwise. If the increment is nonzero, the chain must cross the boundary of its starting cube during that block. Within \(J\) of this boundary the number of possible exit addresses is at most \(C J S^{n-1}\). When the block is good, the smooth path must therefore hit the union of that many prescribed mark balls of radius \(\delta\).

If the initial smooth state has bounded density, the probability of hitting this union during a full block is at most

\[
                   p_S=C J S^{n-1}\delta^{d-2}.                          \tag{RD2}
\]

Indeed the post-hit visit count of Section 4 is still at least \(c\delta^2/t\) per hit of a given ball, while the unconditional expected visits to the doubled ball are now at most \(C L\delta^d\). Use a union bound. The required initial density bound holds in stationarity and after at least one intervening block by (RB3).

Write \(F_j\) for the good-block flag. Assume \(p_S<1\) and set \(b_S=\log(1/p_S)\). Then

\[
           (q_S-L^{-3}) b_S/2\ \le\ H(W_0)+H(F_0).                      \tag{RD3}
\]

To prove this, fix the initial cube and a list of \(s\) increments and flags. The list specifies the starting cubes and hence all required hitting sets. If \(g\) nonzero increments have good flags, retain the parity containing at least \(g/2\) of them. Such hits have an intervening whole block, giving probability at most \(p_S^{g/2}\) by successive conditioning in the smooth process. No conditioning on the actual hidden starting cube is made in this estimate.

For clarity, restrict attention to the event \(E\) that the initial cube belongs to a finite nonempty set of size \(m\), with \(\Pr(E)>0\). The conditional probability of the list on this event is at most \(m p_S^{g/2}/\Pr(E)\). Its entropy conditional on the event, multiplied by \(\Pr(E)\), bounds the unconditional entropy from below. Compare with the upper bound \(s(H(W_0)+H(F_0))\), divide by \(s\), and let \(s\) grow. In the expectation of \(g/s\) the restriction to \(E\) loses at most \(\Pr(E^c)\). Now exhaust the initial cubes, giving (RD3).

### 7.2. Integrating the displacement tails

For \(u=\log S\), set
\[
                 G(u)=\mathbb E(\log(D\vee1)-u)_+ .
\]
Then \(-G'(u)=\Pr(D>e^u)\le q_S\) almost everywhere for \(S\ge J\ge1\). On \(W_0\ne0\), compare its conditional law with the lattice probability proportional to \((1+|w|_\infty)^{-n-1}\). Since \(|W_0|_\infty\le1+D/S\), this gives
\[
       H(W_0)\le h(q_S)+C q_S+(n+1)G(u),
\]
where \(h\) is binary entropy. In (RD3) use \(h(q)\le vq+\log(1+e^{-v})\) with \(v=b_S/8\). The flag entropy is at most \(C L^{-3}\log L\). For \(b_S\ge C_0\) and all sufficiently large \(L\), with dimensional constants adjusted,
\[
        -G'(u)\le \frac C{b_S}\big(G(u)+e^{-c b_S}\big).                 \tag{RD4}
\]
Here \(b_S\le C_d\log L\) for \(S\ge J\ge1\), so the small bad-block terms are absorbed by reducing \(c\).

If \(b_S\ge B\ge C_0\) on \(J\le S\le V\), integrate (RD4) from right to left, adding the constant \(e^{-c B}\) to \(G\). Then
\[
 G(\log J)\le \big(G(\log V)+e^{-c B}\big)
    \exp\left(C\int_{\log J}^{\log V}\frac{du}{b_{e^u}}\right).           \tag{RD5}
\]
The comparison probability proportional to \((1+|v|_\infty/J)^{-n-1}\) on \(\mathbb Z^n\) has normalizer at most \(C J^n\). Thus
\[
 H(X_L\mid X_0)\le n\log J+C+(n+1)G(\log J).                            \tag{RD6}
\]

### 7.3. Optimizing the scale

If \(n=1\), take \(V=LJ\). The last term \(G(\log V)\) vanishes by the jump bound, and \(b_S=b_J\) throughout. If \(b_J\ge A\sqrt{\log L}\), (RD5) is bounded for a sufficiently large constant \(A\). Equations (RD6) and (RB1) would give \(J\ge c L^{d/4}\), incompatible with \(p_J=CJ\delta^{d-2}<1\) for large \(L\). Therefore \(b_J<A\sqrt{\log L}\) or \(p_J\ge1\). Substitution in (RD2) proves the claimed line bound.

Suppose \(n>1\). With \(U\) denoting the unrounded scale \(R\) chosen at the end of Section 5, we have \(\mathbb E D\le C U\). In particular \(G(\log V)\le C U/V\) for \(V\ge U\). If \(b_U\ge A\log\log L\), take
\[
              V=U\exp\big(b_U/(2(n-1))\big),\qquad B=b_U/2 .
\]
Since \(b_S=b_J-(n-1)\log(S/J)\), the integral in (RD5) equals
\((n-1)^{-1}\log(b_J/B)\), and the exponential factor is at most a fixed power of \(\log L\). Taking \(A\) large makes \(G(\log J)\) bounded. Again (RD6) and (RB1) would give \(J\ge c L^{d/(4n)}\). On the other hand, substituting \(U\) into (RD2) gives
\[
 p_U=C'\left(J^n L^{-(d-4n+2)/4}
                     (\log L)^{(d-2)/2}\right)^{(d-2)/(d-2n)}.           \tag{RD7}
\]
This quantity exceeds one for such \(J\) and large \(L\), a contradiction. Thus \(p_U\ge(\log L)^{-A}\) for some fixed \(A\). Solving (RD7) for \(J\) proves the assertion for \(n>1\).

The improvement uses both approaches to the boundary. A path can hit the first boundary immediately when its starting point is known. After a full heat block, predicting the next boundary requires information about the coarse address. Equation (RD3) charges for that information, and (RD4) stops occasional very large displacements from paying for all resolutions simultaneously.

## 8. Critical obstruction for resolving alphabets

Here the observation tuple may improve with the sampling resolution. Fix a smooth immersion \(f:M\to\mathbb R^q\). Suppose the observation record at tick \(t\) supplies estimates \(U_i^\pm\) of \(f(Z_i)\) from the two strict halves, respectively, satisfying

\[
  \Pr\{|U_i^\pm-f(Z_i)|>v\}\le C\exp(-c v^2/\rho^2),
                   \qquad \sqrt t\le\rho=o(1).                            \tag{RE1}
\]

Use shift-translated versions of the estimates. The constants are common to the family. The fixed alphabet experiment above has \(\rho=t^{1/4}\). For \(\rho=\sqrt t\), use a smooth probability partition of unity subordinate to geodesic balls of radius \(\sqrt t\) and label each ball by its center. Reading just the next or previous letter and applying \(f\) to its center gives (RE1). A maximal \(\sqrt t/2\)-separated net and smooth bump functions suffice, with \(O(t^{-d/2})\) letters. If positive likelihoods on every point are desired, mix the alphabet with uniform noise of weight \(e^{-C_0/t}\), maintaining (RE1) by boundedness of the mark.

**Theorem RE.** For any separated stationary placement of the exact word table, write \(k_j=2^j\). Then

\[
 J^2\ge c\,\rho^{-2d/n}t^{d/n}
   \sum_{\rho^2/t\le k_j\le L} k_j^{\,d/n-2}.                             \tag{RE2}
\]

With resolving alphabets at \(\rho=\sqrt t\), the critical dimension \(d=2n\) requires
\[
                             J\ge c\sqrt{\log(1/t)}.                      \tag{RE3}
\]
Thus \(n>d/2\) is necessary for a uniform ratio in this family. In dimension four it excludes the plane even for directed hidden models with arbitrary tails. For \(d>2n\), the boundary argument gives the stronger
\[
              J\ge c_\varepsilon L^{(d-2n)/(2n)-\varepsilon}.              \tag{RE4}
\]
The line in dimension four requires at least \(c_\varepsilon L^{1-\varepsilon}\). The experiment here differs from the fixed alphabet in Theorem RD.

**Proof.** In (RB5) replace \(r\) by \(\rho\). The same conditional Jensen argument uses only (RE1). Quantize at side \(\rho\) and repeat Section 3 at any stride \(k\) with \(\rho^2/t\le k\le L\). The maximal conditional mass per cube is now at most \(C\rho^d(kt)^{-d/2}\). Consequently

\[
             H(X_k\mid X_0)\ge d\log(\sqrt{kt}/\rho)-C.                  \tag{RE5}
\]

Round the hidden placement into integer coordinates as before. Let \(A_k=X_{2k}-2X_k+X_0\). By the Markov property
\[
 H(A_k)\ge H(A_k\mid X_0,X_k)=H(X_k\mid X_0).
\]
For any integer vector \(A\), the entropy bound
\(H(A)\le(n/2)\log(C(1+\mathbb E|A|^2))\)
follows by adding independent uniform unit-cube noise and comparing the density to a centered Gaussian of matching scalar second moment. Thus \(\mathbb E|A_k|^2\ge c(kt/\rho^2)^{d/n}\) when \(kt/\rho^2\) exceeds a fixed constant.

For \(\Phi(k)=k^{-2}\mathbb E|X_k-X_0|^2\), stationarity and the parallelogram identity give the exact equality
\[
            \Phi(k)-\Phi(2k)=\frac{\mathbb E|A_k|^2}{4k^2}.
\]
All increments here are bounded at each fixed \(k\), even when the locations have infinite second moment. Sum at dyadic strides and use \(\Phi(1)\le C J^2\). Discarding a fixed number of initial summands to ensure \(kt/\rho^2\) large changes the sum by at most a fixed factor since \(\rho=o(1)\). This proves (RE2), including the critical logarithm.

To verify (RE4), put \(\delta=A\sqrt{t\log L}\) in Sections 4 and 5. Their formulas still hold. In (RB7) one may now use
\[
 U=C_* J^{d/(d-2n)}(\log L)^{(d-2)/(d-2n)}
\]
for the displacement scale \(R\) before rounding. The argument of Section 7 uses only the estimate \(\mathbb E D\le C U\), (RD2) with the new \(\delta\), and the endpoint entropy lower bound \(H(X_L\mid X_0)\ge(d/2)\log L-C\). In place of (RD7) one gets
\[
 p_U=C'\left(J^n L^{-(d-2n)/2}
                     (\log L)^{(d-2)/2}\right)^{(d-2)/(d-2n)} .
\]
For \(n=1\) one uses \(p_J=CJ\delta^{d-2}\) directly. The same integrations give (RE4), with the losses specified after (RD1).

A position process with long deterministic flights can have nearly maximal endpoint spread. At each stride the entropy lower bound here must still hold conditional on the present site and the preceding increment. Its contribution to the second difference consumes part of the fixed one-step second moment.

## 9. The recurrent planar case on the line

For \(d=2\), the power estimate of Section 7 for the line becomes critical. There is still a divergent lower bound, now using the order of the microscopic sites. Each pass across an interval must visit a prescribed list of thin slabs in order. If these lists admit too many alternatives, a subinterval of the observed trajectory avoiding a short list of values removes one alternative from every relevant slab.

**Theorem RL.** For a fixed immersive alphabet as in Section 1, smooth dimension \(d=2\), and a line placement, one has
\[
               J\ \ge\ c\sqrt{\frac{\log L}{\log\log L}}                 \tag{RL1}
\]
for all sufficiently large \(L\). The same conclusion holds for the resolving alphabets of Section 8. In both cases it holds for a directed realization without any stationary tail assumptions.

The proof also applies if the hidden graph has a map to the integer line sending edges to steps of size at most one, with at most \(J\) sites per integer and no metric constraint inside a fiber. For the original placement group the rounded addresses into consecutive slabs of width \(J\). The slab index then changes by at most one. Throughout this section write \(w\) for the integer bound on the number of sites per slab. We assume
\[
    1\le w\le c_0\sqrt{\log L/\log\log L}                                 \tag{RL2}
\]
with a sufficiently small \(c_0>0\), and derive a contradiction.

### 9.1. Prescribed hits

In dimension two, from any smooth starting point whose mark is at least \(R/2\) from a specified vector \(v\), the probability of hitting \(\{|f-v|\le \delta\}\) within heat time two is at most
\[
                  C\,\frac{1+\log(1/R)}{\log(1/\delta)}
                    \qquad(0<10\delta<R<1/2).                           \tag{RL3}
\]
One may use continuous time. We give details to handle both noninjective immersions and centers off the observed image.

The heat density at time \(s\le3\) satisfies
\[
 K_s(x,y)\le C s^{-1}\exp(-c\,\operatorname{dist}(x,y)^2/s).
\]
Indeed split its semigroup integral according as the midpoint is far from \(x\) or from \(y\), use (RB3) on one half and the increment estimate of Section 2 on the other. For small \(s\), the density is at least \(c/s\) when \(\operatorname{dist}(x,y)\le c'\sqrt s\). At \(x=y\) this follows by Cauchy–Schwarz on the ball of radius \(C_1\sqrt s\) capturing half the probability at time \(s/2\), using volume \(O(s)\). The gradient estimate of (RB3) on the two half steps gives the near-diagonal extension.

By the upper estimate and the inverse-image volume bound, the expected occupation of \(\{|f-v|\le2\delta\}\) up to time three is at most \(C\delta^2(1+\log(1/R))\). Indeed the initial Riemannian distance to that set is at least \(cR\) by Lipschitz continuity of \(f\). After hitting the smaller set, a geodesic ball of radius \(c''\delta\) about the hit point lies in the larger set. The lower heat estimate integrated from \(\delta^2\) to a fixed small positive time gives expected subsequent occupation at least \(c\delta^2\log(1/\delta)\). The strong Markov property proves (RL3).

Choose
\[
          \delta=L^{-1/8},\qquad R=L^{-a/w}
\]
with a fixed sufficiently small \(a>0\). By (RB5), or (RE1) and conditional Jensen, with probability tending to one every tick in a block of \(L\) steps satisfies \(|z_{X_i}-f(Z_i)|\le\delta\). For any two finite lists of at most \(w\) proxy values with mutual distance greater than \(R\), after a hit of the first list within \(\delta\), the probability of hitting the second within \(\delta\) in the remaining block is at most \(1/4\). This follows by a union bound in (RL3) since \(w=o(\log L)\) and \(a\) is small. Under (RL2), \(R<1/2\) and \(10\delta<R\) for large \(L\). For a prescribed sequence of \(k\) such lists with this separation between neighbors, the probability of visiting them in order is at most \(4^{1-k}\), uniformly over the smooth start. Use successive first hits. The same bound applies to a prescribed list in reverse order.

### 9.2. Many alternatives in every time interval

Put \(k=\lceil C_2\log L\rceil\) with \(C_2\) sufficiently large, and \(B=8w(k+2)\). There is a fixed tree of tick intervals inside one length-\(L\) block, of depth \(w\) with \(B\) children per node, having the following property with probability tending to one. At each internal node at least \(B/2\) children have pairwise mark ranges at distance greater than \(5R\). Here a range consists of the smooth marks at every tick of that child interval. In particular any prescribed or adaptively selected set of at most \(w(k+2)\) points can be avoided by a whole child interval, staying at distance greater than \(2R\).

To construct it, for each node of \(m\) steps and heat duration \(\tau=mt\), start the children at offsets \(\lfloor j m/B\rfloor\), \(0\le j<B\), each lasting \(\lfloor m/B^6\rfloor\) steps. For sufficiently small \(c_0\) in (RL2) we have
\[
           (4w+4)\log B < (a/w)\log L.
\]
Indeed \(\log B=O(\log\log L)\) uniformly in the stated range. By decreasing \(c_0\) one can take the left side smaller than half the right side. Hence the smallest tick length is at least \(L/(2B^6)^w\), which grows faster than every fixed power of \(B\) by taking \(a\) small. All roundings are harmless. At any internal node \(s=\sqrt{\tau}/B^2\) satisfies \(s>10R\) for large \(L\).

Call a starting mark bad if it is within \(s\) of some preceding sibling's starting mark. Given the preceding starting states, its probability of being bad is at most \(C B(B/\tau)s^2\le C/B^2\), by (RB3) and the mark-volume bound. The chance that at least \(B/4\) are bad is at most \(2^B(C/B^2)^{B/4}\) by successive conditioning. The probability that on any child interval the mark moves by \(s/4\) from its starting value is at most \(C B e^{-c B^2}\) by the increment estimate. Off these events the required separated children exist. A union bound over at most \(2B^w\) nodes tends to zero. This proves the property simultaneously at all levels.

### 9.3. Removing one option in every slab

Fix the initial slab for a block. Only \(2L+1\) slabs need to be considered. On each put the list of all its positive-mass proxies \(z_x\). The following spatial partitions are deterministic once this interval and the lists are specified.

Split at empty lists. On each consecutive run of nonempty lists start a piece at the leftmost slab. Its initial list is its reference list. Extend the piece to the right until the first slab whose list has distance greater than \(R\) from the reference list, where distance between lists means the minimum pairwise distance. Begin the next piece at that slab and continue. From every list of a piece delete **all** options within \(R\) of a member of the reference list. This deletes at least one option per list and empties the initial list of each piece. Recurse separately within each piece on these reduced lists, splitting again at empty slabs. There are at most \(w\) levels, with at most \(2L+1\) pieces at each level.

The probability that the smooth path visits, within \(\delta\), the reference lists of any \(k\) consecutive pieces in one run, in forward or reverse order, is at most
\[
                  p=2w(2L+1)\,4^{1-k}
\]
by Section 9.1. These visits may occur anywhere in the block. Take \(C_2\) large enough that \(p\le L^{-10}\).

Suppose now that no such visits occur, the good approximation by the actual proxies holds, and the time tree has the property of Section 9.2. An admissible hidden slab path on the root interval stays in one nonempty run. Its visited slab indices form an interval. It meets at most \(k+2\) pieces, since a longer traversal would have to pass the initial slabs of \(k\) consecutive pieces in order between its extreme positions. This uses only the unit bound on the slab increments.

The union of their reference lists has at most \(w(k+2)\) points. Choose a child interval avoiding all of them by more than \(2R\). Throughout that child, the actual proxy survives deletion since \(\delta<R\), and the hidden path stays within one of the reduced runs. In fact passing between pieces would require visiting an emptied initial slab. The same argument applies there, since all visits in the reduced problem would still be visits in the original time block to one of the precomputed lists at that level. After \(w\) descents no option can remain, a contradiction.

### 9.4. Removing the given starting slab

Call a block regular if the good approximation and the time-tree property hold. For each prescribed initial slab, Section 9.3 forces a smooth event of probability at most \(p\) in every regular block, uniformly over the smooth starting state. The regularity flag itself need not be a smooth event.

In \(s\) consecutive blocks, given the first slab, there are at most \((2L+1)^s\) choices for successive initial slabs and \(2^s\) choices of flags. For any fixed such description with at least \(s/2\) regular blocks, the probability of all the required smooth events is at most \(p^{s/2}\) by the Markov property. Restricting the first slab to a finite set of size \(m_0\), the resulting probability is at most
\[
                     m_0\big(2(2L+1)\sqrt p\big)^s.
\]
This tends to zero for large fixed \(L\). Exhausting the countable initial slabs shows that the chance of at least half regular blocks tends to zero as \(s\) grows. But by stationarity the expected fraction of regular blocks is their one-block probability, arbitrarily close to one for all sufficiently large \(L\). This contradiction proves (RL1).

A line with bounded jump ratio is therefore impossible uniformly over positive ticks tending to zero for every immersive smooth dimension \(d\ge2\), by combining RL with RD. Neither proof requires an imposed microscopic identification, a common stationary distribution over the ticks, or bounds on the sizes of their stationary tails.

## 10. Matching the information bound by a stationary block realization

The cut result has a converse with **all words** of a block alphabet. Here no support graph is imposed. Let \(m=\lceil t^{-1/2}\rceil\) and retain each successive complete \(m\)-letter block as one symbol, in its original order. Only the hidden chain runs on the block clock. This choice keeps the information carried by the latent motion within one block comparable to that carried by observation noise.

**Theorem RH.** For the smooth experiment of Section 1 the infimum of stationary site entropy over all countable directed Markov models of this block process, with independent block emissions conditional on sites, is
\[
                  \frac d4\log(1/t)+O(1).                                \tag{RH1}
\]
There is no requirement that the sites arise from a spatial placement. The construction gives a stationary model, hence one consistent choice for all record lengths. Unblocking and choosing a uniform phase gives an exact countable model of the single-tick law. The entropy assertion in (RH1) concerns the block chain before unblocking.

The lower bound follows from (RC1). The histories on opposite sides of a block boundary are conditionally independent given the site immediately after the boundary. Their information dominates the strict-half information by omission of one letter.

### 10.1. Uniform smoothing of a whole word instrument

For \(|w|=m\) let \(T_w(x,y)\) denote the kernel with respect to \(\mu\) of
\[
       K_{t/2} M_{f_{w_1}} K_t M_{f_{w_2}}\cdots
                K_t M_{f_{w_m}} K_{t/2}.
\]
The sum of these nonnegative kernels is \(K_{mt}\). Adjacent block kernels compose at their common endpoint, so each inter-observation gap is still \(t\). We need the following uniform estimate for each fixed positive integer \(k\), where \(r=t^{1/4}\),
\[
 \sup_x\sum_{|w|=m}\int |\nabla_x^k T_w(x,y)|\,d\mu(y)
      \le C_k r^{-k}.                                                     \tag{RH2}
\]
The corresponding reversed estimate follows by reversing words. The constants do not involve the number of words.

Here is a proof allowing zeros of the likelihoods. For \(0\le s\le1\), use the derivative energy
\[
           E_s(u)=\sum_{j=0}^k a_j s^j|\nabla^j u|^2,\qquad a_0=1
\]
with successive fixed positive ratios \(a_j/a_{j-1}\) sufficiently small. Two rules apply:
\[
\begin{split}
 E_{s+h}(K_hu)&\le e^{C h}K_h E_s(u),\qquad s+h\le1,\\
 E_s\left(\sum_i f_i u_i\right)&\le(1+Cs)\max_i E_s(u_i)
                                     \quad\text{pointwise}.
\end{split}                                                               \tag{RH3}
\]

For the heat rule, differentiating the heat equation \(j\) times gives
\[
 (\partial_h-\Delta)|\nabla^j K_h u|^2
 \le -2|\nabla^{j+1}K_hu|^2+C\sum_{\ell\le j}|\nabla^\ell K_h u|^2 .
\]
Indeed commuting a covariant derivative past the traced pair contributes curvature times a derivative of order at most \(j\), or derivatives of curvature multiplying lower derivatives. Iterating the tensor commutator \([\nabla_a,\nabla_b]V=\mathrm{Rm}_{ab}V\) gives the displayed bound by compactness. The derivative of \((s+h)^j\) is absorbed by the negative term at \(j-1\) if \(j a_j\le a_{j-1}\). Lower derivatives are controlled by the energy since \(s+h\le1\). The parabolic comparison principle gives the first rule.

For the second, at a fixed point put
\[
 v_{ij}=\sqrt{a_j}s^{j/2}\nabla^j u_i,\quad
 v_j=\sum_i f_i v_{ij},\quad V_j=\sum_i f_i|v_{ij}-v_j|^2,
 \qquad M_*^2=\max_i E_s(u_i).
\]
The vector with entries \(v_j\) has squared norm at most \(M_*^2-\sum_j V_j\). The terms where one derivative falls on \(f_i\) in the scaled product expansion at order \(j\) are bounded by \(C\sqrt{sV_{j-1}}\) in norm. Subtract \(v_{j-1}\) using \(\sum_i\nabla f_i=0\), and use \(|\nabla f_i|\le C\sqrt{f_i}\) as in Section 6. Terms with two or more derivatives on \(f_i\) are bounded by \(Cs M_*\) using smoothness and the fixed alphabet size. Squaring the sum, the cross term \(C M_*\sqrt{s\sum_j V_j}\) costs at most \(\sum_j V_j+C's M_*^2\). The squared error terms are \(O(s M_*^2)\) since \(\sum V_j\le M_*^2\). This proves (RH3), including \(s=0\).

Apply these rules backwards to terminal functions \(g_w(y)\) of sup norm at most one, allowing separate functions for every word. At a measurement combine the children corresponding to each possible next symbol and at a heat step increase \(s\) by its duration. Start at \(s=0\). The total multiplicative cost is at most \(\exp(C(mt+m^2t))=O(1)\). At \(s=mt\asymp r^2\) this bounds the \(k\)-th derivative of \(\sum_w T_w g_w\) by \(C r^{-k}\). Bounded measurable terminal functions are allowed by smoothing in the first backwards half step. At any point and in any fixed component of the derivative tensor take \(g_w\) to be the sign of that component of the kernel derivative as a function of \(y\). Summing over the finitely many components proves (RH2).

### 10.2. A positive decomposition with low entropy

Partition \(M\) into finitely many measurable chart pieces with closures inside larger coordinate charts. Inside each piece use nested coordinate cubes of side \(h_j=r2^{-j}\), \(j\ge0\), intersected with the piece, omitting null cells. Enlarging each cube by a factor of three stays in the chart for small \(t\), and the enlargements have bounded overlap. For product cells \(A\times B\) at level \(j\), take the infimum of each \(T_w\) on the cell. This yields increasing lower step kernels \(P_w^j\), with
\[
       \sum_w\int (T_w-P_w^j)\,d\mu\,d\mu\le C 2^{-j}.                   \tag{RH4}
\]

To check this estimate it suffices to bound the oscillation on each product cube \(Q\) of side \(h=h_j\), using the enlarged cube \(3Q\) for derivative estimates. For any fixed integer \(k>2d\), smooth scalar \(g\) on \(3Q\) satisfies, in product coordinates,
\[
 h^{2d}\operatorname{osc}_{Q}g
 \le C\sum_{i=1}^{2d}\sum_{\ell=1}^k h^\ell
                   \int_{3Q} |\partial_i^\ell g|.
\]
Indeed scale to unit size, subtract the mean on the enlargement and multiply by a smooth compactly supported cutoff equal to one on the original cube. The sup norm of the result is bounded by its \(L^1\) norm plus the \(L^1\) norms of the pure order-\(k\) derivatives, up to a constant. Use Fourier inversion and the integrability of \((1+\sum_i|\xi_i|^k)^{-1}\). Terms without derivatives on \(g\) are controlled by the \(L^1\) Poincaré estimate on the enlarged cube, obtained by integration along coordinate segments. This proves the stated inequality. No mixed derivatives between the two ends of the kernel enter it. Summing using bounded overlap, chart norm comparisons, (RH2) and its reverse costs \(C\sum_{\ell=1}^k(h/r)^\ell\le C'2^{-j}\). This proves (RH4).

Put \(P_w^{-1}=0\). For each \(\alpha=(j,A,B)\) let \(c_\alpha\) be the integral on \(A\times B\) of \(\sum_w(P_w^j-P_w^{j-1})\). Ignore zero weights, and let \(R_\alpha(w)\) be the analogous word-specific integral divided by \(c_\alpha\). With \(a_\alpha=1_A/\mu(A)\), \(b_\alpha=1_B/\mu(B)\),
\[
       T_w(x,y)=\sum_\alpha c_\alpha R_\alpha(w)
                                       a_\alpha(x)b_\alpha(y)             \tag{RH5}
\]
almost everywhere. The weights sum to one and \(\Pr(j>u)\le C2^{-u}\) for integer \(u\ge0\), by (RH4).

Define the countable transition
\[
              P_{\alpha\beta}
               =c_\beta\int b_\alpha(z)a_\beta(z)\,d\mu(z).
\]
Both \(\sum_\alpha c_\alpha a_\alpha\) and \(\sum_\alpha c_\alpha b_\alpha\) equal one almost everywhere by integrating the total kernel \(K_{mt}\). Hence \(P\) is stochastic and \(c\) is stationary. Emitting \(R_\alpha\) independently at each site gives all block words by (RH5) and multiplication of the neighboring kernels.

It remains to check the entropy. The refinement index has bounded entropy and bounded mean by its geometric tail. The number of choices for \(A\) is \(O(h_j^{-d})\) at level \(j\). Thus \(H(A\mid j)\le d\log(1/r)+C\), where the entropy is averaged over the random level. Take representatives \(x_A,x_B\) in the cells. Under the weights \(c_\alpha\),
\[
          \mathbb E\operatorname{dist}(x_A,x_B)\le C r
\]
by the cell diameter bound, (RH5) summed over the words and the heat increment estimate at time \(mt\). For given \(j,A\), compare the conditional law of \(B\) with weights proportional to \(\exp(-\operatorname{dist}(x_A,x_B)/r)\). Their normalizer is at most \(C2^{dj}\) by chart cube counts in successive balls of radius \(pr\), \(p\) a positive integer. Indeed only \(C(1+pr/h_j)^d\) chart cubes can meet such a ball, uniformly over the finite chart family by local metric comparison. The averaged conditional entropy \(H(B\mid j,A)\) is therefore bounded. Together these estimates give (RH1).

For a countable realization on individual ticks, augment each site by its drawn block and a position in that block. Move deterministically through the block and at its end choose a new site and block with the displayed transition and emission rule. The position is uniform in stationarity. Every phase gives the desired ordinary words by stationarity of the smooth source. This conversion introduces the phase and the word in the hidden state. It gives neither the sharp block entropy on individual ticks nor bounded jumps. In particular the transition in (RH5) can connect a cell to infinitely many refinements meeting it.

### 10.3. A second endpoint and all longer block sizes

In fact let \(m\ge\lceil t^{-1/2}\rceil\) be arbitrary. Define \(R=\min(\sqrt{mt},1)\). In the same unrestricted countable block model the sharp stationary site entropy is
\[
 \inf H(\text{site})=
             d\log(1/r)+d\log(R/r)+O(1),                                  \tag{RH6}
\]
with a constant independent of \(m\). The second term counts information about the other end of a long block. Ordinary past-future mutual information at one cut cannot see that term.

For the upper bound, the smoothing proof leading to (RH2) needs only the first \(\lceil t^{-1/2}\rceil\) measurements from the differentiated end. All later suffixes collapse to terminal functions of sup norm at most one since the sums are stochastic. Reversing gives the other endpoint estimate. Hence (RH4) and the whole construction remain valid. The expected distance of the representatives is now \(O(R)\) by the heat increment bound or compactness. In the conditional entropy of \(B\) compare with weights \(\exp(-\operatorname{dist}(x_A,x_B)/R)\), with normalizer at most \(C(R/h_j)^d\). This adds at most \(d\log(R/r)\).

For the lower bound, the current block and all other blocks are conditionally independent given its site. Their mutual information is a lower bound on the site entropy. Write the current block as ticks \(1,\ldots,m\). Let \(V\) be the pair of \(r\)-cube indices of \(f(Z_1)\) and \(f(Z_m)\). The largest joint mass is at most \(C r^{2d}R^{-d}\), by volume and the heat density at time \((m-1)t\) (use the semigroup beyond time one). Thus \(H(V)\ge d\log(1/r)+d\log(R/r)-C\).

The first and last \(\lceil t^{-1/2}\rceil\) letters in the current block give estimates of both marks with squared errors \(O(r^2)\), by the argument of (RB4) including the boundary letter. The estimates may overlap. The adjacent windows outside the block do the same. Their index errors have bounded entropy as in Section 3. Therefore the entropy of \(V\) conditional on either record is at most a constant. The general inequality \(I(A;B)\ge H(V)-H(V\mid A)-H(V\mid B)\) proves the lower bound.

For \(1\le m<\lceil t^{-1/2}\rceil\) the same positive construction works with cell radius \(\sqrt{mt}\), since \(m^2t\) stays bounded in (RH3). It gives the interval of bounds
\[
    d\log(1/r)-C\ \le\ \inf H(\text{site})\
                        \le\ d\log(1/\sqrt{mt})+C.                        \tag{RH7}
\]
The single-tick version of this upper bound is stronger in entropy than storing an entire block. The correct leading term throughout the short-block interval is not determined here.

## 11. Universal bounded degree for every finite collection of clocks

Spatial polynomial growth is an additional requirement on an otherwise very general construction.

**Theorem RT.** Fix finitely many positive heat gaps \(S\) on a closed connected smooth manifold and a finite continuous likelihood tuple. For every \(\eta>0\) there exists a common stationary countable directed model with all of the following properties.

* All mixed words agree, including arbitrary lengths and all blank patterns. A single stationary probability and site readout work for every control.
* The graph of all possible jumps in either direction over all controls has bounded degree. Each step is irreducible and aperiodic. After deleting identically absent letters the readout has a common positive floor.
* For its stationary probability \(\pi\), writing \(N_\pi(\epsilon)\) for the number of sites sufficient to capture mass \(1-\epsilon\),
\[
                    N_\pi(\epsilon)\le C_\eta\epsilon^{-\eta}
                        \quad (0<\epsilon<1).                            \tag{RT1}
\]
The chain in this assertion may depend on \(\eta\). Equivalently one can prescribe any positive Rényi order in advance and obtain finite stationary Rényi entropy of that order by choosing a sufficiently small \(\eta\).

The support used here has exponential growth. The theorem gives no finite Euclidean placement, no commuting requirement and no claim that one model satisfies (RT1) for all positive \(\eta\). It uses a tree of pairs of control-letter labels. The inward half of every excursion reads one component in reverse order. Only the turn needs a coefficient depending on the entire excursion. The two endpoint factors are chosen to allow a single common site readout for varying controls.

### 11.1. A small signed matrix for every excursion

Write \(q\) for the number of remaining letters. A single letter is immediate, so suppose \(q\ge2\). Take \(0<a<\min S\) and use the operators
\[
                    X_{s,i}=K_{s-a} M_{f_i} K_a .
\]
The parameter \(s\) is the gap **preceding** letter \(i\). The first parameter in a stationary word is arbitrary. The sum over \(i\) is \(K_s\), and the row at the constant in the heat eigenbasis is independent of \(s\).

Take an orthogonal projection \(F\) on the first \(h\) real heat eigenfunctions, starting with \(\phi_0=1\), and put \(H=I-F\). Use eigenenergies \(E_j\) in nondecreasing order with multiplicity. Choose a finite quadrature \((z_r,w_r)\) with positive weights, exact for all products of pairs of retained eigenfunctions, by taking a finite convex combination representing their integrals. The map \(U\) evaluating the retained functions on that grid is isometric into \(\ell^2(w)\). Set
\[
                  R_{s,i}=U F X_{s,i} F U^*.
\]
All entries satisfy \(R_{s,i}(r,l)\ge c_* w_l\) for large \(h\), with \(c_*>0\) independent of \(h\). Indeed the full kernels are strictly positive and the eigenfunction expansions converge absolutely uniformly. For any fixed \(c>0\), \(\sum_j e^{-c E_j}(1+\|\phi_j\|_\infty)<\infty\), by the finite heat trace and the bounded \(L^2\)-to-sup norm of a short heat step. The sum over letters is stochastic with invariant weights \(w\), and \(w R_{s,i}\) is independent of \(s\).

Write \(z=(s,i)\) for a control-letter pair in the finite set \(\mathcal A\). A complete excursion with \(k\ge2\) letters has the \(h\)-square matrix
\[
          C_{z_1\ldots z_k}=F X_{z_1}H X_{z_2}H\cdots H X_{z_k}F,
          \qquad
          \|C_{z_1\ldots z_k}\|\le \theta^{k-1},
          \qquad \theta=e^{-(\min S)E_h}.                                \tag{RT2}
\]
Indeed the two heat factors around each \(H\) combine into \(H K_{s_j}\) for the succeeding control. Each multiplication has norm at most one. Summing over the first letter, or over the last letter with controls fixed, gives the zero matrix by the block diagonality of \(K_s\). The row indexed by 0 is independent of the first control.

### 11.2. A scalar return process

Choose \(p\in(0,1)\), later close to one, and set \(u=1-p\). The scalar vertices are a root and two vertices \(U_v,V_v\) for each nonempty string \(v\) of pairs of elements of \(\mathcal A\). For the empty string \(V_\varnothing\) means the root. Write \(\hat v\) for the string with its last pair removed. The scalar transition before splitting is as follows.

* At the root hold with probability \(p\), otherwise go to a uniformly chosen \(U_v\) at depth one.
* At \(U_v\) turn to \(V_{\hat v}\) with probability \(p\), turn to \(V_v\) with probability \(up\), and with the remaining probability \(u^2\) take a uniformly chosen child on the \(U\) side.
* At \(V_v\) go deterministically to \(V_{\hat v}\).

The first return law to the root is \(p u^{k-1}\) at each \(k\ge1\). Thus the root has stationary mass \(p\) and return probability \(p\) at every positive time by the renewal equation. The invariant probability is normalized expected occupation before first return. Split the root into two copies \(o_+,o_-\) with equal incoming proportions and identical outgoing rows. Denote the scalar stochastic matrix and stationary probability by \(B,\xi\). Use a column \(a_0\) and a row \(b_0\) supported on the split root, with entries \((2/p,0)\) and \((p/2,1-p/2)\) respectively. Then
\[
        \xi a_0=b_0{\bf1}=1,\qquad b_0 B^g a_0=1\quad(g\ge0).             \tag{RT3}
\]
For \(g=0\) this uses the specified split. For \(g\ge1\) it follows from the root return probabilities. This is the same scalar identity as in the earlier spectral construction, now with a different support graph.

### 11.3. Local positive edge matrices

Over each scalar vertex place the quadrature grid and a uniform sign vector \(\sigma\in\{-1,1\}^h\). Write \(\phi(r)=(\phi_\ell(z_r))_{0\le\ell<h}\) and \(e(\sigma)=(\sigma_\ell)_{0\le\ell<h}\) as columns. For an allowed scalar edge \(x\to y\), the matrix assigned to the new pair \(z=(s,i)\) has entry from \((x,r,\sigma)\) to \((y,l,\tau)\)
\[
 M_z=2^{-h}\big[B_{xy} R_z(r,l)
                      +w_l\, D_z(x,r,\sigma;y,l,\tau)\big].             \tag{RT4}
\]
All other entries are zero. On a root-to-root edge \(D_z=0\). On every other edge use
\[
                         D_z=L^\top A_z R,
\]
where \(L=e(\sigma)\) at a nonroot source and \(L=a_0(x)\phi(r)\) at a root source. Take \(R=e(\tau)\) at a nonroot destination and \(R=b_0(y)\phi(l)\) at a root destination. Here the unindexed column \(R\) is distinct from the low grid matrix \(R_z\).

Set \(\lambda=\sqrt\theta\). For a stored symbol \(\alpha=(s',i')\in\mathcal A\), define
\[
 d_z(\alpha)={\bf1}_{s=s'}({\bf1}_{i=i'}-1/q),\qquad
 d_z^0(\alpha)=|S|^{-1}({\bf1}_{i=i'}-1/q).
\]
Define \(D^{\rm in}_z(\alpha)\) to be diagonal with \(d_z^0(\alpha)\) at index 0 and \(d_z(\alpha)\) at the other indices. All the following matrices act in the \(h\)-dimensional mode coordinates.

For \(v=((\alpha_1,\beta_1),\ldots,(\alpha_j,\beta_j))\), let
\[
 w(v)=\alpha_1\cdots\alpha_j\beta_j\cdots\beta_1,\qquad
 w(v,z)=\alpha_1\cdots\alpha_j z\beta_j\cdots\beta_1 .
\]
The assignments to edges are

* the entrance from a root copy to \(U_v\), \(j=1\), uses \(A_z=\lambda D^{\rm in}_z(\alpha_1)\),
* \(U_{\hat v}\to U_v\), \(j\ge2\), uses \(A_z=\lambda {\bf1}_{z=\alpha_j}I\),
* \(V_v\to V_{\hat v}\), \(j\ge2\), uses \(A_z=\lambda {\bf1}_{z=\beta_j}I\),
* \(V_v\to V_{\hat v}\), \(j=1\), uses \(A_z=\lambda d_z(\beta_1) I\),
* the odd turn \(U_v\to V_v\) uses \(A_z=\lambda^{-2j} C_{w(v,z)}\),
* the even turn \(U_v\to V_{\hat v}\) uses
\[
 A_z=\lambda^{-(2j-1)} C_{w(v)}
 \begin{cases}
    d_z(\beta_1), &j=1,\\
    {\bf1}_{z=\beta_j}, &j\ge2.
 \end{cases}
\]

In particular every turn has norm at most \(\lambda\) by (RT2). All positive scalar transition probabilities have a lower bound independent of \(h\). The absolute perturbation in (RT4), before \(w_l\), is at most
\(C h (1+\max_{\ell<h}\|\phi_\ell\|_\infty)^2\lambda\).
This tends to zero. Indeed the finite trace at any short time gives \(h\le C_\epsilon e^{\epsilon E_h}\) and smoothing gives \(\|\phi_\ell\|_\infty\le C_\epsilon e^{\epsilon E_h}\) for \(\ell<h\). Thus for large fixed \(h\) the error is below half the baseline on every allowed edge. No lower bound on quadrature weights is needed.

Set \(P_s=\sum_i M_{s,i}\). The signed entrance and last-edge terms vanish after summing over \(i\) by centering. All other perturbations have mean zero in both source and destination signs. Consequently \(P_s\) is stochastic with invariant probability \(\nu\) equal to \(\xi\) times grid weights times uniform signs. Also
\[
                              \nu M_{s,i}\ \text{is independent of }s.    \tag{RT5}
\]
For the baseline use the low row identity of Section 11.1. For perturbations the only possible contribution is the entrance term, where integration in the source grid retains only mode 0. Its factor is \(d^0_z\), independent of \(s\).

### 11.4. Equality of all words

Expand the product of (RT4) between \(\nu\) and \({\bf1}\). A contiguous string of perturbations has to begin at a root and end at a root, since every internal endpoint otherwise leaves an unpaired centered sign. Split such a string further at each intermediate root. At a nonroot intermediate position the sign inner products give the identity in the mode coordinates and the grid weights sum to one. Hence each complete signed excursion contracts exactly its ordered matrices \(A_z\), with the root vectors at its ends.

For a fixed length \(k\ge2\), there is one possible turn depth \(j=\lfloor k/2\rfloor\) and parity. The \(k-1\) ordinary factors of \(\lambda\) cancel the turn denominator. Summing over stored labels fixes every internal letter and control. The terminal centering recovers the last letter because the sum over that letter in (RT2) vanishes. At the entrance the same argument applies to the first letter. In mode 0 the first control has been averaged uniformly, which gives the same result by first-control independence of that row. Thus the excursion contributes exactly \(U C_{z_1\cdots z_k}U^*\) on grid coordinates and \(a_0 b_0\) on the scalar coordinates.

Between such excursions the baseline contributes the low grid operators \(R_z\) and one power of \(B\) per letter. Every scalar factor is one by (RT3), including a gap of zero between consecutive excursions. In grid coordinates the identity \(U^*U=I\) leaves exactly the expansion of the original continuum transfer product according to \(F+H\) at each intermediate cut. The beginning and end retain the constant. Thus
\[
 \nu M_{z_1}\cdots M_{z_k}{\bf1}
           =\langle1,X_{z_1}\cdots X_{z_k}1\rangle .
\]

Finally choose a common small \(\gamma>0\) with \(M_{s,i}>\gamma P_s/q\) on the entire support. This follows from the half-baseline estimate and the uniform upper bound for the finite low kernels. Write \(N_{s,i}=(M_{s,i}-\gamma P_s/q)/(1-\gamma)\). Augment sites by the arrival letter \(i\), taking the step from \((v,i)\) to \((v',j)\) with probability \(N_{s,j}(v,v')\). The stationary probabilities \((\nu N_{s,j})(v')\) are independent of \(s\) by (RT5). Emit the stored letter with probability \(1-\gamma\), otherwise a uniform letter. This implements \(M_{s,i}\) after summing over the stored arrival letters, including at the first stationary tick. The scalar graph is irreducible and aperiodic, and all its edges support every finite auxiliary choice.

At depth at most \(l\) there are at most \(C_h|\mathcal A|^{2l}\) sites, and the stationary mass beyond is at most \(C_p u^{2l}\) by the geometric return policy. Indeed each deeper level is visited at most twice per return excursion, with probability at most \(u^{2j-1}\) at depth \(j\). Choose \(p\) before \(h\) so that \(\log|\mathcal A|/|\log u|<\eta\). This gives (RT1). The sum of the powers of order \(0<\alpha<1\) of the masses is bounded by summing \(C |\mathcal A|^{2l(1-\alpha)}u^{2l\alpha}\) over levels, finite when \(p\) is sufficiently close to one for the specified order.

This construction separates the bounded-degree question from the polynomial growth or Euclidean placement question. It implements a whole finite schedule without any assumptions on coincidences among the spectrum or on sparsity of multiplication by the marks. An infinite control alphabet would also enter the tree labels, so no such extension follows as stated.

## 12. A single concentrated bounded-degree model

The finite-clock theorem can be strengthened. The full word tree in RT placed every long excursion deep in the tree, even if it repeatedly used just one spectral direction. The following recursive construction pays for depth only when successively more spectral directions are avoided.

**Theorem RP.** Under the assumptions of Theorem RT there is one common model satisfying all its conclusions and
\[
             \log N_\pi(e^{-u})=o(u).
\]
In fact \(\sum_x\pi_x^\alpha<\infty\) for every \(\alpha>0\). The union support has bounded degree. Its geometry is a rooted tree with finite decorations and two additional renewal lanes. This result removes all spectral locality assumptions for bounded degree at a finite collection of positive clocks. The geometry need not have polynomial growth.

### 12.1. A recursive four-port representation

Keep the low grid, quadrature, split \(F,H\), transfers \(X_z\) and finite controlled alphabet \(\mathcal A\) of Section 11. Let \(H_j\) be the span closure of eigenfunctions indexed at least \(j\) and denote its projection by \(Q_j\), starting with \(Q_h=H\). Write \(D_z^j=Q_j X_z Q_j|_{H_j}\). For \(j\ge h\),
\[
     \|D_z^j\|\le e^{-t_* E_j},\qquad t_*=\min S>0.                        \tag{RP1}
\]
The proof uses the following elementary matrix representation independent of the heat structure.

Given real unit vectors \(u,v\in H_j\), make a node with four ports \(A,P,B,O\). It will represent the scalar coefficient \(u^\top D_{w_1}^j\cdots D_{w_k}^j v\) for every internal word, including the empty one. Write \(e=\phi_j\), \(u=u_0 e+u'\), \(v=v_0 e+v'\) with \(u',v'\in H_{j+1}\). Take the entrance row and exit column in the order \(A,P,B,O\),
\[
        l=(1,u_0,0,\langle u',v'\rangle),\qquad
        r=(0,v_0,1,1)^\top.                                               \tag{RP2}
\]
The actual edges in the node and its subtree each consume one control-letter pair. These two vectors are factors for entry and exit, not additional edges.

For each source \(a\in\{A,P\}\) and destination \(b\in\{P,B\}\), set
\[
         f_A=u',\quad f_P=e,\qquad g_P=e,\quad g_B=v'.
\]
Use a one-edge entry \(f_a^\top D_z^j g_b\) at label \(z\) from \(a\) to \(b\). For each such pair and each pair \(z,z'\in\mathcal A\), form
\[
          \tilde u=Q_{j+1}(D_z^j)^* f_a,
       \qquad \tilde v=Q_{j+1}D_{z'}^j g_b .
\]
When both are nonzero, allocate a distinct child at index \(j+1\) with unit vectors \(\tilde u/\|\tilde u\|\), \(\tilde v/\|\tilde v\|\). Insert the following two directed matrix blocks.

* From \(a\) to that child's ports put the row \(\|\tilde u\|\,l_{\rm child}\) at label \(z\) only.
* From the child's ports to \(b\) put the column \(\|\tilde v\|\,r_{\rm child}\) at label \(z'\) only.

There are no other edges within this recursive description. Each node has at most \(4|\mathcal A|^2\) children, and every assigned entry at the current level is bounded by \(e^{-t_*E_j}\).

**Path identity.** Begin with \(l\), use the matrices of any word in order within this subtree and end at the original node with \(r\). Sum the resulting products over all such paths. The result is \(u^\top D_{w_1}^j\cdots D_{w_k}^j v\).

Indeed \(lr=u^\top v\) by (RP2) for the empty word. Induct on word length simultaneously for all nodes. In a nonempty path, consecutive visits to the original node are joined by one local edge or by an excursion into one specific child. In the latter case the two outside letters determine the child once the two ports are fixed. Its interior word is shorter by two, so induction gives exactly the corresponding matrix product between \(f_a\) and \(g_b\) with \(Q_{j+1}\) at every strictly intermediate cut. For a local edge there are no such cuts. At any strictly intermediate visit to the original node the only possible port is \(P\), implementing \(e e^\top\). The endpoints use \(u'\) or \(u_0 e\) and \(v'\) or \(v_0 e\), respectively. Adding paths is therefore precisely the expansion using \(I_{H_j}=e e^\top+Q_{j+1}|_{H_j}\) at each intermediate cut. The fourth port contributes only to the empty internal word. This proves the identity. No convergence of infinite path sums is needed, since each step has finite degree.

### 12.2. Attaching the low modes

For each \(0\le i,j<h\) and \(\alpha,\beta\in\mathcal A\), form
\[
                 u_*=H X_\alpha^*\phi_i,\qquad
                 v_*=H X_\beta\phi_j .
\]
If both are nonzero, attach one top node of the preceding construction at level \(h\) with the normalized vectors \(u_*,v_*\). At new observed pair \(z\), the block from the \(h\) low modes to the top ports has just row \(i\) nonzero, equal to
\[
             \|u_*\|\,l\begin{cases}
                  d_z^0(\alpha),&i=0,\\
                  d_z(\alpha),&i>0.
                  \end{cases}
\]
The block from the top ports back to the low modes has just column \(j\) nonzero, equal to \(\|v_*\|\,r\,d_z(\beta)\). Here \(d_z^0,d_z\) are the centered factors of Section 11.3. Denote all the resulting local signed matrices, including the recursive blocks, by \(A_z(x,y)\), where \(x,y\) range over the nodes and a low root. They are zero on the direct root loop. With
\[
 c_*'=\min(a,t_*-a)>0
\]
the norms of the two top vectors before normalization are at most \(e^{-c_*' E_h}\) by the heat factors.

For every fixed word of length at least two, the sum of products starting at a low mode and returning to a low mode for the first time at its last step is exactly its \(C\)-matrix from (RT2). The path identity proves this before centering, with the labels forced to match at the two boundary steps. The first- and last-letter sums of \(C\) vanish, so centering leaves the sum unchanged. For row 0, averaging over the first control is harmless by the same row identity as in RT. Omitting zero top vectors discards only zero terms. All these statements hold for every choice of \(h\).

### 12.3. Positive scalar support

The scalar vertex for each four-port node is a single vertex. Let \(K=4|\mathcal A|^2\). At an ordinary node of level \(j\) use holding probability \(1/8\), put probability
\[
                         (16K)^{-1}e^{-t_*E_j/2}
\]
on each present child edge and send the rest to its parent. The parent receives at least \(13/16\). At the unsplit root hold with probability \(p=1/4\) and give total probability \(\zeta>0\) uniformly to the ordinary top nodes, when there are any. Choose \(\zeta\) a sufficiently small fixed constant, or zero when there are none.

As in the scalar renewal argument, the ordinary part killed on return to the root contracts the column \(2^{\rm depth}\) by a factor at most \(21/32\), with top depth one. Its first-return masses \(v_k\) from the root satisfy \(v_k\le2\zeta(21/32)^{k-2}\) for \(k\ge2\). In particular they are at most half of \(p(1-p)^{k-1}\) by a fixed choice of \(\zeta\). Supply the remaining return masses \(q_k=p(1-p)^{k-1}-v_k\), \(k\ge2\), on simple outward and returning lanes. Explicitly from the root enter the outward lane at depth one with probability \(\sum_{k\ge2}q_k\). At depth \(l\) choose return to depth \(l-1\), return to depth \(l\) or advancement to depth \(l+1\) on the outward lane in the proportions \(q_{2l},q_{2l+1},\sum_{k\ge2l+2}q_k\), respectively. The returning lane descends deterministically and depth zero means the root. These choices realize the desired return masses.

Split the root and use \(a_0,b_0\) as in Section 11.2. We obtain the scalar identity (RT3). Denote its scalar stationary probability again by \(\xi\). For every ordinary child the flow to its parent equals the flow from the parent, by summing stationarity over the descendant subtree. If \(m_j\) is the total mass at level \(j\) of ordinary nodes, then
\[
                   m_{j+1}\le (1/13)e^{-t_*E_j/2}m_j,\qquad j\ge h .
\]
It follows that \(m_{h+l}\) decreases faster than every exponential in \(l\), since \(E_j\to\infty\). The number of nodes at that level is at most \(h^2|\mathcal A|^2 K^l\). The two extra lanes have exponential tails with bounded width by the geometric total return law.

### 12.4. Finishing the model

Use (RT4) with four signs instead of \(h\) signs, hence uniform weight \(2^{-4}\). The perturbation is \(L^\top A_z(x,y)R\). At a root endpoint take the corresponding \(h\)-vector \(a_0(x)\phi(r)\) or \(b_0(y)\phi(l)\) as before. At each ordinary endpoint use the four sign coordinates. All perturbations involving the additional lanes are zero.

On ordinary edges and loops the absolute perturbations before the grid weight are bounded by a fixed constant times \(e^{-t_*E_j}\), with \(j\) the parent level on an edge. The corresponding baseline is at least a fixed positive constant times \(e^{-t_*E_j/2}\). At the top, there are at most \(h^2|\mathcal A|^2\) choices and all allowed baseline probabilities before the grid weight are at least \(c h^{-2}\). The perturbation has absolute value at most
\(C e^{-c_*'E_h}\max_{i<h}(1+\|\phi_i\|_\infty)\)
since only one row or column is used there. As in Section 11, the short-time trace and sup norm estimates make both relative perturbations uniformly small by taking \(h\) large. Fix such an \(h\). The half-baseline positivity bound follows.

The stationarity, initial row identity (RT5) and positive site conversion in Section 11.4 apply verbatim at the level of matrices. In more detail, averaging a nonroot source sign kills the corresponding perturbation. At an entrance, the source grid average keeps just row 0 with the control-independent factor. Summing over letters kills each entrance and final return. Orthogonality of the four signs contracts the consecutive matrices exactly on ordinary vertices. By Section 12.2 every complete ordinary excursion contributes \(U C_w U^*\) on the grid and \(a_0 b_0\) on the root. Hence the scalar factors cancel by (RT3) and the observable products are the exact continuum products.

All auxiliary multiplicities are finite constants once \(h\) is fixed. For \(0<\alpha<1\), the sum of \(\alpha\)-powers of the masses at level \(h+l\) is bounded by \(C K^{l(1-\alpha)}m_{h+l}^\alpha\), which is summable. The extra lanes also have summable powers. Alternatively to capture mass \(1-e^{-u}\), it suffices to retain \(O(u)\) depths of the lanes and \(o(u)\) depths of the ordinary tree. This proves the stated concentration and completes RP.

The recursive step applies to arbitrary compact operator tuples with a common singular tail estimate of the type (RP1) and sufficiently small connections to a positive finite compression. Here heat supplied those estimates directly. Concentration therefore costs no obstruction to **bounded degree** at a fixed finite set of positive times. A polynomial geometric growth requirement is a distinctly stronger constraint.

## 13. Mixed intervals and dense matrix blocks

There is a useful version of RP for infinitely many controls. On a compact positive interval of gaps suppose the heat eigenbasis is grouped into finite-dimensional mutually orthogonal subspaces \(B_p\), each contained in a single energy. Their dimensions may be unbounded. Suppose for each \(p\) at most \(D\) different \(p'\) satisfy
\[
               \Pi_{p'} M_{f_i} \Pi_p\ne0
                          \quad\text{for some letter }i .                 \tag{RM1}
\]
Here \(\Pi_p\) are the orthogonal projections to the subspaces. No sparsity inside the rectangular matrices is needed. The subspaces may simply be the entire energies.

**Theorem RM.** Under (RM1), a common stationary directed model as in RP exists for all mixed words at gaps in the interval. All probabilities of individual transitions are continuous functions of the preceding gap. The model is concentrated and of bounded degree. No assumption of pairwise commutation of its steps is made.

**Proof.** Choose the heat eigenbasis in the subspaces and keep the notation of Section 12, with \(t_*=\min S\) replaced by the positive interval minimum. The estimates, positive grid compression and lower bounds are uniform over the interval. It suffices to maintain the invariant that each endpoint vector of every node lies in a single subspace \(B_p\). The two vectors need not share that subspace. They may use arbitrary linear combinations in their respective ones. Each \(Q_j\) respects every \(B_p\), so deleting the pivot does not affect the invariant for the resulting \(f_a,g_b\).

At a recursive edge store just the first and last **letters** and the two output subspaces used for the projections of \(\tilde u,\tilde v\). There are at most \(4q^2D^2\) choices per node. In each fixed subspace the projections in question are scalar multiples of fixed vectors independent of the corresponding gap. Indeed for
\(\tilde u=Q_{j+1}(D_{s,i}^j)^* f_a\)
the variable heat acts on the pure-energy \(f_a\) before multiplication, and for \(\tilde v=Q_{j+1}D_{s',i'}^j g_b\) it acts on the projected output after multiplication. All variable factors are positive exponentials. Omit zero components and use the unit directions as child vectors. Put the norm of each actual component on the corresponding edge. Summing independently over both subspaces gives the full bilinear contraction of the child word by linearity. The same argument works in the local one-edge matrices, where the actual gap is simply evaluated.

At the top, split \(u_*,v_*\) into such components in exactly the same way, giving at most \(h^2 q^2 D^2\) top nodes. Use the centered factor \({\bf1}_{i=i'}-1/q\) for every endpoint letter, with the actual gap entering the component norm. In entrance row zero the component norm is independent of the first gap. Thus the initial row identity is preserved. The endpoint-sum cancellation applies after reassembling the components. Every component norm obeys the original norm estimate. The scalar construction uses the new fixed child bound, and all signed and stochastic coefficients vary continuously in the gap. This proves RM.

For a cyclic experiment with uniformly bounded spectral multiplicities, taking one block per energy is also necessary in the sense that (RM1) for these blocks follows from any concentrated bounded-degree model of a time set with a positive accumulation point. Indeed the [sum of block ranks theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sumrank.md) at one multiplication gives at most \(r_\lambda V(4)\) target energies from a starting space of dimension \(r_\lambda\), where \(V(4)\) counts sites in four jumps. Its proof uses the spatial condition only for this ball count. Thus at bounded multiplicity and mixed interval gaps, uniform energy degree characterizes concentrated bounded-degree placement, while polynomial spectral growth governs the additional Euclidean requirement. For arbitrary multiplicities (RM1) is a sufficient condition.
