# Which coordinate changes preserve the ordinary tail?

For the critical scalar, [DT](density.md) shows that ordinary high-density tails recover the singular forecast probability. A continuous Jacobian preserves that limit. We determine the exact obstruction for bounded rough Jacobians, and sharpen both sides for differentiable changes on the line.

The results separate three operations. A pointwise linear approximation to the coordinate map fixes the **mean** Jacobian seen at every relative tail height. Approximate continuity of its derivative fixes the whole conditional distribution there. The actual tail depends on how a displacement by the log Jacobian transports log height. The distinction remains even for coordinate changes differentiable at every point.

For recovery from rough tails, start with **IR in §§8–10**. Even one subsequential ordinary tail probability of a single unlabelled scalar determines a critical sphere dimension and a mixed first and third harmonic sensor in the stated family. This remains possible when the ordinary probabilities do not have a common limit. **IT and IJ in §§1–5** identify the obstruction and sharp bounds for the limit itself. **IW and IO in §§6–7** give an exact criterion for averaging to work under every allowed change and the unique minimax averaging law at bounded log span. The last section checks the dependent estimates in DT.

## 1. A necessary and sufficient transport condition

Start with the product experiment of [DT13–DT15](density.md). It can include a smooth independent factor as there. On the original measured domain write \(U\) for the length density field, \(\mu\) for the singular probability, \(k\ge1\) for the number of independent critical factors and
\[
                   C=\frac{\prod_{i=1}^k\kappa_i}{(k-1)!}.
\]
For a single factor these are \(U=f_p,\ \mu=\mu_p,\ C=\kappa\). Write \(\lambda\) for Lebesgue measure. The untransformed marked tail is
\[
 \frac{t}{(\log t)^{k-1}}
       d\lambda(x)\,\delta_{\log(U(x)/t)}(dr)
        \ \Longrightarrow\ C\mu(dx)e^{-r}dr                      \tag{I1}
\]
locally in log height, with uniform upper-tail tightness above each fixed lower height. Zero values are omitted.

Let \(h\) be bi-Lipschitz as in DT, \(J=|\det Dh|\), \(0<m\le J\le M<\infty\) Lebesgue-a.e. The transformed density satisfies \(F(h(x))=U(x)/J(x)\). Adjoin \(a=\log J(x)\) to (I1). Every divergent sequence of \(t\)'s has a subsequence with a local weak limit
\[
              C\mu(dx)e^{-r}dr\,K_{x,r}(da),                    \tag{I2}
\]
where \(K\) is a probability kernel in the fixed interval \([\log m,\log M]\), by compactness and (I1). For any such limit put
\[
              D_x(B)=\int_{\mathbb R}\!\int
                   1_{\{r-a\in B\}}K_{x,r}(da)\,dr .
\]
This measure on \(\mathbb R\) is locally finite and differs in mass from Lebesgue measure on any bounded interval by at most a fixed constant, since \(|a|\) is bounded.

**Theorem IT.** The ordinary tail converges weakly if and only if for **every** cluster kernel (I2) one has
\[
                              D_x(du)=du\quad\mu\text{-a.e.}      \tag{I3}
\]
In that case the limit is necessarily \(C h_*\mu\). For convergence of the **probability** obtained by normalizing the ordinary tail by its mass, the necessary and sufficient condition is instead that \(D_x\) be independent of \(x\) almost everywhere in each cluster, on every shifted height including the possible jumps in the sense specified below.

Here is the precise treatment of boundary atoms. For a cluster and for every \(s\) with \(\int D_x(\{s\})d\mu=0\), the transformed tail at threshold \(te^s\), pulled back by \(h\), has limit
\[
                       C\mu(dx)\,e^s
                              \int_{u>s} e^{-u}D_x(du).          \tag{I4}
\]
This follows from (I2), since the test is \(e^{s+a}1_{\{r-a>s\}}\) and the ratio of logarithmic powers tends to one. There are at most countably many exceptional \(s\). If the full tail converges, (I4) is the same measure for all nonexceptional \(s\), so \(D_x\) is a constant multiple of \(du\) almost surely. Indeed test a countable dense set of such \(s\), then use right continuity of the strict tail and take differences. The bounded discrepancy on intervals forces this factor to be one. Conversely (I3) removes all boundary atoms and gives the assertion directly at \(s=0\) along every sequence.

For clarity, for the normalized assertion consider **decorated** clusters, adjoining also \(b=1_{\{r-a>0\}}\in\{0,1\}\) before the limit. The limiting kernel \(\widetilde K_{x,r}(da,db)\) has \(a\)-marginal \(K\). It is forced off the graph \(r=a\), and on that graph put
\[
         q_x=\int\!\int 1_{\{r=a,\ b=1\}}\,\widetilde K_{x,r}(da,db)\,dr .
\]
At threshold \(t\) the limit coefficient divided by \(C\) is now exactly
\[
                     \int_{u>0}e^{-u}D_x(du)+q_x.              \tag{I5}
\]
Thus the normalized condition of IT is that \(D_x\) and \(q_x\) both be independent of \(x\) almost everywhere, for every such cluster. Taking all sequences of \(t\) automatically tests the atoms at all shifted heights. Omitting this last qualification could miss a nonconstant splitting of an atom.

To see necessity, suppose the normalized probabilities converge. By DT15 the limit, pulled back, is \(H(x)\mu(dx)\) with bounded positive \(H\). Formula (I4) for all nonexceptional shifts and a countable dense test set imply \(D_x=H(x)\int D_z\,d\mu(z)\). The discrepancy bound on long intervals gives \(H=1\) almost surely. Equation (I5) now forces constancy of each \(q_x\). Sufficiency follows by compactness and the positive lower bound of DT15. In particular ordinary normalized convergence, when it exists, always recovers exactly \(h_*\mu\).

**A nonstationary example.** Independence of \(K_{x,r}\) from \(r\) implies (I3), since translation preserves \(dr\), but this is stronger than necessary. On the line take \(d>0\) and set \(\log J(x)=-d\) when \(\log U(x)\) modulo \(2d\) lies in \([0,d)\), and \(+d\) otherwise. Integrate \(J\) to obtain a bi-Lipschitz map. Along any sequence with \(\log t\) converging modulo \(2d\), (I1) determines the kernel by this shifted rule, since the discontinuities are countable in \(r\). The displacement \(r\mapsto r-a\) interchanges adjacent length-\(d\) intervals and preserves \(dr\). Thus the full limit survives a Jacobian that depends periodically on log height.

## 2. A sufficient trace condition at the singular centers

