# An entropy obstruction even for a singular visible measure

[Theorem J](smooth_joining.md) makes the unit-speed geodesic signal of the source a conditional mean of that of the target. Some competitors can be excluded using this condition even if they have greater dimension and their visible eigenstates occupy zero spectral density. We use only finite-alphabet Shannon entropies in the proof.

Use the notation of Theorem J and write \(T_Z=\Phi_Z^1\) for the time-one geodesic map, independent of the heat time used to acquire the data. For an invariant probability \(\eta\), set
\[
   h_\eta(T,\mathcal P)=\lim_{n\to\infty} n^{-1}
       H_\eta\left(\bigvee_{j=0}^{n-1}T^{-j}\mathcal P\right),
       \qquad h_\eta(T)=\sup_{\mathcal P}h_\eta(T,\mathcal P)
\]
over finite Borel partitions. Entropies use natural logarithms, and the limit exists by subadditivity. Write \(h_X=h_{m_X}(T_X)\). Assume that the family of functions \(f_t\), \(t\in\mathbb R\), separates points of \(S_X\). This holds by [Lemma JJ](smooth_rigidity.md) for generic source metrics in \(d\ge3\).

**Theorem JE.** If \(h_X>0\), then every visible limit \(\nu\) in Theorem J has positive \(h_\nu(T_Y)\), bounded below uniformly over the limits for a fixed competitor. In particular no target whose geodesic flow has zero entropy for every invariant measure can work, in any dimension. At equal dimensions even \(h_{m_Y}(T_Y)=0\) is an obstruction. If the leakage density \(\ell\) in (J5) is zero, then \(h_\nu(T_Y)\ge h_X\).

A quantitative form uses a \(p\)-cell source partition \(\mathcal P\), \(p\ge2\), and \(\delta>0\). Choose compact subsets \(K_i\) of its cells, jointly of measure at least \(1-\delta\). Choose finitely many times \(t_1,\ldots,t_r\) and \(a>0\) so that the images of any two distinct nonempty cores under \(F=(f_{t_i})_{i=1}^r\) are separated by more than \(4a\) in Euclidean distance. This follows by separation and a finite open subcover of the compact union of cross-cell pair sets. Take at least one time even when the separation condition is empty. Write \(H_2\) for binary entropy. For each positive integer \(k\) and any \(\epsilon\) with
\[
             \delta+\frac{r\ell}{k a^2}\le\epsilon\le1-1/p
\]
one has
\[
  h_{m_X}(T_X,\mathcal P)
       \ \le\ k h_\nu(T_Y)+H_2(\epsilon)+\epsilon\log(p-1).
                                                               \tag{E1}
\]
Thus a partition of positive entropy, small errors and a sufficiently large fixed \(k\) give the assertion since \(\ell\le\|g\|_\infty^2-1\). In equal dimensions one may instead use \(\ell\le s-1\) and replace \(h_\nu(T_Y)\) on the right by \(s h_{m_Y}(T_Y)\), giving a necessary inequality with only source parameters and the target's absolute volume and Liouville entropy.

**Proof.** Conditionally on \(z\in S_X\) draw \(k\) independent samples \(w_1,\ldots,w_k\) from the conditional law of \(\rho\) above \(z\). This probability on \(S_X\times S_Y^k\) is invariant under simultaneous time-one evolution. Indeed invariance of \(\rho\) and invertibility of \(T_X\) imply covariance of the conditional laws by uniqueness of disintegration, hence also of their products. Each target marginal is \(\nu\). Write \(G=(g_{t_i})_{i=1}^r\). The conditional mean of each \(G(w_j)\) is \(F(z)\). Conditional independence, (J5) and flow invariance give
\[
     \mathbf E\left\|k^{-1}\sum_{j=1}^kG(w_j)-F(z)\right\|^2
                              =\frac{r\ell}{k}.                 \tag{E2}
\]
Choose a finite quantization of the compact range of \(G\) with error strictly below \(a\), and let \(\mathcal Q\) be its partition of \(S_Y\). Estimate the source letter from the \(k\) target letters by taking their average quantized value and choosing the nearest compact core image. If \(z\) lies in a core and the unquantized average is within \(a\) of \(F(z)\), this recovers the cell. By (E2) the error probability is at most \(\delta+r\ell/(ka^2)\).

For the length-\(n\) source word and \(k\) target words, the entropy of the former is bounded by the joint entropy of the latter plus the conditional entropy of the source given the targets. The first term is at most \(k\) times the entropy of one target word. The conditional term is at most the sum over times of the uncertainty in that source letter given the corresponding target letters. At each time, first specify whether the estimate failed, then on failure choose among at most \(p-1\) other letters. This costs at most \(H_2(\epsilon)+\epsilon\log(p-1)\) by stationarity and monotonicity of this bound up to \(1-1/p\). Dividing by \(n\) and taking the entropy rates proves (E1), even with \(h_\nu(T_Y,\mathcal Q)\) in place of the full target entropy.

In equal dimensions (J3) writes \(m_Y=s^{-1}\nu+(1-s^{-1})\nu'\) with \(\nu'\) an invariant probability for \(s>1\). Concavity of each finite word entropy gives \(h_\nu(T_Y,\mathcal Q)\le s h_{m_Y}(T_Y,\mathcal Q)\), with equality when \(s=1\). Finally for \(\ell=0\) take \(k=1\) and arbitrarily small \(\delta=\epsilon>0\), then the supremum over \(\mathcal P\). \(\square\)

This argument uses repetitions of the **derived conditional law** to prove an entropy inequality. It neither assumes extra independent copies of the experimental data nor requests correlations of higher order. It excludes a higher-dimensional smooth competitor only under the stated entropy condition. A product realization with horizontal visible modes satisfies the bound because the horizontal geodesic motion already carries the source entropy.
