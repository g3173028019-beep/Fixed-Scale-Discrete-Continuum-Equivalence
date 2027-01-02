# Sharp stationary counts with short jumps

This note checks [SS](stationary.md) and adds spatial placement to its leading count. The site model below realizes the **same compressed law** as SS, without an additional word error. In every dimension at least the visible rank, the sharp leading count is attainable **if and only if the jump cap tends to infinity**, however slowly, by JS and JE. Below that dimension the necessary and sufficient jump exponents agree, leaving an arbitrarily slowly diverging factor in the upper bound. JC gives a strict leading-coefficient gap on every single bounded-degree exact model. JQ quantifies the excess and gives a sharp line tradeoff. The upper construction sacrifices one-step positivity between arbitrarily distant states. It retains strict positivity on the prescribed local connections and a common mixing estimate in stationary norm.

## 1. Checks of the stationary approximation

Use the assumptions of [PC](predict.md), retaining the alphabet spanning each frequency in its finite joint Fourier support. The effective lattice rank is \(k\ge1\), the Gaussian multiplier is \(e^{-\tau Q(p)}\), and the unit cubic-action body has lattice-normalized volume \(V\). Keep the heat step \(\tau>0\) fixed. Write
\[
                 m(u)=V(u/(2\tau))^{k/3}.
\]
The following checks concern the stated precision and positivity in SS.

* The finite truncations of the sandwiched transfers \(T_i=K^{1/2}M_{f_i}K^{1/2}\) are uniformly positive **kernels** at large radii. This follows from absolute uniform Gaussian summability and the strictly positive half-kernel on a compact space, since every retained letter has positive integral. It is unnecessary to assume all pointwise likelihoods bounded below.
* At each stripping step the normalizing mass of the unstripped word is at least a fixed multiple of the suffix mass, by the same kernel bound. The backward sum over \(O_\eta(|p|)\) heat slots differs from the full action sum by the two half-slots at its ends, of order \(O_\eta(|p|^2)\). Padding short words by the summed blank really does fix the constant. Taking absolute values before discarding missing paths therefore gives (SS1) uniformly for both the full and the compressed system. At a discarded entry with a large action the two endpoint actions differ only by \(O(1+|p|^2)\) because the original multiplier has fixed finite displacement. Hence multiplication of the two normalized column estimates doubles the action in the exponent. One first works with a fixed relative action loss and then decreases it. The telescoping changes in individual positive word probabilities thus have the claimed uniform relative bounds, including when the prefix or suffix is empty.
* In the forgetting estimate, the output ratio of two unnormalized transfer images is an input ratio averaged with weights dominating a fixed positive multiple of the normalized denominator. The oscillation contracts and the range stays between the initial bounds. After one step the initial ratio bounds are uniform for probability inputs. Consequently one may use only the last \(O(R)\) letters before applying (SS2). This also gives continuous infinite-past versions by uniform convergence, in both orientations. Since \(e^\gamma-1\le2\gamma\) for sufficiently small \(\gamma\), the log conditional bound at a slightly smaller tolerance gives both finite-block divergences at most \(Ne^{-2u}\). Uniform conditional convergence gives the rate limits under either fixed law. The transport inequality (BC2) uses the reverse rate with the target as denominator. A fixed extra shift in \(u\) absorbs its constant. All these requirements hold for a **single** model at each \(u\).
* For each opposite pair of frequency cubes the real structure is \(c_p\mapsto\overline{c_{-p}}\). It exchanges the cubes and commutes with the circular multipliers. Reflected conjugate Fourier eigenvectors therefore have the same eigenvalue for each real likelihood, even when that likelihood is not even. Taking their two real orthonormal combinations preserves one rank-one term per frequency. Errors occupy only the fixed-width faces and the omitted cubes, and realification changes their number by at most a fixed factor. Both heat factors use the actual endpoints, including on a wrapped edge.
* The one-state replacement of a common square adds only a constant and two one-variable terms. Pooling by letter exactly cancels the latter, and all residual costs in the constant are absolutely summable Gaussian tails. The two-state signed-entry replacement cancels its own linear terms even when a factor is constant. To justify uniform positivity of the remaining finite-dimensional expansion, use a finite cover of the compact family of head rows, including the whole allowed interval of constant subtractions, by interiors of simplices of strictly positive functions in the same finite-dimensional span. Subtract a small common positive multiple of the sum of *all* vertices, using a Lebesgue number of the cover. Choose barycentric coordinates measurably for the shifted row and restore the common amount to every coefficient. The resulting factors are bounded above and below after normalization. The functions can leave the compressed subspace because the signed error identities and the final sum are identities of actual kernels. Positivity without this last exact equality would be insufficient for repeated words.
* For (SS5), the two identities from preservation of constants are \(\sum_z s_z u_z=1\) and \(\sum_z r_z v_z=1\). Inserting them gives both conservation laws and total mass one. The Gaussian sums of stationary masses to every fixed power in \((0,1)\) suffice for the Shannon bound; orders greater than one follow by monotonicity. If the original tuple has a positive floor, independent refreshment before and after the construction commutes with the linear compression. No floor on the likelihoods of the implementation is asserted in the zero-likelihood case.

The quantifiers in [BD and BH](bar-d.md) give the corresponding lower leading constants. An entropy-rate tolerance \(e^{-u}\) gives \(m(u/2)\), whereas the rate tolerance \(e^{-2u}\) used in SS gives \(m(u)\). Pinsker on a horizon \(N\) uses prediction exponent \(u+\frac12\log N+O(1)\) at total variation \(e^{-u}\), or \((u+\log N)/2+O(1)\) at total divergence \(e^{-u}\). The full action-body equivalents at these exponents require the long-record condition in SS. For the other regimes use the shortened body of BH, not a bound on the total variation of the infinite stationary laws. I found no error in the stated leading constants or the positive factorization of SS.

## 2. The spatial statement