Write the first \(k\) coordinates for the independent critical factors and \(x'\) for the remaining coordinates carrying the continuous positive density \(g\) in DT13. Empty products of smooth factors are allowed. Denote a rectangle of the first \(k\) coordinates by \(Q\), with sides parallel to those axes. The following condition concerns the *original* coordinates.

**Theorem IA.** Suppose a bounded function \(a(x,x')\in[m,M]\) satisfies, at \(\mu\)-almost every \((x,x')\),
\[
       \lim_{\rho\downarrow0}
       \sup_{\substack{x\in Q\\ \operatorname{diam} Q\le\rho}}
           \frac1{|Q|}\int_Q |J(y,x')-a(x,x')|\,dy=0.             \tag{I6}
\]
Then the only cluster law (I2) is \(K_{(x,x'),r}=\delta_{\log a(x,x')}\). Thus the ordinary tail limit holds. For one critical coordinate this is just existence of an approximate limit of the bounded Jacobian along that coordinate at singular-probability typical points. It suffices that (I6) hold for the rectangles of stopped hulls used in the proof, with no uniform eccentricity restriction. No continuity of \(a\) is needed.

**Proof.** Work on a fixed compact range of \(r\) in (I1). First take \(k=1\) and omit the extra coordinates. For \(u\to\infty\), outside a set of length \(O(e^{-u-cB})\), every point in \(\{e^u<f_p\le e^{u+1}\}\) lies in at least one hull at the first crossing of \(R_i>u-B\). Here \(B\) is fixed and large. Indeed the complementary part has no such prefix on its fiber, so (DT2) applied to the length posterior gives this bound. On each crossing word \(w\) its hull \(I_w\) satisfies
\[
               e^u |I_w|\le e^B\nu[w],
               \qquad \sup_w |I_w|\longrightarrow0.            \tag{I7}
\]
The latter follows from bounded increments and geometric contraction. The crossing family is prefix-free.

For each such hull average over an independent center \(T_p(z)\) with \(z\) drawn from \(\nu\) given \(w\). The cost of replacing \(J(y)\) by \(a(T_p(z))\), measured in integrated variation on the hull and multiplied by \(e^u\), is bounded after summation by
\[
       e^B\int\sup_{\substack{x\in Q\\\mathrm{diam}\,Q\le\rho_u}}
                 \frac1{|Q|}\int_Q |J(y)-a(x)|dy\,\mu(dx),
                         \qquad \rho_u=\sup_w |I_w|.
\]
This tends to zero at fixed \(B\). To test the kernel with a continuous substitute for \(a\), approximate \(a\) in \(L^1(\mu)\) by a continuous function with the same bounds. The extra cost is at most \(e^B\) times that approximation error plus a vanishing continuity term. The overlap of the hulls is harmless because the estimates use the sum of a nonnegative function on an upper cover.

Now keep \(g\) and all \(k\) factors. On a compact log-height range the contribution of \(\min_i f_i\le e^A\) is negligible for any fixed \(A\): for \(k>1\) use the upper tail of the other \(k-1\) factors at a constant multiple of \(t e^{-A}\), losing one log power. For \(k=1\) the assertion is immediate. With the remaining log heights in unit bands at integers \(u_i\ge A-1\), we have \(\sum_i u_i=\log t+O(1)\) since \(g\) is bounded on both sides. There are \(O((1+\log t)^{k-1})\) such boxes. By the one-factor upper tails, removing the omitted sets of (I7) in any coordinate costs at most \(C e^{-cB}\) in the final normalization. On each remaining box use products of the crossing hulls. The same estimate has factor \(e^{kB}\) times the integral of the rectangular oscillation in (I6), with a comparable change from \(dx'\) to \(g\,dx'\). Its bound tends to zero as \(A\to\infty\) at fixed \(B\). For the replacement by a continuous function the error is bounded by \(C e^{kB}\) times the joint \(L^1(\mu)\) error, plus a vanishing term as the rectangle diameters tend to zero. All these bounds survive summation after division by the log power. Use (I1) on continuous substitutes, then let the approximation error vanish and \(B\) increase. This proves the asserted deterministic kernel. If desired all rectangular suprema in (I6) can be taken over rational endpoints by absolute continuity of the integrals.

The restriction of (I6) to the product axes is intentional. At high total density the contributing factors can reach very different depths. Ordinary differentiation of ambient-volume integrals on balls has not been substituted for differentiation on these thin rectangles.

## 3. What differentiability alone gives

Drop the absolute value **inside** the average in (I6). Assume the corresponding signed condition
\[
       \lim_{\rho\downarrow0}
       \sup_{\substack{x\in Q\\ \operatorname{diam} Q\le\rho}}
           \left|\frac1{|Q|}\int_Q J(y,x')\,dy-a(x,x')\right|=0
                                                      \quad\mu\text{-a.e.}   \tag{I8}
\]
In dimension one this holds whenever the bi-Lipschitz map is differentiable at singular-probability almost every point, with \(a=|h'|\) there. Indeed an interval containing the center is a pair of one-sided intervals, and a bi-Lipschitz map of an interval into the line is strictly monotone. No continuity of this derivative at any point is needed.

**Theorem IS.** Under (I8), every cluster kernel from (I2) satisfies
\[
                    \int e^b K_{x,r}(db)=a(x)
                                   \quad\mu(dx)\,dr\text{-a.e.}  \tag{I9}
\]
Here \(x\) in (I9) includes the smooth coordinates if present. The conclusion is a first-moment assertion. The absolute value in (I6) cannot simply be discarded in Theorem IA.

### Compressing tests into short interval sums

Fix one critical coordinate \(p\), write \(t=e^u\), and let \(\psi\) be a bounded Lipschitz function with compact support in \((0,\infty)\). For every \(\eta>0\) there is a representation, for all sufficiently large \(u\), of the form
\[
       \psi(f_p(y)/t)=\sum_j b_j1_{I_j}(y)+E_u(y),\qquad
                 t\int |E_u|\,dy\le\eta .                       \tag{I10}
\]
The intervals here may overlap. Each is assigned to one first-hit word \(w\) in (I7), at a fixed \(B=B(\eta,\psi)\), and lies in its hull \(I_w\). They can be chosen with
\[
 \begin{split}
       |b_j|&\le2\|\psi\|_\infty,\qquad
             \sum_j |I_{w(j)}|\le C_{\eta,\psi}/t,\\
       &\{I_j:w(j)=w\}\text{ pairwise disjoint up to endpoints}.
 \end{split}                                                     \tag{I11}
\]
The first bound on lengths uses the **whole hull** per term, even if the interval \(I_j\) happens to be tiny. This stronger estimate is needed for signed differentiation.

To prove it, truncate \(\Gamma^\infty\) on inputs using the smooth upper cutoff \(G(S_p-u-B)\) of [F §15](fourier.md). The omitted outputs belong to first-hit hulls of total length at most \(e^{-u-B}\). Thus the test changes by \(O_\psi(e^{-B})\) in normalized \(L^1\). Now discard inputs not hitting \(u-B\). Their projected density is bounded by \(f_p^{u-B}\), the hard density at that barrier. Since \(\psi\) vanishes below some \(c>0\), the further cost is at most
\[
         \operatorname{Lip}(\psi)
                \int_{\{f_p\ge ct\}} f_p^{u-B}\,dy
                                    \le C_\psi e^{-c'B}.         \tag{I12}
\]
For the last inequality split the hard density at \(e^{u-B/2}\), using the upper-tail bound F47 on the low part and the smooth excess F52 on the high part. Keep \(B\) large and fixed from now on.

The resulting density divided by \(t\) is a sum over the crossing words
\[
            \sum_w e^{R_w-u}
                 H_w\big((y-a_w)/W_w\big),\qquad W_w=|I_w| ,
\]
with \(H_w\) extended by zero off the unit interval. The family of \(H_w\)'s admits uniform approximation in \(L^1(dy)\) by its dyadic averages at a fixed sufficiently fine depth. Here is a justification using the input estimates in [DT §§6–7](density.md). After removing \(w\) the projected conditional multiplier against \(\Gamma^\infty\) is
\[
 g_w(z)G\left(R_w-u-B+
          \sup_{i\ge0}\Big\{R_i(\bar w p,z)
             +\log\frac{\nu[w(z|_i)]}{\nu[w]\nu[z|_i]}\Big\}\right).
\]
Earlier prefix values do not affect the cutoff by the bounded overshoot. The displayed family is supported on a common fixed hard barrier at a reference chart. Its multipliers on that finite measure are totally bounded in \(L^1\): the two histories \(\bar w,\bar w p\) have compact parameter spaces, their likelihoods and costs have uniform geometric variations at every word length, and \(R_w-u\) lies in a fixed bounded interval. Taking the supremum preserves these uniform difference estimates. The common-reference proof of DT18 with path multiplier one gives the asserted uniform dyadic approximation via a finite net. Thus each \(H_w\) may be replaced by a nonnegative step function with \(2^d\) steps, \(d\) fixed sufficiently large. The cost is at most the uniform \(L^1\) error times \(\operatorname{Lip}(\psi)\), since \(te^{R_w-u}W_w=\nu[w]\) and the words are prefix-free.

Add these nonnegative steps in dyadic groups from **longer** hulls to shorter ones. Group \(n\) has \(2^{-n-1}<W_w\le2^{-n}\); let \(N_n\) count its words and \(S_n\) be the sum through this group. Each \(N_n\) is finite by prefix-freeness and (I7). The difference \(\psi(S_n)-\psi(S_{n-1})\) is supported within the hulls of group \(n\), and is constant on the partition by step endpoints through that group. This gives \(O(2^d\sum_{i\le n}N_i)\) intervals, assignable to covering words in group \(n\), since all their hull endpoints are included. Their coefficients have the required bound. Each word is used only within its own group. Moreover
\[
       \sum_j |I_{w(j)}|
           \le C2^d\sum_n 2^{-n}\sum_{i\le n}N_i
           \le C'2^d\sum_i 2^{-i}N_i
           \le C'' 2^d e^B/t .
\]
The nonnegative sum before applying \(\psi\) is finite almost everywhere by integrability of the smoothed barrier measure. Telescoping and the displayed absolute summability give (I10)–(I11). Notice that the disjointness inside the group gives \(\sum_j |I_j|\le\sum_w|I_w|\), without the factor \(2^d\).

### Applying the signed trace

First consider one factor. Choose a compact set \(E\) of large \(\mu\)-mass on which (I8) holds uniformly and \(a\) is continuous, using Egorov and Lusin. Extend its restriction to a continuous function \(a_0\in[m,M]\). For a fixed continuous spatial test \(\Phi\), if the hull \(I_w\) contains a point of \(E\), then uniformly on its subintervals \(I\)
\[
             \left|\int_I \Phi(y)(J(y)-a_0(y))\,dy\right|
                                        \le o(1)|I_w|.
\]
Indeed replace the continuous factors by their values at that point, and express an integral over \(I\) by differences of two signed integrals anchored at the point. Equation (I11) absorbs the parent lengths. For hulls not meeting \(E\), use boundedness, disjointness per word, and (I7) to bound their normalized contribution by \(C_\psi e^B\mu(E^c)\). Taking the limsup in \(t\), then \(\mu(E^c)\downarrow0\) at fixed representation error \(\eta\), proves
\[
 t\int\Phi(y)J(y)\psi(f_p(y)/t)\,dy
        \longrightarrow\kappa\int\Phi a\,d\mu
                                    \int_0^\infty\psi(z)\frac{dz}{z^2}.
\]
Here we used (I1) for the continuous substitute and finally sent \(\eta\downarrow0\).

For the product proof use a continuous partition of unity by unit translates on each individual log-height axis with compactly supported Lipschitz windows, say in \([-1,1]\). Test a continuous spatial function times a continuous compactly supported function of the total relative log height. Discard the part with any bounded individual height as in §2. For remaining shells indexed by integers \(u_i\), the parameter \(d_0=\sum_i u_i-\log t\) ranges over a fixed compact interval. Approximate the resulting windowed test uniformly by a finite sum of
\[
           \Phi(x,x',d_0)\prod_{i=1}^k\psi_i(f_i(x_i)e^{-u_i}),
\]
with \(\Phi\) continuous and the \(\psi_i\) Lipschitz supported in a fixed compact subinterval of \((0,\infty)\). This is ordinary product approximation on a compact set, with one-coordinate cutoffs on a slightly larger interval. Uniform approximation errors cost at most a fixed multiple after normalization and shell summation by the one-coordinate upper tails. Replace each \(\psi_i\) by (I10). This costs \(O(\eta)\) in the normalized integral for fixed product test, by telescoping and the uniform bound on the normalized \(L^1\) norm of each approximant from (I10).

Use a compact \(E\) of large joint mass as above. For fixed \(x'\), each tuple of crossing words defines a product hull \(Q\). If \(Q\times\{x'\}\) meets \(E\), the signed integral over any subrectangle is \(o(1)|Q|\), uniformly as the minimum shell index increases. Use inclusion-exclusion with at most \(2^k\) integrals anchored at the good point, uniform continuity of the spatial factors and (I8). The product of the first length bounds in (I11) controls the total. If there is no such point, use disjointness of assigned subrectangles within that word tuple. Their total volume is at most \(|Q|\), and the corresponding normalized integral over all such hulls and \(x'\) costs at most \(C e^{kB}\mu(E^c)\) by prefix-freeness in each coordinate. This bound and the preceding vanishing error survive summation over shells and division by \((\log t)^{k-1}\). Take the same ordered limits as in the one-coordinate proof. The result for the full test is exactly (I1) with multiplier \(J\) on the left and \(a\) on the right. By disintegration this proves (I9).

## 4. Sharp ordinary tail bounds with a prescribed derivative

Define for \(m\le a\le M\), \(m<M\),
\[
 \begin{split}
  L(a)&=1+\frac{a-m}{m}\log\frac{M(a-m)}{a(M-m)},\\
  H(a)&=1+\frac{M-a}{M}\log\frac{a(M-m)}{m(M-a)} .
 \end{split}                                                     \tag{I13}
\]
Use continuous extensions at the endpoints, so both values are one there. For \(m<a<M\) one has \(L(a)<1<H(a)\).

**Theorem IJ.** Under the signed trace assumption (I8), every subsequential ordinary tail limit, pulled back by \(h\), has the form \(C b(x)\mu(dx)\), where
\[
                             L(a(x))\le b(x)\le H(a(x))
                                             \quad\mu\text{-a.e.} \tag{I14}
\]
These bounds are optimal. In the single critical factor on the line, for **any** measurable \(a:[0,1]\to[m,M]\) there is one increasing bi-Lipschitz map satisfying \(h'=a\) at \(\mu\)-almost every point, with Lebesgue derivative between \(m\) and \(M\), whose pulled-back ordinary cluster set is exactly the entire order interval (I14). In particular, for a constant interior \(a\), the derivative at the singular centers can be fixed everywhere on a full singular-probability set even while the normalized upper-tail probabilities have many different limiting shapes.

**Bounds.** Fix a decorated kernel as in §1. Write \(z=e^r\), \(w=J\), and let \(D\) denote the retained part indicator, forced to be one for \(w<z\), zero for \(w>z\), arbitrary on equality. At a given \(x,z\) the expectation of \(w\) is \(a=a(x)\) by (I9). The contribution has mean zero for \(z<m\) and \(a\) for \(z>M\). In the middle,
\[
     l_a(z)=\frac{m(z-a)_+}{z-m}
       \ \le\ \mathbb E(wD\mid x,z)\
       \le h_a(z)=\min\!\left\{a,\frac{z(M-a)}{M-z}\right\},
                              \qquad m<z<M .                    \tag{I15}
\]
Indeed \(wD\ge m(z-w)/(z-m)\) and \(wD\le z(M-w)/(M-z)\), as seen separately on the two sides of \(z\); also \(0\le wD\le w\). Integrate against \(dz/z^2\). The lower integral is \(a/M+\int_a^M m(z-a)/(z^2(z-m))\,dz\). The upper one is \(1+\int_m^a (M-a)/(z(M-z))\,dz\). These are (I13), proving (I14).

### Prescribing the derivative at the singular centers

Here and in the sharpness proof take one factor and write \(f\) for the original density field. First construct a bounded Lebesgue-measurable \(J_0\in[m,M]\) with approximate trace \(a\) at \(\mu\)-almost every point. This step is useful even before adding oscillations. Choose increasing compact Lebesgue-null sets \(K_i\) with \(\mu(K_i^c)\le2^{-i}\) such that \(a|_{K_i}\) is continuous. Use the singularity of \(\mu\), regularity and Lusin, taking finite unions. Starting from any constant in \([m,M]\), construct continuous functions \(g_i\in[m,M]\) agreeing with \(a\) on \(K_i\). To pass from \(g_{i-1}\), continuously extend \(a-g_{i-1}\) from \(K_i\), multiply by a continuous cutoff equal to one there and supported on an arbitrarily small open neighborhood, add and project to \([m,M]\). One can achieve
\[
    \|g_i-g_{i-1}\|_{L^1(dx)}\le2^{-i},\qquad
    \sup_{\substack{x\in K_{i-1}\\I\ni x}}
           \frac1{|I|}\int_I|g_i-g_{i-1}|\,dy\le2^{-i}.
\]
For the second inequality, the extension vanishes on \(K_{i-1}\), so all sufficiently short intervals work by continuity. On longer ones decrease the length of the supporting neighborhood. Put \(J_0=\lim_i g_i\) Lebesgue-almost everywhere. For every \(x\) in the union of the compact sets, compare \(J_0\) to a large \(g_i\), use the summable bounds for all later terms, then let \(i\) grow. This gives (I6). In particular \(h_0(x)=\int_0^x J_0\) has derivative \(a\) on that union, and the full marked tail disintegration for \(J_0\) is deterministic by IA.

### Balanced choices in disjoint height bands

Take a sequence \(\vartheta_i:[0,1]\to[0,1]\) of continuous functions from a countable dense set, returning to each element infinitely often. At large heights \(t_i\) with \(t_{i+1}/t_i\to\infty\), disjoint bands
\[
                         m<f/t_i<M
\]
will be modified. All constructions can be done successively. The aim on band \(i\) is to mix the lower rule of (I15) with weight \(1-\vartheta_i\) and the upper rule with weight \(\vartheta_i\).

Ignore endpoint strips of width \(\delta_i\downarrow0\) in \(z=f/t_i\) near \(m,M\). Their scaled lengths tend to zero by (I1). Within the remaining band choose a compact Lebesgue-measurable set \(E_i\) of \(\mu\)-mass zero, with omitted length at most \(2^{-i}/t_i\), disjoint from \(K_i\). This is possible by first removing a fixed Lebesgue-null carrier of \(\mu\), including all \(K_i\), and then using inner regularity. If \(E_i\) is nonempty its distance \(d_i\) to \(K_i\) is positive. Split \(E_i\) into finitely many pieces by spatial intervals of length at most \(2^{-i}d_i\), small enough also for oscillation of \(\vartheta_i\) below \(2^{-i}\), and by \(z\)-bins of width \(o(\delta_i^2)\). On each positive-length piece write \(\bar a\) for the Lebesgue mean of \(J_0\) there. Use lower and upper numbers \(m<z_-<z<z_+<M\) throughout this piece, with uniform error \(o(\delta_i^2)\) and strictly positive margins from its bin. Use one value \(\vartheta\) of \(\vartheta_i\) from the spatial interval.

Assign values of \(J\) within the piece with the following distribution. Lebesgue measure on the piece is nonatomic, so any such finite allocation is possible.

* With weight \(1-\vartheta\), if \(\bar a\ge z_+\) take \(J=\bar a\), otherwise use \(m,z_+\) in proportions giving mean \(\bar a\).
* With weight \(\vartheta\), if \(\bar a\le z_-\) take \(J=\bar a\), otherwise use \(z_-,M\) in proportions giving mean \(\bar a\).

This preserves the integral of \(J_0\) on the piece exactly. The average of \(J1_{\{J<z\}}\) equals
\[
                    (1-\vartheta)l_{\bar a}(z_+)
                          +\vartheta h_{\bar a}(z_-).
\]
The strict margins eliminate any convention at equality. Put \(J=J_0\) outside all modification sets and \(h(x)=\int_0^x J\). Extend by any allowed constant derivative outside the interval.

For a point \(x\in\bigcup_j K_j\), only the two incomplete spatial intervals of a tested segment can contribute to its integrated change from modification \(i\). This costs at most \(2(M-m)2^{-i}d_i\). For all large \(i\), a segment at \(x\) meeting \(E_i\) has length at least \(d_i\). All fixed earlier compact modifications are away from \(x\) except on a \(\mu\)-null set. Summability proves \(h'(x)=a(x)\) at \(\mu\)-almost every point.

### Checking all limiting profiles

Consider any subsequence with a fixed continuous choice \(\vartheta_i=\vartheta_*\) recurring. At \(t_i\) previous modifications have \(z<m\). Later ones cost \(O(t_i/t_{i+1})\) by the weak tail bound on \(f\). Above \(z=M\) the contribution from the unmodified density \(J_0\) converges against continuous tests to \(\kappa (a/M)\mu\) by IA. On the middle band the allocation formula can be integrated against any fixed continuous spatial test with vanishing error by the spatial mesh.

We detail why the use of the local averages \(\bar a\) costs nothing in the limit. First work on a fixed inner strip \(m+\delta\le z\le M-\delta\). The two functions in (I15) are uniformly Lipschitz there in their mean argument and in \(z\). For any continuous \(a_0\) in the allowed range the marked limit for \(J_0\) gives
\[
    \lim_{t\to\infty} t\int_{\{m<f/t<M\}} |J_0-a_0|\,dx
                    =\kappa(1/m-1/M)\int|a-a_0|\,d\mu .
\]
Replacing \(J_0\) by its piece means on the retained pieces on the left gives at most this error in limsup, by Jensen and uniform continuity of \(a_0\). Approximate \(a\) in \(L^1(\mu)\) by such functions and apply (I1) to the continuous substitutes. Finally let \(\delta\) tend to zero, using the bound \(M\) on the integrand and (I1) on the removed strips. We obtain the pulled-back limit
\[
                 \kappa\big((1-\vartheta_*)L(a)
                                   +\vartheta_* H(a)\big)\mu .
\]
The cluster set is weakly closed, by the bounded total masses and compact support. Continuous choices from the countable set are dense for \(L^1(\mu)\) in all measurable mixing coefficients between zero and one. The displayed limits therefore realize the entire order interval. Necessity was proved in (I14). This completes Theorem IJ.

For a constant derivative \(a\in(m,M)\) the normalized probability cluster set in original coordinates consists exactly of the probabilities \(b\mu\) with
\[
            \operatorname*{ess\,sup}_\mu b\le
                 \frac{H(a)}{L(a)}\operatorname*{ess\,inf}_\mu b .
\]
Indeed a positive constant rescaling puts any such \(b\) into the order interval, and the inequality is invariant under normalization.

## 5. A counterexample differentiable everywhere

Even differentiability on the **whole** line does not force the tail probability to converge. Take \(a\in(m,M)\), a compact Lebesgue-null set \(E\) with \(0<\mu(E)<1\), and a sequence of neighborhoods \(O_j\) shrinking to \(E\), with \(\mu(\partial O_j)=0\). There is an increasing bi-Lipschitz \(h\) differentiable everywhere, smooth off \(E\), satisfying \(h'=a\) on \(E\) and \(m\le h'\le M\) everywhere, for which the pulled-back ordinary tail has both limits
\[
     \kappa\big(1_{E^c}+L(a)1_E\big)\mu,\qquad
     \kappa\big(1_{E^c}+H(a)1_E\big)\mu.                         \tag{I16}
\]
Their total masses and their normalizations differ.

Here are details ensuring that smoothing the perturbations preserves their effect. Start with the constant derivative \(a\). At stage \(j\), take \(O_j\) disjoint from all previously chosen closed perturbation supports, possible since those are compact sets outside \(E\). Use new neighborhoods within distance \(1/j\) of \(E\) of the stated continuity type, by taking distance sublevels. Take \(t_j\) sufficiently large. For the current, finitely modified continuous derivative, the entire pulled-back tail at \(t_j\) is as close to \(\kappa\mu\) as desired on the first \(j\) test functions of a fixed countable dense family. Also require (I1) on \(O_j\) for those tests at this stage to the accuracy needed below.

On the band \(m<f/t_j<M\) inside \(O_j\), do the preceding construction with \(J_0=a\), choosing alternately the lower and upper rules. Remove endpoint strips of width tending to zero, and take the compact modification set inside \(O_j\setminus E\). Use the same cancellation bound with \(d_j\) its distance to \(E\). The difference from the constant derivative tail on this neighborhood tends, on the tested functions, to the desired difference on \(E\). More precisely at fixed \(j\) sufficiently large \(t_j\) realizes the integral over \(O_j\) to within the strip error and an arbitrary small tolerance, since \(a\) is constant and all threshold comparisons from the bins have strict margins. These neighborhood integrals converge to the corresponding ones on \(E\). Use \(L^1(dx)\) approximation by convolution of the resulting bounded perturbation with a smooth nonnegative approximate identity. Its support can be kept in \(O_j\setminus E\), at distance at least \(d_j/2\) from \(E\), and it keeps the range \([m,M]\) after adding back \(a\). It does not increase the bound on the integral of the perturbation over any interval, by averaging translates.

For the tail test at this stage, make the \(L^1\) change arbitrarily small compared with \(1/t_j\) times the minimum positive bin margin. On the allocated pieces the Markov bound for this difference controls every possible change in the decision. On their complement inside \(O_j\) the original comparison was \(z>a\). Remove a narrow strip about \(z=a\) first, costing arbitrarily little in scaled length by (I1), with the strip chosen before enlarging \(t_j\). The same Markov estimate now applies. Outside \(O_j\) nothing changes. Finally take \(t_j\) large enough and choose the convolution support small enough that the new closed support has length at most \(2^{-j}/(1+t_{j-1})\). Indeed the band itself has length \(O(1/t_j)\), and one can take arbitrarily small neighborhoods of a compact set. Thus all later changes combined have vanishing cost at the currently tested threshold.

The perturbations are locally finite outside \(E\). For a segment at a point of \(E\) meeting the \(j\)-th support its length is at least \(d_j/2\); the integrated perturbation is bounded by \(2(M-m)2^{-j}d_j\). The tail of these relative errors tends to zero. The derivative at every point of \(E\) is therefore \(a\). This proves (I16) with the stated global differentiability. Taking a product with the identity in extra smooth coordinates gives the same failure for the corresponding higher-dimensional fields.

## 6. Exactly which height averages survive every bi-Lipschitz change?

The clipped inverse in [F95](fourier.md) uses broad logarithmic averaging. There is an exact criterion for arbitrary averaging laws, including discrete, nonuniform and disconnected choices. It also gives an optimal finite-width rule.

Let \(\eta_n\) be a probability law of log thresholds supported on \([A_n,\infty)\) with \(A_n\to\infty\). Average the ordinary tail measures using
\[
 \mathcal T_n^h=\int\frac{e^s}{s^{k-1}}\,
                  1_{\{F>e^s\}}\,dy\,\eta_n(ds).
\]
Fix \(0<m<M\), \(d=\log(M/m)>0\), \(\alpha=\log m\), \(\beta=\log M\), and set
\[
 \begin{split}
       w_n(u)&=\int_{s<u}e^{s-u}\eta_n(ds),\\
       w_n^+(u)&=\sup_{\alpha\le a\le\beta}w_n(u-a),\qquad
       w_n^-(u)=\inf_{\alpha\le a\le\beta}w_n(u-a),\\
       B_n^\pm&=\int_{\mathbb R}w_n^\pm(u)\,du .
 \end{split}                                                       \tag{I17}
\]
For a bounded Lipschitz test \(\phi\), write \(d_{\rm BL}\) for the distance between probabilities obtained by taking the supremum over \(\|\phi\|_\infty+\operatorname{Lip}\phi\le1\).

**Theorem IW.** The following are equivalent.

1. Every allowed bi-Lipschitz change with \(m\le J\le M\) gives \(\mathcal T_n^h\Rightarrow C h_*\mu\) in every product experiment of §1.
2. For a single fixed one-dimensional critical law, the normalized probabilities converge for every increasing bi-Lipschitz change with \(m\le h'\le M\).
3. \(B_n^+-B_n^-\to0\).
4. For every \(R<\infty\),
\[
             \sup_{|b|\le R}d_{\rm BL}(\eta_n,\tau_b\eta_n)
                               \longrightarrow0 ,                \tag{I18}
\]
where \(\tau_b\) translates the threshold by \(b\).

Moreover, for every fixed nonnegative continuous spatial test \(\Phi\) in the original coordinates,
\[
 C B_n^-\!\int\Phi\,d\mu-o(1)
    \ \le\ \int \Phi\circ h^{-1}\,d\mathcal T_n^h\
    \le C B_n^+\!\int\Phi\,d\mu+o(1),                            \tag{I19}
\]
uniformly over the Jacobians. Both bounds are sharp in dimension one along subsequences even using a single change of coordinate. Thus the extent of possible distortion can be calculated before choosing any sensor parameters apart from the known common coefficient.

### The one-dimensional calculation in log height

We give details because \(\eta_n\) may contain arbitrarily many atoms. The function \(w_n\) has integral one, total variation at most two and is left continuous, with distributional derivative \(\eta_n-w_n\,du\). Both envelopes are Borel, as the extrema may be taken on a countable dense set of displacements together with the endpoints, by one-sided continuity. They have bounded total variation uniformly in \(n\). For the supremum take any increasing finite sequence \(u_i\) and choose points \(v_i\in[u_i-\beta,u_i-\alpha]\) within \(\xi\) of attaining the supremum. Use the union of all finitely many candidate points and maximize exactly over the available candidates in each interval. The smallest maximizer among them is nondecreasing, since an inversion would allow exchanging two maximizers. Thus the variation along this sequence is at most the variation of \(w_n\) plus \(2\xi\) times the number of tested points. Let \(\xi\downarrow0\). The infimum is identical. Also
\[
        w_n^+(u)\le\int e^{s+\beta-u}1_{\{s<u-\alpha\}}\eta_n(ds)
\]
gives \(B_n^+\le e^d\). Both envelopes vanish below \(A_n+\alpha\).

For \(u=\log U(x)\) define the positive measure in the log variable
\[
    \omega_\Phi(du)=(\log U)_*
       \left(1_{\{\log U>1\}}\Phi(x)\frac{U(x)}{(\log U(x))^{k-1}}
                                                     d\lambda(x)\right).
\]
By (I1) its translates to high levels converge locally to \(C\int\Phi\,d\mu\) times \(du\). On each high unit interval the discrepancies on **all** subintervals, with any endpoints included or omitted, tend uniformly to zero. Indeed the limit has no atoms; partition the unit interval into finitely many small pieces before letting their number grow. Thus for any nonnegative \(w\) supported above \(A_n+\alpha\), of uniformly bounded integral and total variation, we have
\[
       \int w\,d\omega_\Phi
                    = C\int\Phi\,d\mu\int w\,du+o(1).           \tag{I20}
\]
On unit intervals bound by the interval discrepancy times a constant times the supremum plus the variation there, using the decomposition of a bounded variation function into monotone functions. This also handles noncanonical values at jumps. Summing the suprema costs at most the total integral plus twice the total variation.

Under the change of variables defining \(\mathcal T_n^h\), its pulled-back integrand against the weight underlying \(\omega_\Phi\) is
\[
             \int_{s<u-\log J(x)}
                 e^{s-(u-\log J(x))}(u/s)^{k-1}\eta_n(ds).
\]
One can drop the last power at integrated cost \(o(1)\) uniformly. Indeed for \(r=u-\log J-s>0\) its deviation from one is bounded by \(C(1+r)^{k-1}/A_n\) for large \(n\), with constants depending on the Jacobian bounds. The exponential kills this polynomial. Uniform boundedness of \(\omega_\Phi\) on high unit intervals gives the claimed cost after integration in \(s\). The remaining integrand is between the two functions of (I17), so (I20) proves (I19). Since \(B_n^-\le1\le B_n^+\), assertion 3 implies 1, which implies 2.

### Sharpness by one change of coordinate

Suppose along a subsequence \(B_n^+-B_n^-\ge c>0\). After passing to a further subsequence take limits \(B^+,B^-\) of the two integrals. They are positive; for example the universal lower test in DT15 gives \(B_n^-\ge e^{-d}\) by integrating the infimum of each individual exponential kernel. Choose the subsequence recursively so the ranges of interest in \(u\) are pairwise disjoint bounded intervals. Each is allowed to begin at \(A_n+\alpha-1\) and end sufficiently late that the integrals of \(w_n^+\) outside it against both \(du\) and \(\omega_1\) are below \(1/j\) at the \(j\)-th choice. This is possible by the preceding bounds. For the next choice use \(A_n\to\infty\).

On that interval choose a measurable displacement \(a(u)\in[\alpha,\beta]\) that realizes \(w_n^+(u)\) or \(w_n^-(u)\) to within an arbitrarily small integrated error against \(\omega_1\). The countable set of displacements from the proof of measurability suffices, using the first qualifying one and a tolerance chosen after truncation. Set \(J(x)=e^{a(\log f(x))}\) on these log ranges and use any allowed constant elsewhere. Integrating gives one increasing bi-Lipschitz map. In dimension one the last power dropped in (I19) is absent. Equation (I20) therefore realizes either endpoint on its assigned subsequences.

To see failure for the normalized probabilities, separate the source interval into two parts by an interior point with positive singular mass on each side and zero mass at the boundary. Use the two choices in opposite orders on the two parts, and reverse their order on the next selected interval. Formula (I20) remains valid on each part by (I1) and the null boundary. The limiting probability ratios across the two parts differ since \(B^+>B^-\). This disproves 2 when 3 fails.

### Why the criterion is translation invariance

Condition 3 implies that \(w_n\) and its translates by \(|b|\le d\) differ in \(L^1\) by \(o(1)\) uniformly, by comparison with the two envelopes and a translation of the integration variable. Finite iteration gives this for each compact range of \(b\). As \(\eta_n=w_n\,du+Dw_n\), integration by parts on bounded Lipschitz tests proves (I18).

Conversely, \(w_n\) is convolution with the one-sided exponential density. Convolution of a bounded test with the reflected exponential has bounded Lipschitz norm at most three times its supremum by the \(L^1\) translation estimate of the exponential. Thus (I18) gives uniform \(L^1\)-closeness of \(w_n\) to its translates on every compact range. To pass to the moving suprema and infima, use \(w_n(v+h)\ge e^{-h}w_n(v)\) for \(h\ge0\), valid also at atoms with our strict convention. At every \(v\in[u-\beta,u-\alpha]\), bound \(w_n(v)\) above by \(e^\xi\) times its average on \([v,v+\xi]\), and below by \(e^{-\xi}\) times its average on \([v-\xi,v]\). Each average differs from \(w_n(u)\) by at most
\[
        \xi^{-1}\int_{-\beta-\xi}^{-\alpha+\xi}
                                     |w_n(u+s)-w_n(u)|\,ds .
\]
Its integral in \(u\) tends to zero for fixed \(\xi>0\). Let \(\xi\downarrow0\). This proves 3 and finishes IW.

Thus every moving log window of diverging width with uniform sampling works, even if that width grows arbitrarily slowly. Arbitrary distributions supported on long windows need not work. Uniform grids of thresholds with mesh going to zero and diverging total log span do work by comparison to their continuous uniform laws in (I18).

## 7. The exact minimax rule for a fixed range of thresholds

Suppose one may sample log heights in \([A,A+L]\) with a fixed chosen probability law \(\eta\) on \([0,L]\) shifted by the lower endpoint \(A\to\infty\). Define \(B^\pm\) by (I17) without the shift. By (I19) and its sharpness, in dimension one the worst asymptotic absolute error of the total mass divided by \(\kappa\), relative to its target one, is
\[
                   \max(B^+-1,\ 1-B^-).
\]
Here the worst case is the supremum over fixed increasing bi-Lipschitz maps of the limsup of absolute error; sharpness needs no choice of coordinate map depending on the current sample. The same values bound all products after dividing by \(C\).

**Theorem IO.** The unique minimizing choice and its worst error are
\[
 \boxed{\displaystyle
          \eta_*=\frac{\delta_0+1_{[0,L]}(s)\,ds}{1+L},
                      \qquad \text{error}=\frac{\log(M/m)}{1+L}.} \tag{I21}
\]
The rule combines one ordinary tail at the lower endpoint with an integral over the whole allowed interval. At \(L=0\) it gives the ordinary upper error in DT15.

**Proof.** For the one-sided exponential smoothing \(w\) in (I17), write \(P=\sup w\). It vanishes on \((-\infty,0]\), is bounded above by \(P\) through \(L\), and above \(L\) it decays exponentially from the right limit \(w(L+)\). Thus \(1=\int w\le (L+1)P\). The superlevel sets of \(w^+\) are the sums of those of \(w\) and an interval of length \(d=\log(M/m)\). Every nonempty bounded superlevel set gains at least \(d\) in length. For instance translate the expanding interval to \([0,d]\), keep the original set, and include points strictly between its supremum and that supremum plus \(d\), using a sequence tending to the supremum. By integration of superlevel lengths
\[
                         B^+\ge1+dP\ge1+d/(1+L).
\]
Equality requires \(w=1/(1+L)\) almost everywhere in \((0,L)\), and the same right limit at \(L\). The derivative identity for \(\eta\) then forces exactly the law in (I21).

For that law \(w\) equals this constant through \(L\) on the positive half-line, then decays exponentially. Each nonempty strict superlevel set is an interval, giving equality for \(B^+\). The infimum over the moving length-\(d\) window integrates to \(\int_d^\infty w\), by monotonicity on the positive half-line and vanishing to its left. Consequently
\[
 B^-=
 \begin{cases}
                1-d/(1+L),&d\le L,\\
                e^{L-d}/(1+L),&d>L .
 \end{cases}
\]
The lower error is at most \(d/(1+L)\) in both cases. This proves optimality and uniqueness.

For comparison, the continuous uniform law on a window of length \(L>0\) has
\[
                 B^+=1+d\frac{1-e^{-L}}{L},\qquad
                 B^-=\frac{\log(1+(e^L-1)e^{-d})}{L}.
\]
Indeed its smoothing rises as \((1-e^{-u})/L\) through \(L\), then decays exponentially. Its superlevel sets are intervals and its two endpoint values on a length-\(d\) window exchange which is smaller at \(u=\log(e^L+e^d-1)\), taking the right endpoint to be \(u\). Integrating the smaller value gives the displayed expression. Both formulas tend to the sharp DT15 constants as \(L\downarrow0\).

## 8. A single scalar tail can recover a sphere and a mixed sensor

The preceding statements guarantee equivalence to the original singular law, with bounded density ratios, for *every* ordinary tail cluster after arbitrary bi-Lipschitz coordinates. That weaker conclusion alone can already decide an inverse problem for which the leading fluctuation coefficient was insufficient.

Use the round sphere family of [UJ and UA](universality.md). In sphere dimension \(d\), let \(e_1\) be the normalized height and \(e_3\) the normalized third zonal polynomial with positive leading coefficient. The likelihoods are \((1\pm\epsilon(e_1+\gamma e_3))/2\), with \(\gamma=0\) allowed. The heat multiplier \(r\) is calibrated by \(h=\chi\). Use the positive weak windows and the angular condition of UA, decreased in each fixed dimension as specified below. A preliminary uniformization of these windows in \(d\) is unnecessary. The relevant log potentials are \(\psi\) for sign probability and \(\phi\) for scalar width as in UJ. In this section \(\mu\) denotes the scalar projection for a single chart, and \(P\) denotes pressure in nats per symbol.

**Theorem IR.** The dimension \(d\), the sign of any nonzero third-harmonic perturbation and its size \(\gamma\), the strength \(\epsilon\), the unit-tick heat multiplier and the whole sign word table can all be determined from **one** scalar measure in this family, even after the following changes.

* One can use an arbitrary prescribed initial chart.
* One can multiply the measure by an unknown measurable function bounded above and bounded away from zero, then normalize, and use an arbitrary bi-Lipschitz embedding of its range.
* It suffices to have the measure on any nonempty relatively open portion of its support, up to normalization.

In particular one can instead start with **any one weak cluster probability** of the ordinary high-field tails after a bi-Lipschitz coordinate change of the line. This last extension uses the transfer of the tail theory to the family proved in §10 below. The theorem does not assert that arbitrary smooth sensors or hidden chains are identifiable by these data; its input class and the finite-rank obstruction in [UJ §8](universality.md) are distinct issues.

### A moment spectrum stable under all these changes

For each \(q>1\) form
\[
   B(q)=\lim_{\ell\to\infty}\frac1\ell
       \log\int \mu(B(x,e^{-\ell}))^{q-1}\,d\mu(x).
\]
Then \(B(q)\) is the unique pressure root
\[
                             P(q\psi+B(q)\phi)=0 .              \tag{I22}
\]
In particular this is a statement about an ordinary one-dimensional projection with overlaps. It differs from a pressure formula for the posterior partition sums of the symbolic words.

To prove it, use a grid of width \(u=e^{-\ell}\) and the stopping words at first chart width at most \(u\). The grid sum of \(q\)-th powers is equivalent to the ball integral, by cell inclusion in the ball and the neighbor inequality \(a b^{q-1}\le(a^q+(q-1)b^q)/q\). A fixed constant change of the radius has no effect on the exponent. Each stopped word hits a bounded number of cells and contributes at least a constant times \(\nu[w]^q\) to the sum of their \(q\)-powers before aggregating the words. Aggregation only increases the sum for \(q>1\). By the Gibbs estimate for the root in (I22), summing \(\nu[w]^q W_w^{B(q)}\) over this complete cut gives a quantity bounded on both sides by positive constants. This proves the lower bound, initially denoting the pressure root by \(B(q)\).

For the upper bound use the empirical argument in [intervals §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/intervals.md), with the measurable-sector entropy formula [U23](universality.md). Write
\[
      b_\omega=H_\omega(z_0\mid p,T_p(z)),\qquad
      \chi_\omega=-\int\phi\,d\omega
\]
for any invariant test law \(\omega\). For ergodic \(\omega\), \(b_\omega=(h_\omega-\chi_\omega)_+\). For every such law
\[
       h_\omega+q\int\psi\,d\omega+(q-1)b_\omega
                                             \le B(q)\chi_\omega. \tag{I23}
\]
When \(b_\omega=0\) this is the variational inequality for (I22). When \(b_\omega>0\) the left side equals
\(q(h_\omega+\int\psi\,d\omega)+(1-q)\chi_\omega\), bounded by \((1-q)\chi_\omega\). The actual critical law used in the pressure inequality gives \(B(q)\ge1-q\). The inequality extends by ergodic decomposition since the component is measurable from the infinite past.

For completeness, on an empirical neighborhood at depth \(n\) one has at most \(e^{n(h_\omega+\eta)}\) words in all, at most \(e^{n(b_\omega+\eta)}\) in a fixed cell, and mass per word at most \(e^{n(\int\psi\,d\omega+\eta)}\). Their log widths differ from \(-n\chi_\omega\) by at most \(n\eta+O(1)\). These are the four finite-neighborhood estimates in that argument, using the affine restriction to the actual initial chart. In summing \(q\)-powers use the maximal local count to power \(q-1\), then sum individual \(q\)-powers over all words with their bounded cell multiplicity. Equation (I23) gives at most \(e^{\ell B(q)+O_q(\eta\ell)+O_q(1)}\) per neighborhood and depth. A finite cover suffices at fixed \(\eta\) and there are \(O(\ell)\) depths, costing only polynomial losses also upon combining their powers. Send \(\eta\downarrow0\). This proves (I22).

The exponent is unchanged under bounded upper and lower weights and bi-Lipschitz distortion by the ball formula. For the restriction, the upper bound is immediate and the lower bound follows because any relatively open set meeting the support contains a whole cylinder image. Its restricted sign law dominates a positive fixed multiple of the corresponding rescaled chart law by Gibbs comparison, and the lower bound above works for every chart. Thus the same \(B(q)\) can be computed on that one portion.

### Three quantities extracted from the spectrum

Write \(L=\log2\). From the measured function \(B(q)\) determine
\[
 \begin{gathered}
        d_*=\lim_{q\to\infty}\frac{-B(q)}q,\qquad
        S_*=L(1-d_*),\qquad V_*=L B''(1+),\qquad
                                  C_*=\frac{L}{6}B'''(1+).
                                                                  \tag{I24}
 \end{gathered}
\]
The pressure root extends analytically across one, with \(B(1)=0,\ B'(1)=-1\). By the variational formula \(d_*=\inf_\omega(-\int\psi\,d\omega)/\chi_\omega\), since entropy is bounded and the widths have a common positive log lower bound. This infimum is attained at the two constant signs, with the value denoted by \(d_*\) in [U24](universality.md), by the sign-change penalty and \(b_\omega\ge0\).

Put \(e=\epsilon^2,\ \sigma=2^{-1-2/d}\), and let \(a_j\) be the limiting height recurrence coefficients of UJ §7. Define
\[
          A(\gamma)=(a_2+\gamma a_3)^2 .
\]
There are geometrically decaying analytic coefficients \(p_j(\gamma)\) such that
\[
        p_j(\gamma)=3\cdot 2^{-j}-A(\gamma)\sigma^j+
                                         O_d(\gamma^2\lambda^j)
                                                           \quad(\lambda<1).
                                                                    \tag{I25}
\]
These are the coefficients of the order-\(e\) term of the log-ratio potential \(U=\psi-\phi\), up to a constant, as computed in U33. In the first and second leading minors the only transverse coupling present at \(\gamma=0\) has squared multiplier \(r\), respectively \(A(0)\sigma\). The first remains unchanged, the second changes to \(A(\gamma)\sigma\), and the other new links contribute squared first-order couplings \(O(\gamma^2)\). This proves (I25) including its first derivative at zero. In the order-\(e\) coefficients one evaluates \(r=1/2\). The constant in \(U\) vanishes to this order by criticality and the fair limiting law. In a Hölder norm,
\[
                 U=e\sum_{j\ge1}p_j(\gamma)z_0z_j+O_d(e^2).
\]
Consequently
\[
 \begin{split}
        S_*&=e\sum_j p_j+O_d(e^2),\\
        V_*&=e^2\sum_j p_j^2+O_d(e^3),\\
        C_*&=e^3\sum_{i,j\ge1}p_i p_j p_{i+j}+O_d(e^4).
 \end{split}                                                      \tag{I26}
\]
For the first use \(1-d_*=U(+^\infty)/(-\phi(+^\infty))\). For the other two, implicit differentiation gives
\[
 \chi B''(1)=\operatorname{Var}_\infty U,\qquad
 \chi B'''(1)=P^{(3)}_\psi(U,U,U)
                +3B''(1)\operatorname{Cov}_\infty(U,\phi).
\]
The covariance term multiplied by \(B''\) is \(O_d(e^4)\), since both potentials are constant up to \(O_d(e)\). The leading third derivative is the fair third cumulant per symbol of the pair series. In the product of three sign pairs every index must occur an even number of times to survive. The three edges must therefore form a triangle, with ordered vertex spacings \(i,j\). Its six orders give \(6p_i p_j p_{i+j}\). This argument can first be made on finite lag truncations using the derivatives of the logarithmic moment growth, then passed through geometric summability. Equivalently the finite-word sums have vanishing first cumulant at the fair law, and the counts of admissible triangles divided by word length tend to one per pair of spacings. The pressure derivatives are analytic in these Hölder potentials. Since \(\chi=L+O_d(e^2)\), (I26) follows with analytic remainders.

### A strictly ordered scalar for all sphere dimensions

The needed statistic is
\[
              \mathcal I=\frac{3C_*-S_*V_*}
                                      {S_*(S_*^2-3V_*)}.        \tag{I27}
\]
The denominator is strictly positive in a sufficiently small neighborhood at each fixed \(d\) with \(e>0\). To verify this and the dimension ordering, set \(A=a_2^2=2d/(d+3)\), \(s=\sigma\). At \(\gamma=0\) the leading sums in (I26) are
\[
 \begin{split}
       S&=3-\frac{As}{1-s},\\
       V&=3-\frac{6As}{2-s}+\frac{A^2s^2}{1-s^2},\\
       C_3&=3\left(1-\frac{As}{2-s}\right)^2
                     -A\left(\frac{3s}{2-s}
                                 -\frac{As^2}{1-s^2}\right)^2.
 \end{split}
\]
The third expression uses \(p_{i+j}=3\cdot2^{-i-j}-As^{i+j}\). On \(0<A<2,\ 0<s<1/2\), \(S>0\) and
\[
 S^2-3V=\frac{2As(1-2s)(3(1-s^2)-As(2-s))}
                         {(2-s)(1-s)^2(1+s)}>0 .
\]
Indeed \(3(1-s^2)>9/4\) whereas \(As(2-s)<3/2\). The ratio
\[
                            F(A,s)=\frac{3C_3-SV}{S(S^2-3V)}
\]
is strictly decreasing in **both** variables. The following finite polynomial check supplies the signs even as \(s\) approaches \(1/2\).

Substitute \(A=2x/(1+x)\), \(s=y/(2+2y)\), so \(x,y>0\). Then \(F=N/D\), where
\[
 \begin{split}
 N=(y+2)\big[&
 x^2(9y^4+114y^3+412y^2+504y+192)\\
 &+x(54y^4+504y^3+1320y^2+1248y+384)\\
 &+81y^4+486y^3+972y^2+744y+192\big],\\
 D=2(3y+2)(3y+4)&(xy+6x+3y+6)\\
                &\cdot(3xy^2+16xy+12x+9y^2+24y+12).
 \end{split}
\]
For either variable take the coefficients \(N_i,D_i\) in ascending order. The consecutive minors \(N_iD_{i+1}-N_{i+1}D_i\) for \(x\) are
\[
 \begin{gathered}
 432y(y+2)^3(3y+2)^3(3y+4),\\
 48y(y+2)^2(3y+2)(3y+4)(21y^3+142y^2+188y+72).
 \end{gathered}
\]
For \(y\) they are
\[
 \begin{gathered}
 55296(x+1)^3(5x+3),\qquad
 3072(x+1)(370x^3+1262x^2+1467x+567),\\
 256(2363x^4+13872x^3+31401x^2+31590x+11826),\\
 1728(x+3)(21x^3+154x^2+306x+189),\qquad 648(x+3)^4 .
 \end{gathered}
\]
All are positive. Hence the ratios \(N_i/D_i\) are strictly decreasing, and pairing coefficients in \(N'D-ND'\) gives strictly negative derivatives.

Both \(2d/(d+3)\) and \(2^{-1-2/d}\) increase strictly in \(d\). Therefore the limiting constants \(F_d=F(2d/(d+3),2^{-1-2/d})\) are strictly decreasing in the positive integer dimension, including \(d=1\). The statistic (I27) extends analytically to \(e=0\) by (I26), and at \((e,\gamma)=(0,0)\) its value is \(F_d\) with
\[
                    \partial_\gamma\mathcal I
                        =2a_2a_3\,\partial_A F(A,s)\ne0.
\]
The \(O(\gamma^2)\) remainder in (I25) is important for this derivative. The map \((e,\gamma)\mapsto(\sqrt{V_*},\mathcal I)\), using the positive leading square root analytically multiplied by \(e\), has first derivative row \((\sqrt V,0)\) there. It is locally invertible. Shrink each window to keep \(\mathcal I\) within one third of the distance of its \(F_d\) from the nearest neighboring constant, and use the local inverse at that dimension. As in UA, the implicit analytic calculation is valid on the full neighborhood even though the proved sensor family for the density conclusions is restricted.

Thus \(d\) and both sensor coefficients are recovered. The critical calibration of \(r\) is unique in the local branch. The recovered parameters specify the word probabilities by the symmetric letters in UJ and UA. The corresponding least smooth dimension is \(d\), the directed minimum under stationary concentration is one and the reversible minimum without concentration is two by [UJ §§7 and 10](universality.md). In particular the one-coordinate data distinguish a minimum four-dimensional sphere from the other spheres. They do not supply a complete inverse for arbitrary operators external to this family.

The tests need only the moment asymptotics of the scalar law. There is no reference chart, grid origin, identified code, conditional sign, second chart, or variation of sensor parameters in the protocol. The new ingredient beyond the leading Brownian fluctuations is the third pressure derivative paired with the heaviest exponent. The latter divided by the square root of the variance alone need not give a monotone signature across all sphere dimensions.

## 9. Why bounded tail comparability is enough for the inverse

Here is a transfer argument which avoids requiring the exact ordinary constant of DT in a new sensor family. It will be applied to the Jacobi class and the mixed sensor. Assume the all-chart bounds F47, F48–F49, F52 and the hard-measure restriction and first-prefix identities F68–F70, with their constants uniform over charts for the fixed experiment. Assume also almost-sure inversion for the prescribed chart on \(\nu\), already proved in UJ and UA. No inverse under the infinite length-reference measure is assumed.

**Lemma IC.** Every weak limit of \(t\,1_{\{f_p>t\}}dy\) has the form \(b\,\mu_p\), with \(c\le b\le C'\) almost surely for positive constants independent of the limit and the chart.

Write \(\Pi_y\) for the disintegration of the infinite input measure \(\Gamma^\infty\) over \(f_p(y)dy\). To obtain an input comparison first consider the joint measures
\[
               t1_{\{f_p>t\}}dy\,\delta_{\Pi_y}(d\pi).
\]
They have bounded total mass and compact ambient spaces. Let \(\xi\) be a subsequential limit and \(\vartheta\) its input barycenter, the integral of \(\pi\) against \(\xi\). For a clopen set \(E\) of inputs, a finite union of cylinders through depth \(l\), and any \(A\ge1\), we have
\[
                  \vartheta(E)\le C(1+A)\nu(E)+C e^{-A}.         \tag{I28}
\]
Put \(u=\log t\). Each member word \(w\) of the finite partition through \(l\), upon restriction, sees the field
\[
         f_{p,w}(y)=\frac{\nu[w]}{W_w(p)}
                       f_{\bar w p,g_w}((y-a_w)/W_w(p)),
               \qquad c\le g_w\le C .
\]

Specifically, using (DT2), which needs only F47, F52 and the first-hit cover, discard the lifted paths with \(|S_p-u|>A\) at cost \(C e^{-cA}\). On those retained stop at the first crossing of \(u-A-1\). It is later than \(l\) for large \(u\) since one-step increments are bounded. Each stopping word \(w'\) has restricted mass at most \(C(1+A)\nu[w']\) under \(\Gamma^{u+A}_p\), by the stopped formula F49 and the bounded remaining gap to the upper barrier. Summing the prefix-free family below \(E\) gives (I28) with \(e^{-cA}\) in place of \(e^{-A}\), equivalent after rescaling \(A\). By regular approximation this proves \(\vartheta\ll\nu\). This is the useful part of the F83 comparison.

Since the joint barycenter is supported on \(y=T_p(z)\) and \(\vartheta\ll\nu\), the exact inverse on the full-\(\nu\) set implies that \(\pi\) is a point mass \(\xi\)-almost everywhere. In particular \(P_w=\Pi_y[w]\) has only zero and one in the limiting distribution for each fixed \(w\). We now upgrade (I28) to two-sided bounded density, even on cylinders of arbitrarily large fixed depth.

On \(\{f_p>t\}\) the part \(P_w>1/2\) has \(f_{p,w}>t/2\). Applying F47 to the displayed restriction formula and bounded \(g_w\) gives
\[
                      \vartheta[w]\le C\nu[w].
\]
Conversely \(t|\{f_{p,w}>t\}|\ge c\nu[w]\) for large \(t\) at this fixed word, by the same formula and the lower bound on \(g_w\). If \(P_w\le\eta\) on this latter set then \(f_p>t/\eta\), costing \(O(\eta)\) by F47. For every fixed \(0<\eta<1\) the limiting mass with \(P_w>\eta\) is \(\vartheta[w]\), by convergence to point masses. Send \(\eta\downarrow0\) to get \(\vartheta[w]\ge c\nu[w]\). The constants are independent of the cylinder, and the cylinder algebra gives \(c\nu\le\vartheta\le C\nu\). Projecting gives IC.

Under a bi-Lipschitz change of the scalar coordinate with derivative bounds \(m,M\), compare the pulled-back upper tail directly to \(tm\,1_{\{f_p>tM\}}\) and \(tM\,1_{\{f_p>tm\}}\). Lemma IC on subsubsequences gives two-sided bounded equivalence to the original scalar probability in every cluster, also after normalizing by total mass. This proves the input comparison needed in IR. The stopping and exact-inverse steps in this lemma replace a more delicate asymptotic at a precise numerical threshold.

## 10. Transferring the required density estimates to sphere sensors

We verify the inputs of IC. The exact logarithmic-smoothing argument used to remove the last unknown tail constant in DT is unnecessary for this transfer. It suffices to establish [F §§14–16 and F68–F70](fourier.md). We give the details of the dependence on the sensor. All constants below are at one fixed instance of [UJ or UA](universality.md), with the indicated weakness margins.

### Survival and the localized Fourier estimate

The formulas (U11)–(U12) give uniform bounded distortion, reversibility, exponential conditional forgetting and a centered log-ratio cocycle with positive asymptotic variance. Relative widths and one-sign probabilities lie as close to \(1/2\) as required, after choosing the perturbation windows as in UA. For the actual perturbed chart these facts include the nonstationary initial row in (U28). The bounded forward martingale construction, fixed-block variance bound and Brownian exit embedding use only these hypotheses. In particular (F23) holds with both signs and the conditional elapsed times have the same formula (F41). The uniform exponential concentration for the elapsed time and width without a record test follows from the centered Hölder transfer bound and the conditional independent exit durations. These are all the inputs in the fixed-cylinder reflection squeeze (F49). Thus the hard limits, smooth finite approximants and (F48) hold with \(\kappa=v^{-1}\sqrt{2\chi/(\pi\log2)}\) and the current rates.

For the fine-scale estimate take the penalty \(b_n^0(t)=-2(t-n)_+\) of F §15. We detail the weighted extension of the heavy-cell test for these letters, since the unweighted logarithmic estimate alone does not imply the existence of \(f_p\).

1. The precursor selection AC8–AC13 has uniform positive exponents at the current parameters by UJ §§3–4 and UA §9.4. Replace the lower cutoff \(K/6\) on suffix lengths by \(d_0K\) of UJ §4 if necessary. The weighted estimate AC13 uses precisely the same trial bound at each candidate interval after lifting the initial event to its earlier ancestor cut. That trial estimate is supplied by U19, with the fixed initial restriction of UA §9.4 for actual short differing rows. All earlier and later cuts have the bounded multiplicity and bounded ratios used there. The same enlarged-cell counting works for \(3I\) by the proof of F31.
2. At a tested distance \(k\), put \(T=2^k\) and use the chosen parameter annulus of AC2. Given a cut word \(w\), the exact remaining cost is \(R_w\) plus the residual log likelihood under \(\nu(\cdot\mid w)\) divided by its width. Hence the formula (F29) holds identically. The bound
\[
                    P=C(1+k)^3/\sqrt{1+J-j}
\]
for the conditional probability of an enlarged survival event is unchanged with the zero-log penalty. It applies also after any prescribed fixed multiple of \(k\) further letters with adjusted constants, by the first fixed fraction survival test (F23). The power in the numerator can be replaced by \(C_a(1+j)^3\) in the polynomial allowance of F §15. The cost parameters \(a_w,R_w-y\) range over intervals of lengths \(O(1+k)\), or \(O_a(1+j)\) there. Freeze them in bins of width \(T^{-\xi}\), for a sufficiently small fixed \(\xi>0\).
3. All residual likelihood and width logs, uniformly over future lengths, have the required exponentially small variations. For likelihoods this is (U11). For widths use the geometric forgetting of each successive relative width after a common history and sum. For close angular parameters the same summation holds because line and plane coordinates control the chart in \(C^1\) at fixed strength by U13 or U30, and their subsequent normalized actions contract. In UA the actual row at length at least \(k\) differs additionally by \(O(b_0^k)\) from the reference plane, with \(b_0<1/2\) from §9.6 there. The same bound summed over all its later contractions is \(O(b_0^k)\). Thus the uniform error in the cutoff weight costs \(O(P T^{-\xi})\) in integrated mass upon decreasing \(\xi\). Replacing the actual scalar in the signed parent test by the reference scalar affects boundary intervals of radius \(C b_0^k\) around \(O(T)\) endpoints. The mass estimate is \(O(P T b_0^{\alpha k})\) for the ball exponent \(\alpha\) with \(2b_0^\alpha<1\) in UA §9.6. Indeed condition first through \(C'k\) digits so their hull is smaller than the boundary radius and use the conditional survival bound and the unrestricted ball estimate. This comparison can be done before the parameter bins, without multiplying that cost by their number.
4. The normalized surviving weights at the finer future boxes in AC4 have the form \(G(\max\{a,d'+H_n\})\) used in (F30). The proof of (F30) uses a near-one interval exponent only at scales \(\ge B^{-1}\), \(B\le T^{3\delta_0}\), under a submeasure whose probabilities on cylinders of length \(C'k\) are bounded by \(P\) times a constant times the original ones. This holds by step 2. The sorted sublevel estimate, dyadic division by the mass of the truncated submeasure, and differentiation in \(n\) use only its mass bound, bounded variation of the cutoff and the Lipschitz constant of \(b_n^0\). Thus the two factors of \(P\) survive in the squared estimate. The remaining argument uses (U18) for the free middle and (U19) for the angle average after the conditional box estimate, as in UJ §4, on the unweighted law. Shrink \(\xi\) below one quarter of this gain before summing the bins. The support variation from foregoing likelihood freezing has the positive exponent supplied by the forced common suffix in UJ §4; only positivity of this exponent is needed. The errors on the no-good-cut part of the signed test use cylinder charging and the same conditional survival bound from step 2.

These verifications give (F28), (F31) and (F32) with the zero-log penalty, including the polynomial allowance of F §15. The powers and the earlier ancestor indices can have different fixed constants from the cosine case. In particular the allowance has a fixed polynomial degree independent of the logarithmic stopping constant used next.

### From the signed test to a length field

For F50 split the tested positions by the gap to a fixed barrier \(a\), at height \(H=C_0\log(2+j)\). For the part at distance more than \(H\), the preceding signed estimate gives a polynomial times \(2^{-c\lfloor\beta H\rfloor}\) on heavy cells and a polynomial times \(e^{-3H/4}\) on the others, with \(\beta>0\) fixed small enough for the short precursor requirement. The ratio \(\sqrt{(1+J)/(1+J-j)}\le\sqrt{1+j}\) is absorbed by that polynomial. Now choose \(C_0\) sufficiently large. For the other part the proof of (F51) by splitting into thirds uses the two signs of survival, the small-frequency concentration of the centered cocycle, and reversibility of the width minor up to bounded distortion, all verified above. The sum at the end of F §15 uses the width concentration on the final \(O(J^{2/3})\) levels and \(O(1)\) repeated depth count there. Thus F50 holds. It gives \(L^1\) convergence at fixed barrier of the densities spread on terminal cells, including arbitrary translations and bounded log-mesh offsets.

The uniform-in-barrier excess test F52 uses the localized estimates above at the first half of the levels, where the residual survival normalization costs a bounded factor. The layer sums in (F53) are controlled by the occupation bound F54. Its concave test needs only bounded martingale steps and the fixed-block variance lower bound, so it applies here. The exponential penalties in the layer and suffix parameters absorb the same polynomial factors as above. Removing the barrier by the first-hit hulls costs at most \(9e^{-a}\) in length. This proves existence of the length field in measure with the tail and clipping estimates of F47. Neither an interval-support hypothesis nor the exact ordinary tail constant was used. Consistency and the full-input restriction formulas F68–F70 now follow by the stopped comparisons in F §23, using (U11) for the conditional likelihood. This proves the assumptions of IC.

If the scalar coordinate is changed by a bi-Lipschitz homeomorphism of the line, the length field transforms as \(F(h(x))=f_p(x)/|h'(x)|\) almost everywhere. For completeness the preimage of a small measured cell is an interval through the original point, of length comparable to the cell size. In a fixed neighborhood of a finite multiple of that size, cover every such interval from inside and outside using cells of mesh a fixed small fraction of the size. The finitely many cell densities, after the square-root normalization, converge jointly in length measure to \(f_p(x)\), by the translated-grid conclusion and continuity of translations in measure for the finite a.e. field. The relative uncovered length is arbitrarily small by taking the mesh fraction small. The ratio of the preimage length to the original measured cell length tends to \(1/|h'(x)|\) at every point of differentiability with nonzero derivative. This proves the transformation in measure. Applying IC proves the final assertion of IR. No extension of the stronger Bessel or hitting-time laws to a new sensor is needed for this conclusion.

## 11. Independent audit of the later sections of DT

I checked [DT §§5–8](density.md) including their use of the first-hit assignment, the conditional smoothing proof and [F §§14–28](fourier.md). I found no unresolved gap in these later DT arguments assuming the cited earlier estimates. The following points are relevant to the applications above.

* **Product tails.** For the last factor in DT13, on \(P\le t/R\) the error from the one-factor tail test is bounded by the uniform one-factor error above \(R\) times the truncated first moment of \(P\). The latter is \(O((\log t)^{k-1})\) by F95 at \(k-1\). At \(P>t/R\), multiplying the induction tail by \(t\) costs \(O_R((\log t)^{k-2})\). The difference between the truncation at \(t/R\) and clipping there is the threshold times the overflow probability, of the same lower order. Thus no independence of the Jacobian from the high factor is used. The weak joint convergence DT14 also handles graph tests when the chosen representative is continuous outside a \(\mu\)-null set. In the rough examples at even levels the values near the lower endpoint are clipped back up to \(m\); the retained error there is at most \(O(M/j)\). At odd levels \(J=M\) for \(m<z\le M\), so the strict inequality discards the boundary as needed.
* **The path multiplier in DT18.** Width-time interpolation makes the residual test times exactly \((t_l-\ell_w)_+\) after removing the known initial values and their constant offsets. On a common suffix, all residual endpoint costs and all widths differ by exponentially small amounts uniformly in the future length. This follows from summable conditional likelihood and child-width variations. Interpolation retains this estimate because the one-step slopes are bounded. The first-third freezing in AC4 only acts on the offset. The multiplier after the free middle has the additional residual time parameter \(n\) of F30. Its derivative in \(n\) is bounded uniformly, so the maximal estimate still applies to a common bounded multiplier on each sublevel. Earlier phases depending on the free middle itself have modulus one, which is sufficient since the estimate there is on the conditional squared modulus. The proof preserves the \(P^2\) factor, needed to pass from finite barriers to \(L^1\) approximation. One cannot drop either factor by bounding the surviving test only by one before applying AC4.
* **Stable conditional law.** The fixed finite reference in DT16 is justified by equality of all \(\Gamma^\infty\)'s under bounded differences of the prefix log ratios. Taking the smooth level sufficiently high makes its multiplier one on the common hard restriction. All approximations to \(H\) take place in one finite larger hard measure. The dyadic block coupling in F §24 supplies independent fresh Gaussian increments beyond each fixed dyadic cut. Therefore bounded cylinder tilts pass to the path limit, then all fixed \(L^1\) tests by density. The width law still holds under a fixed hard measure since the prefix likelihood is at most linear in the prefix length. Coarse cell indicators for a convergent sequence of charts have null limiting boundaries by projected absolute continuity. Uniform density approximation then allows arbitrary bounded **varying** output tests. DT17 is a length-mean conclusion on conditional expectations and is not an almost-everywhere pointwise convergence assertion in the fiber parameter.
* **The stopping limit DT21.** At fixed band cutoff, the accepted DT3 grid point precedes the near-top stop for large \(u\) since the prior maximum is still below \(u(1-\delta/2)\). Stopping a Lipschitz path test at the earlier grid point thus changes it by the Brownian first-passage modulus between levels \(1-2\delta\) and one, after ordinary-law domination and removal of unassigned paths. The smoothing block in DT11 costs \(O(\sqrt r)\) in this test, summed over disjoint first acceptances. The finite list is chosen only after the lower time, upper time and band width. This order keeps the shift approximation in DT9 at fixed grid size and the DT6 error controlled by \(\delta/\sqrt r\). For the monotone squeeze with \(Q_{u-h,h}\) the stopping test must still use the original \(u\), as specified in DT21. The band-tail costs remain small by changing the fixed cutoff by \(O(h)\).
* **Several posterior draws at one peak.** For a fixed upper cutoff the residual tests \(H_w\) are totally bounded on a single finite hard measure, for the reason in the proof of (I10). Other draws, after conditioning on the shared scalar, contribute bounded scalar tests. The one-copy DT16 comparison is uniform against them, so product tests may be replaced one factor at a time. The stopped-prefix contribution is summed against the probabilities of prefix-free first-hit words. The order of limits is needed, first \(u\to\infty\) at fixed cutoff, then removing the cutoff. Common-prefix agreement is forced below the hit by the accepted-grid argument. Agreement for a positive scaled time beyond it would require independent three-dimensional radii to be equal at a rational positive delay, a null event. This proves the endpoint identification in DT20.
* **The infinite future in DT22.** The F71 estimate with barrier \(u+B_0\) remains negligible after multiplying by the \(O(u^2)\) prefix count on compact scaled intervals at accuracy \(\eta u\). In a fixed residual hard measure, the F73 error \(O_x(i^{0.32})\) is eventually smaller than half the radius term by the almost-sure lower growth \(i^{0.46}\). The probability of a three-dimensional radius entering distance \(C u\) after \(A u^2\) is \(O(C/\sqrt A)\), by conditioning at \(A u^2\) and the harmonic hitting probability. This permits replacing the infinite future by an increasing compact window before passing to the limit. The replacement on all measured compact windows also uses tightness of their finite starting values, so a fixed sufficiently large \(C\) can be taken before \(A\to\infty\).

This audit uses the previously proved all-chart scalar threshold and the earlier Fourier estimates. The sharp Jacobian and inverse results in this chapter are separate deductions.