For a symmetric frequency set \(\mathcal D\) containing zero let \(D=|\mathcal D|\). Suppose that for some \(R\to\infty\),
\[
      [-cR,cR]^k\cap\mathbb Z^k\ \subset\ \mathcal D
              \ \subset\ [-CR,CR]^k\cap\mathbb Z^k
 \tag{JS1}
\]
in fixed lattice coordinates. Suppose also that the number of points within distance \(l\) of the complement is \(O((1+l)R^{k-1})\) for \(l=o(R)\), as for the uniformly comparable convex bodies of SS and BH. For the full cubic body the same strip estimate follows from homogeneity and local Lipschitz continuity of the action. Let \(l\) be a large odd integer with \(l=o(R)\). Constants below may depend on the experiment, but not \(R,l\). Define the compressed transfers \(T_i'=\Pi_{\mathcal D}T_i\Pi_{\mathcal D}\).

**Theorem JS.** The exact compressed word table between constants has a stationary directed site realization of size at most
\[
                  D+C_0\left(D/l+l R^{k-1}+l^k\right)
 \tag{JS2}
\]
for fixed positive separation and jump cap in separation units
\[
                 J\le C_1 l(1+R)^{(k/n-1)_+}
                          \qquad\text{in }n\ge1\text{ coordinates}.
 \tag{JS3}
\]
If \(n\ge k\) one can improve \(l\) in (JS3) to \(l^{k/n}\). All fixed strictly positive Rényi orders of the stationary site masses have uniform entropy bounds, and the site chain has a uniform contraction in \(L^2\) on mean-zero functions after a fixed number of ticks. The construction need not be reversible. It preserves the optional positive likelihood floor in SS.

The finite Fourier table for \(R\asymp u^{1/3}\) in SS therefore achieves all its precision guarantees at \((1+o(1))m(u)\) sites whenever the allowed jump cap divided by \(u^{(k/n-1)_+/3}\) tends to infinity, however slowly. The physical minimum separation is never decreased. For the finite horizon BH use \(R\asymp\min(N,v^{1/3})\) in the corresponding regime. At the short endpoint this includes exact agreement through the requested horizon. The construction does not change the chosen truncation.

### 2.1. A finite carrier with exact returns

We need a scalar stochastic matrix \(B\) with an invariant probability \(\rho\), ordinary vertices \(x\in\{1,\ldots,M\}^k\), and a bounded number of extra vertices per lattice point in \(\{0,\ldots,M+1\}^k\). Jumps have bounded range, all ordinary sup-neighbor edges including loops have a fixed positive lower bound, and two copies of the root at 0 are joined both ways to the ordinary vertex \({\bf1}\) with a fixed positive lower bound. We need a root column \(\alpha\) and a root probability row \(\beta\) with
\[
       \rho\alpha=\beta1=1,\qquad \beta B^j\alpha=1\quad(j\ge0).
 \tag{JS4}
\]
The constants in these properties, a centered \(L^2(\rho)\) contraction \(\theta<1\), and exponential stationary tails in the lattice address must all be uniform in \(M\).

Here is a finite version of [the two-lane identity in CT](cubic-tail.md). It is useful to avoid truncating any exact return probabilities. Fix small \(\delta>0\), set \(s=1-\delta\), and let \(0<t<\delta/4\). On \(1,\ldots,M\) take \(H\) symmetric tridiagonal with diagonal \(3\epsilon\) and neighboring entries \(\epsilon\), \(5\epsilon<t/2\). It is positive definite. Put \(u=v=b e_1\) for a small constant \(b>0\) and write \(\omega\) for the spectral measure at \(v\). Form the positive measure
\[
                  d\zeta(z)=\frac{s\delta\,d\delta_\delta(z)
                                      -d\omega(z)}{z^2-t^2}.
\]
Write \(Z\) for its mass. The probability \(\zeta/Z\) has mean at least \(\delta/2\) uniformly for small \(b\), since the part from \(\omega\) has mass at most \(4b^2/(3t^2)\). Its multiplication-by-\(z\) matrix \(G\) in the orthonormal polynomial basis is tridiagonal of size at most \(M+1\), with nonnegative diagonal, positive adjacent entries and norm \(\delta\). This follows by degree orthogonality with positive leading coefficients and the nonnegative support. Take the second pair of vectors
\[
                   u'=\sqrt Z(G-tI)e_1,\qquad
                   v'=\sqrt Z(G+tI)e_1 .
\]
Both are nonnegative, supported at the first two coordinates at most, and \(v'/3\le u'\le v'\). The spectral identity gives
\[
                     u^\top H^j v+{u'}^\top G^j v'
                              =s\delta^{j+1}\qquad(j\ge0).
\]

For either lane \(D\) with its corresponding vectors \(u,v\), put \(a=(I-D)^{-1}v,\ c=(I-D)^{-1}u\). Both are strictly positive. From a lane site \(i\) go to \(j\) with probability \(D_{ij}a_j/a_i\) and to the common root with probability \(v_i/a_i\). From the root send \(u_i a_i\) to \(i\), and hold at the root with probability \(s\). The resolvent gives the lane row sums. The outgoing root probabilities sum to \(\delta\) by the last spectral identity summed over \(j\). The first returns of length \(j+2\) have probabilities \(s\delta^{j+1}\), so together with the one-step return the law is geometric with mean \(1/s\). Consequently the root mass is \(s\) and every positive-time return probability is \(s\), by the renewal equation. The invariant masses in each lane are \(s a_i c_i\) by direct substitution. Address distance is bounded by twice elapsed time since the last root, giving a uniform exponential tail by cycle occupation. First-lane neighboring entries have a fixed positive lower bound because \(a_j\ge H_{ji}a_i\); entries between the root and site 1 are also uniformly positive by the resolvent bound.

To check uniform contraction, in orthonormal counting coordinates the killed lane matrix is \(\operatorname{diag}\sqrt{c/a}\,D\,\operatorname{diag}\sqrt{a/c}\), of norm at most \(\sqrt3\,\delta\). The two off-diagonal root blocks have norm at most \(\sqrt\delta\) each by the root row sum and stationarity, or conditional Jensen in the two directions. The orthogonal projection on the root coordinate is at distance \(\sqrt\delta\) from the constant projection. Thus the norm on the centered space is at most \((1+\sqrt3)\delta+3\sqrt\delta<1\) for the initial choice of small \(\delta\).

Take the synchronous \(k\)-th product of this one-dimensional chain. Its centered norm is at most the same bound by the orthogonal decomposition into constants and centered factors. Its all-root mass and all positive-time all-root probabilities are \(p=s^k\). Split that vertex into \(o_+,o_-\), sharing incoming probabilities equally and retaining the common outgoing row. This adds only a null direction to the operator. Put \(\alpha=(2/p,0)^\top\) and \(\beta=(p/2,1-p/2)\) on these copies, zero elsewhere. This proves (JS4), including \(j=0\), and all required uniform properties. The product of the first lanes is the ordinary grid.

### 2.2. Local kernel transfers

Fix a head \(F\) of modes \(|p|_\infty\le h\), with \(h\) large but **independent** of \(l,R\). Use \(l>2(h+\max_{v\in S}|v|_\infty+1)\) odd. Tile by the lattice cubes of side \(l\) centered at \(l j\), \(j\in\mathbb Z^k\). Assign every mode outside the head to the ordinary vertex of address
\[
                       x={\bf1}+(|j_1|,\ldots,|j_k|).
\]
Take \(M\le C_2(1+R/l)\) large enough for these addresses. Write \(H_x\) for the real high subspace at \(x\), empty at all other vertices. Each is stable under the Fourier real structure. The \(H_x\) are mutually orthogonal and orthogonal to \(F\). A high-high transition of a transfer moves by at most one ordinary cell. A high-low transition can meet only the first ordinary cell \({\bf1}\). Thus all necessary scalar edges have the uniform lower bounds of section 2.1. We use the same symbols for frequency sets and the corresponding projections.

Over every carrier vertex put a copy of the Haar torus. On an ordered scalar edge \(x,y\) define the integral kernel from the destination copy to the source copy by
\[
\begin{split}
   M_{i,xy}={}& B_{xy} F T_i F
        +\alpha(x) F T_i H_y+\beta(y) H_x T_i F
        + H_x T_i H_y.
\end{split}
 \tag{JS5}
\]
These are densities with respect to destination Haar probability. All terms vanish on nonedges. On an edge the three correction terms jointly are \(o_h(1) B_{xy}\) in uniform norm, uniformly in the grid sizes: use the Gaussian Fourier entries, the fact that every corrected term touches the tail, and the constant lower bounds on the necessary edges. The head transfers have a positive common minimum for large \(h\). Hence \(c_3 B_{xy}\le M_{i,xy}\le C_3 B_{xy}\) on edges.

Summing (JS5) over letters uses the diagonal \(K\), so the low-high terms disappear and all high terms have zero integral on either side. The sum is stochastic and preserves \(\rho\) times Haar probability. The integral of the sum over both variables on one edge is \(B_{xy}\). The stationary word law equals the compressed table. Indeed the head labels are replicated over all carrier vertices and each high label occurs once. Upon expanding products of the blocks, every complete interval of \(j\) low-to-low steps between high excursions costs the scalar \(\beta B^j\alpha=1\). The two exterior low intervals give the remaining identities of (JS4). Orthogonality kills every incorrect label join. This validates the exact identity for all words, without a bound on the number of high excursions.

### 2.3. Paying once per interior frequency, not once per neighboring edge

Factor each edge family into positive terms as in SS:
\[
          M_{i,xy}=\sum_{z:\ x(z)=x,\,y(z)=y}
                       \ell_z(i)\, u_z\otimes v_z .
 \tag{JS6}
\]
The number of terms required near a vertex is \(O(1+l^k)\). To count their sum over the graph, work first on every complete noncentral cube in \(\mathcal D\). Each such cube is disjoint from the head. Replace its internal multiplication by the circular convolution of SS section 2.1, including the heat factors on the original indices. A cube and its opposite have the **same** carrier vertex, so all common rank-one terms are on that vertex's self-edge. Their number is exactly the number of retained frequencies. The periodicity that diagonalizes the multiplier is required only within each cube.

Correct all other scalar entries individually. The high portion of the central cube costs \(O(l^k)\) entries. Points of partially filled cubes cost \(O(l R^{k-1})\) entries by the boundary assumption. Cube faces and shifts across two different complete cubes contribute \(O(D/l)\). Each row or column has only boundedly many relevant entries, and taking the real form has bounded cost. The high-low terms of (JS5) occur on only the bounded number of indicated root edges. Thus the number of individual corrections is \(O(D/l+lR^{k-1}+l^k)\), including multiplicity in the finite alphabet.

Use the one-state replacement for a common square and the two-state replacement for a signed residual from SS section 2.2. Pool the constant and one-variable errors **separately on each ordered edge and letter**. The total extra constant required on any edge is \(o_h(1)B_{xy}\), for \(h\) and then the lower bound on \(l\) sufficiently large. Indeed every common square now has minimum cube radius at least \((l+1)/2\), which still absorbs all polynomial factors in \(l\) in the summed Gaussian bounds. Every individually corrected coefficient has absolute value bounded by \(C e^{-c(|p|^2+|q|^2)}\) with a high endpoint, including the wrapped entries. Apply the head-row positive simplex construction after division by \(B_{xy}>0\), then restore that coefficient. The number of required head and pooling terms per edge is uniformly bounded since all normalized head rows are in a single compact positive family. The total number of carrier edges is \(O((1+R/l)^k)\), absorbed in (JS2). These operations give positive functions satisfying
\[
            c_4\le u_z/r_z,\ v_z/s_z\le C_4,\qquad
            r_z=\int u_z,\quad s_z=\int v_z
\]
with common constants. Every step in (JS6) was an exact kernel identity. In particular the scalar term \(B_{xy} F T_i F\) has been charged only a bounded cost per edge, even though the total number of high modes per vertex increases.

### 2.4. Site law and mixing

Place one ordinary site per term of (JS6), with likelihood vector \(\ell_z\). Set
\[
 \pi_z=\rho_{x(z)}r_z s_z,\qquad
 P_{zw}={\bf1}_{y(z)=x(w)}\,\frac{s_w}{s_z}\int v_z u_w .
 \tag{JS7}
\]
The row sums follow from \(\sum_{w:x(w)=y}s_w u_w=1\) on the copy at \(y\). The column identity \(\sum_{z:y(z)=y}\rho_{x(z)}r_z v_z=\rho_y\) gives stationarity. Successive multiplication in (JS7) cancels the \(s\)-ratios and gives the contractions of (JS6) between constants. Thus the model fits exactly the compressed process. With a common floor on the original alphabet, one may first remove a fixed small uniform refresh as in SS, restoring it after (JS7).

Let \(P^0_{zw}={\bf1}_{y(z)=x(w)}r_ws_w\). This is stochastic and has the same stationary probability, since the total \(r_ws_w\) on an ordered edge is \(B_{xy}\). It factors into the projection to the arrival vertex and conditional averaging over the next edge. In particular
\[
      \left\|(P^0)^2|_{{\bf1}^\perp}\right\|_{L^2(\pi)}
                               \le \left\|B|_{{\bf1}^\perp}\right\|
                               \le\theta<1 .
\]
Indeed the two outer conditional maps preserve probabilities and contract \(L^2\), and the middle matrix is \(B\). By uniform factor bounds \(P\ge c_5 P^0\) entrywise for \(0<c_5<1\). Consequently \(P^2\ge c_5^2(P^0)^2\), and the normalized remainder is stationary stochastic. This gives the uniform centered two-step bound \(1-c_5^2(1-\theta)<1\). It implies uniform exponential decorrelation in stationarity. It does not assert uniform total variation mixing from every possible initial site.

For \(0<\alpha<1\) the boundedly many head and pooled terms per edge contribute \(O_\alpha(1)\) to \(\sum\pi_z^\alpha\) by the carrier's exponential tail, bounded-degree graph and bounded number of vertices per address. All other terms contribute \(O_\alpha(1)\) by their common Gaussian estimates as in SS. Hence all the entropy bounds survive.

### 2.5. Placing the sites

Assign each term to its source carrier address. Every coarse address has \(O(l^k)\) terms and all transitions move only a bounded number of coarse cells. For \(n\ge k\) place the coarse grid in the first \(k\) dimensions and enlarge each cell to a side \(O(l^{k/n})\) integer cube in \(n\) dimensions. For \(n<k\) keep the first \(n\) address coordinates and absorb each of the other \(k-n\) coordinates into slots of that cell. Its required capacity is \(O(l^k(1+R/l)^{k-n})\), so side \(O(l R^{k/n-1})\) suffices. Distinct integer slots have unit separation and all allowed displacements cost at most a constant times the chosen side, even across neighbor cells. A common final scaling gives the prescribed separation. This proves JS.

## 3. A matching jump exponent below the visible dimension

**Theorem JL.** Consider the log prediction, mismatch and two relative entropy rate targets of SS, with their respective tolerances \(e^{-u},e^{-u},e^{-2u}\), and put \(R=u^{1/3}\). Or take the finite block total variation or total divergence criteria of BH with \(R=\min(N,v^{1/3})\) as in section 1. Assume \(R\to\infty\) in the corresponding regime. Any stationary \(m\)-site placement of jump cap \(J\) in separation units satisfies
\[
                m(1+JR)^n\ge c R^{2k}.
 \tag{JL1}
\]
In particular if \(m=O(R^k)\) and \(n<k\), then \(J\gtrsim R^{k/n-1}\). For exact agreement through \(N\) ticks take \(R=N\). The constants may depend on the fixed experiment. This is a directed bound. It uses neither detailed balance nor any lower bound on the site masses.

**Proof.** At one positive tick the [torus selectors AC section 4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) give \(D_r\ge c r^k\) pairs of lists \(T_i,W_j\) of lengths at most \(C r\) satisfying \(T_i W_j1=\delta_{ij}1\) on the continuum. Use the measured shifts to express lattice displacements and use the positive definite Gaussian interpolation at the differences. The absolute coefficients, including expansion in the actual likelihood alphabet, are bounded in sum by \(\exp(Cr^3)\). One may take fixed half lengths throughout. In the torus construction pad a path from zero by blanks before taking the shifts, and pad the Gaussian loops to a common length; alternatively pad the two outer ends because the selector output is a constant. Blanks ensure positive gaps and an initial blank can be inserted.

Use two alternating pairs. For row \((i,h)\) and column \((j,l)\) the list is
\[
                            T_i W_j K T_l W_h .
\]
On the target this is the \(D_r^2\)-square identity after **any** past record, by the pointwise identities. On a hidden approximant its conditional matrix factors through two cut sites. The first has at most \(m\) values and the second within \(C r\) jumps has at most \(C'(1+Jr)^n\) values by packing. The three factors involve row labels, column labels and row labels respectively. Conditionalization at the initial time only changes the first row measure. If \(m C'(1+Jr)^n<D_r^2\), the resulting matrix has deficient rank after every positive approximant prefix. Comparison in operator norm therefore gives a conditional block total variation gap
\[
                  \Delta_r\ge \exp(-C_4 r^3)
 \tag{JL2}
\]
on a block of length at most \(C_5 r\). The \(D_r^2\) factor in the passage from entrywise error to operator norm is absorbed in \(C_4\).

Choose \(r=\lfloor aR\rfloor\) with fixed \(a>0\) small. For mismatch distance the block total variation is at most \(C_5 r e^{-u}\) by a union bound under a stationary joining. Uniform log conditional accuracy gives the same order by the probability chain rule. Both contradict (JL2). For either information rate, repeating disjoint blocks and applying [BD sections 2–3](bar-d.md) gives a lower rate at least \(c\Delta_r^2/r\), also contradictory for small \(a\).

For the finite horizon take at least \(cN/r\) disjoint blocks by decreasing \(a\). The BD binary test gives total divergence in both directions at least \(cN\Delta_r^2/r\), and total variation at least \(c\min(1,\Delta_r\sqrt{N/r})\), tending to one if the second argument diverges by the affinity estimate. In the total variation case
\[
          \log\!\left(e^u\Delta_r\sqrt{N/r}\right)
                      \ge v-C_4 a^3 R^3-\tfrac12\log r\to\infty.
\]
For divergence use \(2v=u+\log N\) in the squared bound. This rules out a rank deficit, including any fixed variation threshold in \((0,1)\). In the exact case just one block with \(r\) proportional to \(N\) is enough. This proves JL. In particular two pairs suffice here because the allowed total count is of order \(R^k\); taking a logarithmically growing number of pairs would introduce an unnecessary logarithmic loss.

Combining JS and JL, a bounded constant-factor excess in the number of states permits jump order
\[
                        (1+R)^{(k/n-1)_+}.
\]
Indeed fix \(l\) large and then let \(R\to\infty\) in (JS2). The same order is necessary for \(n<k\); for \(n\ge k\) a cap smaller than one allows no motion. At the exact leading count the bounds above leave an arbitrarily slowly divergent factor as the only difference in jump order. Section 4 gives a simultaneous restriction if worst-start mixing is prescribed.

## 4. Exact order of the optimal worst-start mixing time at these short jumps

Here time is counted in observation ticks of the fitted chain. Write \(t_{\rm mix}\) for the first time at which the maximum total variation distance to stationarity over individual starts is at most \(1/4\). This is a different condition from stationary \(L^2\) mixing.

**Theorem JM.** In JS the construction can simultaneously achieve
\[
       t_{\rm mix}\asymp
       \begin{cases}
             R/l,&n\le k,\\
             (R/l)^{k/n},&n>k.
       \end{cases}
 \tag{JM1}
\]
In both cases this is the smallest possible order for the stated jump caps and the leading site count. More generally every model mixing from all starts satisfies
\[
                             J t_{\rm mix}\ \gtrsim\ m^{1/n}
 \tag{JM2}
\]
for large site number \(m\). In particular requiring the one-step comparison \(P_{zw}\ge c\pi_w\) of the original SS factorization, or even a uniformly bounded worst-start mixing time, forces jump order at least \(R^{k/n}\) at the leading count. That order is attained simply by putting all the sites of SS in a cube of the necessary size.

For the converse, packing gives two sites at distance at least \(c m^{1/n}\) in separation units. Their \(t\)-step laws have disjoint supports if \(2Jt\) is smaller than that distance. They cannot then both be within \(1/4\) of stationarity, proving (JM2).

### 4.1. A uniform lower bound for the smallest carrier mass

For the finite carrier of section 2.1 we claim
\[
                           \min_x \rho_x\ge e^{-C M}.
 \tag{JM3}
\]
The first-lane resolvent vector at position \(i\) is at least \(b\epsilon^{i-1}\) by the direct path. For the second lane let \(\chi=\zeta/Z\) and write \(m_j(\chi)\) for the least \(L^2(\chi)\) norm of a monic polynomial of degree \(j\). In its Jacobi basis \(m_j\) equals the product of the first \(j\) upper off-diagonal entries, by comparing leading coefficients in the three-term recurrence. The vector \(e_1\) is cyclic for the original tridiagonal \(H\), since powers add a last nonzero coordinate successively. Thus \(\omega\) has exactly \(M\) distinct atoms and \(m_j(\omega)=b\epsilon^j\) for \(0\le j<M\). The comparison \(\chi\ge c\omega\) yields \(m_j(\chi)\ge c' b\epsilon^j\) for these \(j\).

For the top degree \(M\), recall the identity for a measure on exactly \(m+1\) distinct points \(z_j\) with positive weights \(w_j\),
\[
             m_m^2=\left(\sum_j
              \frac{1}{w_j\prod_{h\ne j}(z_j-z_h)^2}\right)^{-1}.
\]
Indeed the leading coefficient is the linear functional on values given by Lagrange interpolation. The least norm with that coefficient one is the reciprocal of its dual norm. Passing from \(\omega\) to \(\chi\) adds one point \(\delta\) separated from the old ones by at least \(\delta/2\). Its weight is bounded below uniformly. The old terms in the sum for \(m_M(\chi)^{-2}\) are therefore bounded by \(C m_{M-1}(\omega)^{-2}\), and the new term by \(C(2/\delta)^{2M}\). Hence \(m_M(\chi)\ge e^{-C'M}\). Both entrance vectors of the second lane have first entry bounded below since the mean of \(\chi\) is at least \(\delta/2\). The direct paths from the first coordinate give lower bounds \(c m_{i-1}(\chi)\) on both resolvent vectors at \(i\). Their product proves (JM3), preserved with modified constants by the fixed tensor product and split.

### 4.2. Site mixing

After one step from \(z\), (JS7) bounds the density relative to \(\pi\) by \(C/\rho_{y(z)}\). In particular the very small masses of the individual Gaussian correction terms never enter the mixing bound. By (JM3) the initial density after that step has \(L^2\) norm at most \(e^{C M}\). Apply the uniform contraction for the adjoint of \(P^2\) from section 2.4. This gives \(t_{\rm mix}\le C(1+M)\), with a further \(O(\log(1/\eta))\) ticks sufficient for total variation \(\eta\in(0,1/4)\).

For \(n\le k\) we already have \(M=O(1+R/l)\) and (JM2) matches this. When \(n>k\), use the geometric [placement lemma O20](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-tick.md) before choosing the carrier. It assigns the coarse \(k\)-dimensional addresses to the nonnegative \(n\)-grid, with bounded multiplicity and bounded displacement on neighbors, in radius \(O((1+R/l)^{k/n})\). Translate by the all-ones vector to use only strictly positive coordinates. The first ordinary cell is at bounded distance from the all-root point. Group any colliding cells, keeping all their mode labels. Use the section 2.1 carrier in \(n\) dimensions with \(M=O((1+R/l)^{k/n})\), raising it to a fixed power so every needed neighbor and root connection has a uniform positive lower bound. This is possible along ordinary paths with uniformly positive holding, and the powers preserve (JS4), (JM3), and the centered contraction. The number of coarse carrier addresses remains \(O((1+R/l)^k)\). Grouping the previously distinct cells only changes the uniform constants in the term counts, since the periodic substitutions are still done separately in the original Fourier cubes. Use enlarged cells of side \(O(l^{k/n})\) for the final terms. This proves (JM1) and finishes JM.

## 5. A fixed jump cap is impossible at the leading count

The two-pair bound (JL1) does not exclude constant jumps when \(n\ge k\). The following obstruction does. It uses the sparsity of a **single** hidden transition, and works without imposing normality or any relation between the hidden site likelihoods and the torus points.

**Theorem JE.** Let a sequence of ordinary stationary finite site models attain one of the SS accuracies with \(m=(1+o(1))m(u)\). The number of positive directed edges divided by \(m\) tends to infinity. In particular the mean out-degree under uniform counting on the sites must diverge, even if stationary mass is concentrated on very few sites. The same assertion holds at the leading horizon count of BH for block total variation or either total relative entropy as \(N\to\infty\). It holds also for exact agreement up to \(N\) ticks at the leading count \((1+o(1))(N/2)^k\operatorname{vol}_\Lambda C\). No geometric assumption is used in the degree conclusion.

Consequently in every \(n\ge k\) the precise criterion on a prescribed jump cap for achieving the leading stationary site equivalent is
\[
                               J(u)\longrightarrow\infty.
 \tag{JE1}
\]
The sufficiency includes arbitrarily slow divergence by JS. This concerns the sharp leading constant. A fixed cap still attains the right order of magnitude, and any prescribed strictly positive relative excess can be met by a sufficiently large fixed cap.

### 5.1. The two half-record maps

Take first a log prediction or mismatch target with precision exponent \(u\). Fix a small \(0<\eta<1/4\). Use finite sets of frequencies
\[
 \mathcal D=\{p:2\tau A_*(p)\le(1-\eta)u\},\qquad
 \mathcal D_0=\{p:2\tau A_*(p)\le(1-2\eta)u\},
 \tag{JE2}
\]
where \(A_*\) is the exact discrete action in [BD section 2](bar-d.md). Write \(d=|\mathcal D|,\ d_0=|\mathcal D_0|\). These are asymptotic to \((1-\eta)^{k/3}m(u)\) and \((1-2\eta)^{k/3}m(u)\). Every fixed bounded displacement from the smaller set stays in the larger one eventually, by \(A_*(p)=A(p)+o(|p|^3)\) and the action continuity estimate. All the paths in BD used for this set have length at most \(h=O(u^{1/3})\).

Fix a nonzero measured frequency \(a\) and the corresponding complex linear combination of the alphabet for \(e_a\). On the hidden model write \(D\) for multiplication by that same linear combination of site likelihoods, \(\bar D\) for its conjugate, and \(P\) for the transition. No condition such as \(|D|=1\) is imposed. We use \(U:\mathbb C^{d}\to\mathbb C^m\) and \(V_0:\mathbb C^m\to\mathbb C^{d}\) given by testing the two halves on opposite sides of one cut site. With the stationary start, use the normalized strict future columns of the character paths for \(U\), and the reversed, conjugated past tests, including the initial distribution and the last transition to the cut, for \(V_0\). Each side has had the factor \(e^{\tau A_*(p)}\) inserted to give exactly \(e_p\) or its dual on the reference. Both the future and the past omit the cut site's mark. Thus
\[
        V_0 U,\qquad V_0 D U,\qquad V_0\bar D U,\qquad V_0 P U
 \tag{JE3}
\]
are matrices of legitimate measured statistics. The last one inserts an additional transition at the center. In all computations one may pad unused ticks at the right of a common tested block. The reference matrices are \(I,S_+,S_-,K_0\), where \(S_\pm\) are the restricted shifts by \(\pm a\) and \(K_0\) is diagonal with entries \(e^{-\tau Q(p)}\).

Each statistic uses \(O(u^{1/3})\) ticks and has entrywise cost at most \(\exp((1-\eta)u+O(u^{1/3}))\). By the block total variation bound \(O(u^{1/3})e^{-u}\), all four matrices are therefore within \(e^{-c_\eta u}\) in operator norm of their references. In particular \(V=(V_0 U)^{-1}V_0\) exists at large \(u\), \(VU=I\), and the three compressed matrices
\[
                V D U,\quad V\bar D U,\quad V P U
 \tag{JE4}
\]
approximate \(S_+,S_-,K_0\) with the same order. In the next argument only columns of (JE4) in the interior, including finitely many fixed shifts of \(\mathcal D_0\), need this approximation. We will allow the reference matrices to be conjugated by the same positive diagonal similarity with neighboring ratios at most \(\exp(o(u))\); the stationary calculation here needs no similarity.

### 5.2. Edge rank versus an invertible Gaussian matrix

Let \(s\ge2\) be any fixed integer. Assemble the \(s\)-by-\(s\) block matrix
\[
                \mathcal M_{ij}=V D^{i+j}P\bar D^{i+j}U,
                          \qquad 0\le i,j<s .
 \tag{JE5}
\]
These are auxiliary algebraic expressions **inside the fitted model**. They are not observations at zero gaps. Only (JE3) supplied the measured input. Each positive transition \(x\to y\) contributes one rank-one term to the entire matrix. Its entries at \((i,p),(j,q)\) are
\[
          V_{px}(D_x\overline{D_y})^i
                      \ P_{xy}\ (D_x\overline{D_y})^j U_{yq}.
\]
Thus \(\operatorname{rank}\mathcal M\le e(P)\), the number of positive directed edges including holds.

The error in replacing (JE5) by the products of compressed matrices is **low rank**, even if the uncompressed maps have enormous norms. Write \(A=VDU,\ B=V\bar D U,\ C=VPU,\ E=UV\). Then \(E\) is idempotent of rank \(d\), and
\[
      V D^l-A^l V=\sum_{j=0}^{l-1} A^j V D(I-E)D^{l-1-j}.
\]
For \(l<2s\) the column spaces of these differences are all in one space of dimension at most \(2s(m-d)\). Likewise all row spaces of \(\bar D^l U-U B^l\) are in a common space of dimension at most \(2s(m-d)\). Replacing first the left and then the right factors in the entire matrix costs at most \(4s^2(m-d)\) in rank: there are \(s\) block rows for the first error and \(s\) block columns for the second. Therefore
\[
        \operatorname{rank}\left[A^{i+j} C B^{i+j}\right]_{0\le i,j<s}
                         \le e(P)+4s^2(m-d).
 \tag{JE6}
\]

Restrict the last block matrix to \(\mathcal D_0\) on both sides of every block. For the reference, all intermediate shifts are in the interior, and the two shifts undo each other. Any common diagonal similarity cancels. The resulting matrix splits by \(p\in\mathcal D_0\) into the scalar blocks
\[
                    \left[e^{-\tau Q(p-(i+j)a)}\right]_{0\le i,j<s}.
 \tag{JE7}
\]
After taking out positive row and column factors, the remaining matrix has entries \(e^{-2\tau Q(a)ij}\), an invertible Vandermonde matrix since \(a\ne0\). The least singular value of (JE7) is at least \(\exp[-C_s(1+u^{2/3})]\), by bounding the inverses of the extracted factors. The errors from (JE4), at fixed \(s\), are exponentially smaller in \(u\). Thus (JE6) gives
\[
                     s d_0\le e(P)+4s^2(m-d).
 \tag{JE8}
\]
Divide by \(m(u)\), first let \(u\to\infty\) and then \(\eta\downarrow0\). At the sharp count the lower limit of \(e(P)/m\) is at least \(s\), for every fixed \(s\). More quantitatively, for models with \(e(P)\le B_* m\) with fixed \(B_*\ge1\),
\[
             \liminf\frac{m}{m(u)}
                      \ge\sup_{s\in\mathbb N,\ s>B_*}
                             \frac{s+4s^2}{B_*+4s^2}
                      \ \ge\ 1+\frac{c}{B_*}.
 \tag{JE9}
\]
The last estimate uses \(s=\lceil2B_*\rceil\). A fixed jump cap gives a fixed degree bound by packing. This proves necessity in (JE1) for the first two criteria. No inverse or small least singular value of \(U\) or \(V\) was used.

### 5.3. Conditional blocks at low divergence rate or on long horizons

For rates, even a small forward relative entropy rate need not imply small stationary block total variation. Use instead a **single common positive prefix with a good conditional block**. Let \(v=u\) for the SS rate tolerance \(e^{-2u}\), \(v=u+\frac12\log N\) for horizon variation \(e^{-u}\), and \(v=(u+\log N)/2\) for horizon divergence \(e^{-u}\). In the horizon cases of this section assume \(N/v^{1/3}\to\infty\). Fix \(\eta>0\) as in section 5.1. In (JE2) replace \(u\) by \(v\), and take the two unnormalized shortest-path tests of BD with \(h=O(v^{1/3})\), prepending \(b=\lceil C v^{1/3}\rceil\) unmeasured ticks. The whole block uses \(b+2h+2\) ticks, reserving the extra transition if needed.

There exists a common positive prefix for which the next conditional block laws are within \(e^{-(1-\eta/3)v}\) in total variation. Otherwise the BD binary tests give a lower relative entropy rate at least \(c e^{-2(1-\eta/3)v}/(b+2h+2)\), contradicting the rate target. On a horizon use \(\gtrsim N/v^{1/3}\) blocks. In the squared lower bound the gain over the divergence threshold, or over the square of the variation threshold, tends to infinity as \(e^{2\eta v/3}/O(v^{1/3})\). The affinity bound handles a fixed variation threshold less than one. This argument requires only one selected prefix, possibly a different one for each fitted model and accuracy.

Use the conditional hidden past row \(V_0\) at this prefix, with no normalization of the past statistics. Multiply the raw future column indexed by \(q\) by \(e^{2\tau A_*(q)}\). On the reference \(V_0 U\) in (JE3) becomes the near-identity matrix of (BD2)–(BD4). For clarity its entry at \(p,q\) is
\[
          C_{pq}=\overline{\widehat g(q-p)}
                   \exp\left(\tau A_*(q)-
                          \tau\sum_{j=1}^h Q(v_{p,j}+q-p)\right),
\]
where \(g\) is the initial smoothed density and \(v_{p,j}\) the shortest-path positions. This formula and the appended-path inequality (BD3) give \(|C_{pq}|\le e^{-\tau b Q(q-p)/2}\) for \(p\ne q\), choosing the buffer constant large. The same bound applies with \(q\) replaced by \(q\pm a\), including just outside the set, since the appended-path argument needs no reference column at that new index. Thus \(\|C-I\|=o(1)\). In a shifted test \(V_0 D U\) the \(q\)-th column on the continuum is
\[
                C_{\cdot,q+a}\,e^{\tau(A_*(q)-A_*(q+a))}.
\]
The ratio is at most \(e^{O(v^{2/3})}\) by appending the reverse unit test shift, and likewise for the other orientation. In this sentence a unit test shift means the single measured increment \(a\in S\). These estimates give norm \(e^{o(v)}\) even on boundary columns. For the extra transition the reference matrix is \(C K_0\).

The conditional approximation of the four test matrices is within \(e^{-c_\eta v}\), since the raw cost after the one-sided normalization is at most \(\exp((1-\eta)v+O(v^{1/3}))\) per entry. In particular the actual \(V_0 U\) is invertible with bounded inverse. After normalization on the left as in (JE4), the reference shifts on interior columns are the same diagonal similarities of \(S_+,S_-\), with weights \(e^{\tau A_*(q)}\); their full norms on all columns are \(e^{o(v)}\). Hence on \(\mathcal D_0\) the comparison of any fixed products used in (JE6) remains within \(e^{-c'_\eta v}\) by telescoping, since the reference intermediate columns stay in the interior. The heat diagonal commutes with the similarity and the two shifts cancel it exactly at the end. This restores (JE7)–(JE9) with \(v\) in place of \(u\).

### 5.4. Short and intermediate horizons

In the remaining regime \(N=O(v^{1/3})\) take
\[
       \mathcal D=(1-\eta){\cal B}(N,v)\cap\Lambda,\qquad
       \mathcal D_0=(1-2\eta){\cal B}(N,v)\cap\Lambda
\]
with the body from BH. These have the respective count equivalents \((1-\eta)^k B(N,v)\) and \((1-2\eta)^k B(N,v)\), and fixed displacements from the second stay inside the first. The scaling and rounding in BH section 11.2 leave enough space for **two** central ticks, since a path of duration \((1-\eta)N/2\) is repaired at bounded additional cost in length. Take \(h=\lfloor(N-2)/2\rfloor\). There is no prefix. Divide each half test by its exact path coefficient. The product of their costs is bounded by \(\exp((1-\eta)^3v+O(N^2))\), against total variation error at most \(e^{-v+O(\log N)}\), using Pinsker in the divergence case. Thus (JE4) has exponentially small error and no diagonal similarity is needed. The least singular value in (JE7) is now bounded below by \(e^{-O_s(N^2)}\). This proves the same degree lower bound, with denominator \(B(N,v)\) in (JE9).

For exact fit simply shrink the body \((N/2)C\) in the same way and use the rounded paths with no probability error. All matrices used for the rank comparison are then exact on the indicated interiors regardless of their conditioning. Every sequence of horizons has a subsequence in one of the two regimes just proved. This completes JE.

## 6. A strict leading-coefficient gap for the stationary mass of a single exact model

**Theorem JC.** Let a countable stationary model realize the trigonometric table exactly. For each \(u\) take any finite set of sites \(F_u\) of stationary mass at least \(1-e^{-u}\). Let \(e(F_u)\) count the positive directed edges with both ends in \(F_u\). If \(|F_u|=(1+o(1))m(u)\) on any sequence tending to infinity then
\[
                           e(F_u)/|F_u|\to\infty
\]
on that sequence. In particular if the out-degree has a fixed bound \(B_*\), then
\[
            \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{m(u)}
                \ \ge\ \sup_{s>B_*}\frac{s+4s^2}{B_*+4s^2}
                \ \ge\ 1+c/B_* ,
 \tag{JC1}
\]
with the supremum over integers. Thus the spatial concentration exponent of [CT](cubic-tail.md) is sharp, but the leading constant of the one-cut lower bound PC7 is unattainable on any single bounded-degree graph. This applies to every separated bounded-jump Euclidean model in every fixed dimension.

Indeed repeat section 5.1 with the exact law and restrict each past row and future column to \(F_u\), taking the principal submatrices of \(D,\bar D,P\). The calculation of each of the first three matrices in (JE3) loses only paths whose central site falls outside \(F_u\). The fourth loses paths at either of two consecutive central sites. The probability of each removed event is at most \(2e^{-u}\) by stationarity. With the stated cost of the tests the resulting perturbation is still \(e^{-c_\eta u}\). The comparison does not condition the rest of the trajectory on staying in \(F_u\), nor is the restricted transition required to be stochastic. The edge argument now gives (JE8) with \(m=|F_u|\) and \(e(P)=e(F_u)\), proving JC.

The same proof works for the finite stationary SS approximations at mismatch or log-prediction tolerance \(e^{-u}\) when one counts only sites carrying stationary mass \(1-e^{-u}\) of the approximant. It is the *internal* mean degree on those sites that must diverge. Adding many edges to a negligible component alone cannot remove this restriction.

## 7. Quantitative excess above the leading count

For the basic SS accuracies one can quantify JE in a range of growing degrees. Put \(R=u^{1/3}\) in this section. Constants can absorb powers of the fixed \(\tau\). No assumptions on arithmetic alignment of the quadratic form with the measured frequencies are needed.

**Theorem JQ.** If \(e(P)/m\le B\), \(B\ge1\), then at the SS accuracies
\[
                  \frac{m}{m(u)}\ge 1+\frac{c}{B}
                                             -\frac{C B^{1/k}}{R}.
 \tag{JQ1}
\]
The same bound holds in JC with \(m=|F_u|\) and \(B\ge e(F_u)/|F_u|\). In particular a site count \(m\le m(u)(1+O(1/R))\) forces \(B\gtrsim R^{k/(k+1)}\). For a separated placement the corresponding jump bound is \(J\gtrsim R^{k/(n(k+1))}\), in addition to JL.

### 7.1. Uniform costs and tests

First one has
\[
                   |A_*(p)-A(p)|\le C(1+|p|^2).
 \tag{JQ2}
\]
For the lower estimate use the length \(O(1+|p|)\) bound for a minimizing lattice path from BD section 2 and linear interpolation. For the upper estimate a continuous minimizer of duration \(O(|p|)\) exists by BH section 11.5. Explicitly rescale minimizing paths to lattice points near \(j p\) by \(1/j\), use the length bound and pad at zero to one common duration. Their costs tend to \(A(p)\) by the coarse asymptotic (BD1) and interpolation. Compactness gives the continuous path. Round it with bounded discrepancy as in BH section 11.1 and repair the endpoint in bounded length. On bounded-speed paths of that duration the change in cost is \(O(1+|p|^2)\). This proves (JQ2) without requiring an error rate in the initial use of (BD1).

Choose \(k\) linearly independent measured frequencies \(a_1,\ldots,a_k\). Use an integer \(l\ge2\) with \(l/R\) small enough, and put \(S_l=l^k\). In (JE2) replace the outer bound by \(u-C_6 l R^2\) and the inner bound by \(u-2C_6 l R^2\), with a fixed sufficiently large \(C_6\). Then
\[
             d,\ d_0 \ \ge\ m(u)(1-C_7 l/R).
 \tag{JQ3}
\]
Indeed (JQ2) introduces a further \(O(R^2)\) loss, as does rounding a point to a lattice cube by the continuity estimate for \(A\). Homogeneity gives (JQ3). The inner set has room for all paths of at most \(4kl\) measured shifts, by appending these shifts and bounding each cost by \(O(R^2)\).

The normalized test matrices for the measured shifts and the heat have error at most \(\exp(-c C_6 l R^2)\). For mismatch or log predictions this follows directly from section 5.1. For rates take the block of section 5.3 with \(b,h=O(R)\), and select a positive prefix with next-block total variation error at most \(e^{-u+C_6 l R^2/3}\), possible by the same binary test. The inverse at that prefix is uniformly bounded after the one-sided rescaling, since the buffer is chosen for the larger set at action \(u\). The full norms of the reference shifted matrices, including the boundary columns, are at most \(e^{C_8 R^2}\) as there. These cost constants are independent of \(l,C_6\) under the size restriction. Telescoping up to \(4kl+1\) factors gives the required exponentially small comparison on the whole inner set by taking \(C_6\) sufficiently large first. This also applies to JC by the one-cut truncation argument.

### 7.2. A multi-index edge matrix

For \(\nu\in\mathbb N_0^k\) let \(D^\nu\) be the ordered product of the hidden diagonal frequency marks to powers \(\nu_j\), and define \(\bar D^\nu\) likewise. Use (JE5) with \(i,j\in\{0,\ldots,l-1\}^k\). It still costs at most one rank per positive edge since the hidden factors are diagonal. Replace its two powers by products of the individually compressed generators in fixed coordinate order. The rank cost is at most
\[
                          C_k S_l^2(m-d).
 \tag{JQ4}
\]
Indeed the telescoping on the left has error range in the span of the images of \(V D_j(I-UV)\) under compressed prefix products. There are at most \(k(2l)^k\) choices, counting the last letter and the coordinate counts of the prefix, since every prefix is in fixed order. Every image has rank at most \(m-d\). Use suffix products for the row spaces on the right, then sum over the \(S_l\) block rows and block columns. No commutation of the compressed generators is required.

On the reference write \(v_i=\sum_h i_h a_h\). The blocks indexed by frequency \(p\) are now
\[
                        [e^{-\tau Q(p-v_i-v_j)}]_{i,j}.
\]
Reverse each column index coordinate by \(j\mapsto (l-1){\bf1}-j\). The resulting matrix is \(e^{-\tau Q(p-v_*)}\) times a diagonal similarity of the Gaussian matrix \([e^{-\tau Q(v_i-v_j)}]\), with \(v_*=(l-1)\sum_h a_h\). This follows by expanding the quadratic. The Gaussian matrix has a uniform strictly positive lower eigenvalue: integrate the squared character polynomial against the positive torus heat kernel with multiplier \(e^{-\tau Q}\), using distinctness of the \(v_i\). The diagonal similarity and scalar factor thus cost at most \(e^{C_9(R+l)^2}\) in inverse norm. This is covered by the preceding error margin, including the polynomial sizes of the blocks.

It follows that \(S_l d_0\le Bm+C_k S_l^2(m-d)\). Choose \(l=\lceil (2B)^{1/k}\rceil\) so that \(2B\le S_l\le C_k'B\). Inserting (JQ3) proves (JQ1) whenever \(l/R\) is small enough. Otherwise enlarge its last constant so the inequality is trivial. This proves JQ.

### 7.3. A quantitative upper bound and a sharp line tradeoff

The same precision targets have upper counts
\[
   m\le m(u)\left(1+C\left(\frac1l+\frac{\log(2+l)}R\right)\right)
 \tag{JQ5}
\]
at the jumps of JS, for large \(l\le cR\). When \(k=1\) the logarithm can be dropped.

First the action choice in SS needs only a fixed \(O(R^2)\) enlargement in the exponent. Here is a uniform sharpening of the backwards-path argument. Start a lattice path \(p_0=p,p_1,\ldots\) with increments in \(S\). If
\[
                   \sum_{j=0}^{L-1}Q(p_j)< A_*(p),
\]
then after each intermediate point \(p_i\), the remaining sum starting there is strictly below \(A_*(p_i)\). Otherwise reverse the preceding portion and prepend an optimal path to \(p_i\). In particular the path cannot hit zero before its last term. Its maximal radius before that term is \(O(1+|p|)\), since reaching radius \(M>2|p|\) requires order \(M\) preceding terms of radius at least \(M/2\), against the cubic upper bound. After the first visit to a nonzero dyadic shell of radius \(r\), the remaining sum is at most \(Cr^3\); hence the number of visits to the shell is \(O(r)\). Summing gives \(L\le C(1+|p|)\). Thus a larger fixed multiple of this length always costs at least the full discrete action. Changing to the symmetric half-step convention costs \(O(1+|p|^2)\) at the two ends. With the per-step normalization constants this gives the uniform improvement of (SS1)
\[
                  |\widehat a_w(p)|\le
                      \exp(-\tau A(p)+C(1+|p|^2))
\]
by (JQ2). In the deleted-entry argument of SS, the two endpoints of a deleted edge have actions differing by \(O(1+|p|^2)\). Group the larger action into unit shells using the cubic lower bound and polynomial lattice volume. Consequently choosing \(2\tau A(p)\le u+C_{10}R^2\) with a sufficiently large constant yields all SS accuracies after absorbing the \(O(u)\) forgetting horizon. Its cardinality is \(m(u)(1+O(1/R))\) by the same lattice-cube argument as in (JQ3).

To implement this body use \(l\) a power of three, changing it by at most a fixed factor. Keep the same coarse vertices. Subdivide an incomplete Fourier cube into \(3^k\) daughter cubes, and likewise subdivide any cube whose minimum radius is too small for the common-square estimate, for example less than its side or at most the fixed head radius. Retain whole admissible cubes at their current sizes. Recurse down to a fixed side, treating any leftover modes individually. Use reflected subdivisions on opposite cubes. The ambient edge support in (JS5) has not changed. A retained smaller cube stays entirely within its original coarse cell, so its common terms still use the same self-edge.

At side \(b<l\) the parents requiring subdivision meet a boundary strip of thickness \(O(b)\) or a central region of radius \(O(b+h)\). Thus the number of sites in their daughters is \(O(bR^{k-1}+b^k)\), with constants incorporating the fixed bottom threshold. The face cost at this scale is \(O(R^{k-1}+b^{k-1})\), and the bottom individual terms cost \(O(R^{k-1})\). The initial full cubes cost \(O(D/l)\) in faces. Summing gives (JQ5). Gaussian summability survives the variable sizes, since the side of each common cube is bounded by its minimum radius and each frequency belongs to at most one such cube. In dimension one the body is an interval. Subdivide the central portion only if needed for the Gaussian bound, as detailed next.

For \(k=1\) one can in fact take a **single** periodic interval of arbitrarily large size on each side of the fixed head within each original coarse cell, even for intervals beginning at a bounded radius beyond the head. If an interval has \(t\) frequencies, the individual periodic Fourier vectors have coefficients of magnitude \(t^{-1/2}\). After the heat factors and realification, their sup norms are at most
\[
                   C t^{-1/2}\sum_{p\text{ in the pair}}e^{-c p^2}.
\]
Thus the sum of the squares of the needed constants \(a_z\) still has a uniformly small head tail. There are only \(O(1+R/l)\) interval faces and fixed short leftovers. This proves the count without the logarithm. This last choice can increase the Rényi entropies of the sites: in (JQ5) without the logarithm we only claim the count, placement and precision assertions. The original SS and JS entropy conclusion stands unchanged.

In particular for a visible circle placed on a line, the mean degree is bounded by \(1+2J\). When \(J\to\infty\) and \(J=o(\sqrt R)\), (JQ1) and (JQ5) yield the two-sided estimate
\[
        \min_{\text{jump ratio}\le J}\frac{m}{m(u)}-1
                             \ \asymp\ \frac1J .
 \tag{JQ6}
\]
Indeed choose \(l\) a sufficiently small fixed multiple of \(J\) in the upper bound. In this range even the logarithmic version of (JQ5) is adequate, so the upper examples may retain the uniform entropy bounds. This quantifies the strictly positive cost of a fixed cap as it is relaxed.
