# A single conditional distribution for arbitrary smooth sensors

There is a one-distribution inverse beyond the weak cosine model. It uses a chosen two-sided observation protocol. The conclusions about the source allow arbitrary smooth sensors, arbitrarily high bands, repeated Laplace eigenvalues and an unknown spectral clock. The extra protocol is explicit. It does not require identifying a particular noisy sign from a noisy sign trial.

The strongest geometric statement is [Theorem W](#5-positive-dimension-and-a-fully-unlabelled-inverse). Its input is a single positive-dimensional metric probability space with all point order discarded. Theorems U and V give a related ordered inverse with a source-independent random choice of protocol parameter available in V. Section 6 gives an obstruction for the ordinary unaugmented history fiber.

## 1. Experiment and theorem

Use the [smooth model of B1](sensors.md) on a closed connected weighted Riemannian manifold. The stationary step \(K=k(L)\) is positivity preserving, with \(k(0)=1\) and strictly decreasing positive eigenvalues on the distinct energies. The plus probability \(p\) is smooth, takes values in \([0,1]\), and is nonconstant. Let \(X_i\) be the stationary chain and \(S_i\in\{-1,+1\}\) its conditionally independent readings, with \(\Pr(S_i=+1\mid X_i)=p(X_i)\). The reversibility of the chain matters.

Let \(Y\) be the ordinary forecast \(\Pr(S_0=+1\mid S_{-1},S_{-2},\ldots)\). In fact it may be any variable measurable with respect to the earlier signs. In the opposite direction, observe the future signs at the **original unit separation** through independent binary symmetric channels:
\[
   \Pr(B_i=b\mid S_i=s)=\tfrac12(1+\delta_i b s),
       \qquad \delta_i=\exp(-A i^2),\quad i\ge1 .
\]
Let \(Z=\Pr(S_0=+1\mid B_1,B_2,\ldots)\). Use only one scalar probability law
\[
                           \mathcal L(Z\mid Y=y).                \tag{U1}
\]
In particular the value of \(Y\), any realized symbols, transition probabilities, and names of intervals in the support of (U1) need not be given. The conditioning variable is not among the arguments in the definition of \(Z\).

**Theorem U.** For every such model there is \(A_0<\infty\) such that for every \(A\ge A_0\), (U1) at almost every level determines \(A\) and the **entire stationary law of the uncorrupted signs**. The observation may be subjected to an unknown increasing bi-Lipschitz change of its real coordinate. It suffices even to retain the nested component probabilities and diameters, with the component tree extracted from the gaps as below in the undistorted coordinate. All steps of the inverse are limits of quantities defined by the supplied probability law.

Consequently the law (U1) gives the exact geometric conclusions of [B1](sensors.md) on its essentially separating class, including the minimal dimension, metric up to overall scale, probability density, sensor and clock on the visible spectrum. It determines the reduced operator model for every sensor. For a fixed heat step [I1–I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) include almost every sensor from every sufficiently high complete finite band. The one-patch conclusions of [B4](sensors.md) apply with the same hypotheses there.

The threshold in this first version can depend on the model. The observation channel is designed, and recovery from exact probabilities is ill-conditioned. In particular the theorem does not assert that the ordinary unmodified two-forecast law satisfies the same conclusion for arbitrary sensors.

## 2. Why every split is visible

Use real \(L^2\) with the stationary state probability. Put \(\beta=\int p\), \(f=p-\beta\), and \(h=2p-1\). On the centered space the norm of \(K\) is \(\rho_1<1\). Let \(\rho\) be the **largest eigenvalue represented in \(f\)**, and put \(d=\|\Pi_\rho f\|^2>0\). Thus \(0<\rho\le\rho_1\). No lower bound on the fraction of the energy of \(f\) in its leading eigenspace is imposed. For \(n\ge1\),
\[
            d\,\rho^n\le\langle f,K^n f\rangle
                       \le\|f\|_2^2\rho^n.                    \tag{U2}
\]

For a density \(1+v\), with \(v\) centered, write the centered update at step \(i\) as
\[
        U_{i,b}(v)=
          \frac{(1+b\delta_i h)(1+v)}
               {1+b\delta_i\langle h,1+v\rangle}-1 .
\]
Reversibility gives the finite forecast by starting at the remote end with \(v=0\) and applying \(KU_{i,b_i}\) in decreasing order of \(i\). The result \(v_0\) at time zero gives \(Z=\beta+\langle f,v_0\rangle\) for these finite data. On the centered unit ball,
\[
    \|U_{i,b}(v)-v\|_2\le C\delta_i,\qquad
    \|D U_{i,b}(v)-I\|\le C\delta_i
\]
by direct differentiation, for \(\delta_1\) small. The constants can be absolute since \(\|h\|_\infty\le1\). The iterates stay in this ball when \(\sum\delta_i\) is small. The residual input \(v_i\) before observing \(b_i\) has norm \(O(\sum_{j>i}\delta_j)=O(\delta_{i+1})\). Finite forecasts therefore converge uniformly on sign sequences. By martingale convergence their continuous limit is the required infinite forecast.

Consider two sequences first differing at index \(n\), the plus sequence first. At step \(n\) the difference of the two centered updates before applying \(K\) is
\[
       4\delta_n f+O_{L^2}(\delta_n^2+\delta_{n+1}).
\]
Indeed at zero the difference equals \(4\delta_n f/(1-\delta_n^2\langle h,1\rangle^2)\). For the common preceding symbols the exact secant is a product of operators \(K(I+E_i)\), where \(E_i\) is the integral of the derivative error along the segment and \(\|E_i\|\le C\delta_i\). Thus the leading term in the difference of forecasts divided by \(4\delta_n\) is
\[
          \langle f,K(I+E_1)\cdots K(I+E_{n-1})K f\rangle .
\]
Replace the \(I+E_j\) by \(I\) starting at \(j=n-1\) and moving downwards. At the replacement at \(j\), the entire right tail is already \(K^{n-j}f\); its norm is at most \(\rho^{n-j}\|f\|_2\). The product up through the \(j\)-th \(K\) costs at most \(C\rho_1^j\). Hence, including the original error at the split, the difference from \(\langle f,K^n f\rangle\) is at most
\[
          C_f\rho^n\left[
              \sum_{j<n}\delta_j(\rho_1/\rho)^j
             +(\delta_n+\delta_{n+1}/\delta_n)(\rho_1/\rho)^n
                    \right].                                    \tag{U3}
\]
The bracket tends to zero as \(A\to\infty\) **uniformly in \(n\)**. Take \(A\) large enough to make this relative cost at most \(d/2\). Thus the forecast is strictly increasing in lexicographic order and every first split at \(n\) has separation
\[
                              \asymp \delta_n\rho^n .           \tag{U4}
\]
In particular no simple first eigenvalue or first-eigenspace overlap assumption has entered. Replacing the entire product by a crude bound involving \(\rho_1^n\) would lose exactly this feature.

## 3. Identifying addresses, the original law, and the conditioning level

Given any realization of the hidden signs, a specified word of corrupted observations has probability between \(2^{-n}\prod_{i\le n}(1-\delta_i)\) and \(2^{-n}\prod_{i\le n}(1+\delta_i)\). Both products converge to positive finite limits. The conditional law given \(Y\) thus has full support on the noisy binary space, simultaneously for all finite words almost surely. Its image support under \(Z\) is the whole compact forecast set, independently of the level. In the large-\(A\) case the strict ordering and continuity identify this set with a Cantor space.

Every gap in the convex hull of the support comes from one pair of adjacent binary histories \(w-+^\infty,w+-^\infty\). At split position \(n=1+|w|\) there are exactly \(2^{n-1}\) gaps, all of lengths comparable to \(d_n=\delta_n\rho^n\). Since \(d_{n+1}/d_n\to0\), the following operations work even if an unknown increasing bi-Lipschitz change of coordinate disrupts the first levels completely.

* Remove the \(2^n-1\) largest gaps. For all sufficiently large \(n\), the resulting ordered pieces of the support are exactly the depth-\(n\) cylinders. Indeed every gap up to that depth is eventually larger than every remaining one. The finitely many initially disrupted gaps have a positive minimum length.
* For fixed \(k\), sum consecutive groups of \(2^{n-k}\) piece masses in their order. These are eventually the exact conditional word probabilities of length \(k\), without any supplied symbol cut or estimate of the distortion.
* If \(D_n\) is the length of the \(2^{n-1}\)-st largest gap, then
\[
           A=\lim_n\frac{-\log D_n}{n^2},\qquad
           \log\rho=\lim_n\frac{\log D_n+A n^2}{n}.
\]

For the original length-\(k\) signs, the probability vector conditional on \(Y=y\) was multiplied by the tensor product of \(k\) binary channel matrices. Each matrix has eigenvalues \(1,\delta_i>0\). Invert this finite matrix separately for every \(k\). This uses exact conditional **probabilities**, without asserting samplewise recovery of a hidden bit through a noisy channel.

These vectors recover the stationary law even though we have only one conditional level. For a future word \(w\), let \(H_w(x)\in[0,1]\) be the probability of that word starting at time zero conditional on \(X_0=x\). Then
\[
  \left\|\Pr(S_{j:j+|w|-1}=w\mid Y)-\Pr(S_{0:|w|-1}=w)\right\|_2
       \le \|K^j(H_w-\textstyle\int H_w)\|_2\le \rho_1^j
                    \quad(j\ge1).
\]
This follows by the Markov property and conditional Jensen. Summability and countability give convergence at one common typical level for every word. This proves Theorem U.

**The conditioning value.** If \(Y\) is the stated past forecast, the same reconstruction identifies \(y\) itself. Write \(b_i(y)=\Pr(S_i=+1\mid Y=y)\), known for \(i\ge1\). Then
\[
             y=\lim_{m\to\infty}\sum_{i=1}^m
                         (-1)^{i+1}\binom mi b_i(y).             \tag{U5}
\]
Indeed \([I-(I-K)^m]p\to p\) uniformly. The multipliers of the error are \((1-k(\lambda))^m\), bounded by one and tending to zero at each energy. Dominated convergence in every Laplacian graph norm of the smooth \(p\), followed by Sobolev embedding, proves the asserted uniform convergence. Conditioning on the past gives (U5). The formula needs only positive-time readings, including when the spectral step has no bounded inverse.

**The conditional state.** On a fully reached model the distribution of \(X_0\) given that same level is determined as well. The future probabilities give its integrals against all reached words \(K^{a_1}M_p K^{a_2}\cdots M_p1\) with \(a_i\ge1\). The uniform closure of their span and \(1\) contains every spectral projection of every such word. Indeed each step eigenvalue is isolated on the closed step spectrum, so approximate its indicator there by polynomials and apply the approximation in a high Laplacian graph norm of the smooth word. Further nonnegative powers of \(K\) preserve the word span. The projections span each finite-dimensional eigenspace by full reachability. Finite sums of eigenfunctions are uniformly dense in continuous functions by smooth approximation and Sobolev embedding. The integrals therefore identify a unique probability, without presuming a density for the conditional state.

For an essentially separating sensor the identified state law lives on the minimal weighted manifold in the units of [B1](sensors.md). An invisible product factor with a pulled-back sensor cannot in general be inferred, since it changes neither the original sign process nor this experiment.

## 4. Removing the source-dependent threshold

**Theorem V.** For each fixed source as in U, all \(A>0\) outside an exceptional set of Hausdorff dimension zero give the following inverse from (U1).

1. Even with an unknown bi-Lipschitz change of output coordinate, the conditional distribution determines \(A\), the leading visible step eigenvalue \(\rho\) and the whole uncorrupted stationary law up to a simultaneous interchange of the signs.
2. With the original probability coordinate the stationary law is determined with its orientation. If \(Y\) was the ordinary earlier forecast, the conditioning level is determined as well. The conclusions on the source and the conditional state in §3 apply.

The quantifier is for each model and then almost every protocol parameter. Thus one continuous random choice of \(A\) works for any fixed model without a precomputed noise threshold. The exceptional set is not asserted common to an uncountable class of sources.

### 4.1. A nonvanishing coefficient for sufficiently deep splits

Put \(Z_A(b)=\Pr(S_0=+1\mid B=b)\) in the continuous version defined by finite limits. For every compact interval \(I\subset(0,\infty)\), the functions \(Z_A(b)\) are holomorphic and uniformly bounded on a common complex neighborhood of \(I\). Indeed the formula
\[
             Z_A(b)=
       \frac{\mathbb E[{\bf1}_{S_0=+1}\prod_{i\ge1}(1+\delta_i b_iS_i)]}
                  {\mathbb E[\prod_{i\ge1}(1+\delta_i b_i S_i)]}
\]
has locally uniformly convergent products and real denominator at least \(\prod_i(1-\delta_i)>0\). Truncation after \(n\) costs \(O_I(e^{-c_I n^2})\) uniformly there, with the neighborhood shrunk as needed.

Write \(v_i(A,b)\) for the centered input density just before step \(i\) from its older-indexed tail \(b_{i+1},b_{i+2},\ldots\). Equivalently \(1+v_i\) is the normalized conditional expectation of the tail product given \(X_i\). These functions are holomorphic into \(L^\infty\) with the same bounds, and \(v_i=O_I(\sum_{j>i}|\delta_j|)\). Define on the complex centered space
\[
        E_i=D U_{i,b_i}(v_i)-I_{\rm op},\qquad
        T_j=K(I_{\rm op}+E_1)\cdots K(I_{\rm op}+E_j),\qquad
        T_0=I_{\rm op}.
\]
The denominator at a real update is at least \(1-\delta_i\); more generally it is the ratio of the two successive normalized tail-product integrals. Thus denominators stay uniformly nonzero on a smaller neighborhood. The norm estimates
\[
        \|E_i\|\le C_I|\delta_i|,\qquad
        \|T_j\|\le C_I\rho_1^j
\]
follow from direct differentiation. The Lipschitz dependence of \(E_i\) on its centered input costs \(C_I|\delta_i|\) on the bounded real segments needed below, and likewise for inputs from nearby complex parameters by subtracting the rational expressions.

Let \(f_\rho=\Pi_\rho f\), with the same \(\rho,d\) as in §2. Use the complex bilinear extension of the real inner product. Define
\[
          \Theta_A(b)=d+
             \sum_{i\ge1}\rho^{-i}
                   \langle f,T_{i-1} K E_i f_\rho\rangle .       \tag{V1}
\]
This is locally uniformly analytic since the \(i\)-th term is bounded by \(C_I(\rho_1/\rho)^i|\delta_i|\). It tends uniformly to \(d>0\) as \(A\to\infty\). Histories sharing their first \(n\) symbols give values differing by at most \(C_I e^{-c_I n^2}\). To check this for \(i\le n\), the two tail-product formulas at \(i\) differ by \(O_I(e^{-c_I n^2})\). The corresponding \(E_i\)'s differ by that bound times \(C_I|\delta_i|\). Telescoping \(T_j\) for \(j\le n\) costs \(O_I(\rho_1^j e^{-c_I n^2})\). The rest is the tail bound on the series itself.

The important claim is the following uniform asymptotic for two codes splitting at \(n\), with the plus code first:
\[
       Z_A(b)-Z_A(b')=
                     4\delta_n\rho^n(\Theta_A(b)+o_I(1)).
 \tag{V2}
\]
It requires care for small \(A\). The last error in (U3) need not tend to zero in that case.

To prove (V2), let \(Z_A^{(n)}\) use the first \(n\) signs only. Appending the \(n\)-th observation to the previous \(n-1\) changes the centered update at that site from zero to exactly
\[
               \frac{2 b_n\delta_n}{1+b_n\delta_n(2\beta-1)} f .
\]
Use the exact derivative averages on the preceding segments, denoting the corresponding operators by \(\widetilde E_i,\widetilde T_i\). Both ends of each segment are finite tail-product inputs, so \(\|\widetilde E_i-E_i\|\le C_I|\delta_i|\delta_n\) for \(i<n\) on the real interval \(I\). The normalized coefficient of this increment, after removing the displayed scalar and \(\rho^n\), is
\[
\begin{split}
  \rho^{-n}\langle f,\widetilde T_{n-1}Kf\rangle
   &=\langle f,\rho^{-n}K^n f\rangle\\
   &\quad+\sum_{i<n}\rho^{-i}
       \langle f,\widetilde T_{i-1}K\widetilde E_i
                        (\rho^{-(n-i)}K^{n-i}f)\rangle .
\end{split}
\]
The parenthesized vector has norm at most \(\|f\|_2\) and converges to \(f_\rho\) as \(n-i\to\infty\). The same summable majorant as in (V1) gives uniform convergence of this expression to \(\Theta_A(b)\), by first fixing a finite cutoff in \(i\). In particular all increments are \(O_I(\delta_n\rho^n)\). Summing the later increments now costs \(O_I(\delta_{n+1}\rho^{n+1})=o_I(\delta_n\rho^n)\), without any factor \((\rho_1/\rho)^n\). Subtract the two leading increments and use the common-prefix continuity of (V1). This proves (V2).

### 4.2. Simultaneous analytic noncollision

We use a short analytic covering fact. Suppose a compact family of real-valued analytic functions on a compact interval extends continuously in the family parameter into the continuous holomorphic functions on a common closed complex neighborhood. Suppose none is identically zero. If there are \(O(e^{Cn})\) representatives at uniform error \(e^{-c n^2}\) on the interval, the union of the real zero sets has Hausdorff dimension zero.

Indeed at each point and family member some derivative of finite order, possibly zero, is nonzero. Compactness gives finitely many product neighborhoods on each of which one derivative of order at most \(M\) is bounded away from zero. For each representative restrict to the corresponding finitely many intervals. Where the chosen order is zero the small sublevel is empty. Where it is \(j>0\), the sublevel \(|g|\le r\) is covered by at most \(j\) intervals of length \(O(r^{1/j})\). Otherwise \(j+1\) suitably separated points in that sublevel contradict the lower derivative bound by the divided-difference mean value theorem. Thus the sublevels at \(r=e^{-cn^2}\) cover the union of zero sets with vanishing total cost for every positive power of diameter.

Apply this first to \(\Theta_A(b)\), which is nonzero for large \(A\) for every \(b\). For each fixed \(k\) apply it also to \(Z_A(b)-Z_A(b')\) restricted to pairs first splitting at \(k\). This is a compact family, no member identically zero by (U4). In both applications prefix representatives give the required nets by the superexponential bounds. Exhaust \(A>0\) by compact intervals and take the countable union over \(k\). Outside a dimension-zero exceptional set, \(Z_A\) is injective everywhere and \(\min_b|\Theta_A(b)|>0\) by compactness.

### 4.3. Recovering signs from the eventual order

Fix a good \(A\). On every cylinder of some common finite depth \(k_0\), \(\Theta_A\) has constant sign and (V2) orders all deeper branches by that sign. Their first-split distances have the uniform comparison (U4). Different depth-\(k_0\) images are disjoint compact sets with positive distances between them. Even if their convex hulls interlace, every sufficiently deep level has pairwise disjoint hulls. Within a depth-\(k_0\) piece use its strict order, and for different pieces use the shrinking diameters and their fixed positive separation. At all large \(n\), the gap sorting procedure of §3 therefore gives the unordered depth-\(n\) cylinders, and gives \(A,\rho\) by the same limits. Inside each sufficiently deep piece the order of all descendants is either the binary order or its reversal, consistently on the whole piece. Bi-Lipschitz distortion on the line that preserves order or reverses it respects this assertion. More generally for a bi-Lipschitz map defined only on the Cantor set, local left-right flips need not be consistent, so the ordered-coordinate hypothesis here means a change of coordinate on the ambient interval.

Choose the leftmost piece at depth \(n\). For all sufficiently large \(n\) these pieces are nested inside one common depth-\(k_0\) piece. Using the normalized probabilities of their descendants in the supplied order, recover the tail law of the noisy signs by summing consecutive groups as in §3. It is conditional now on \(Y=y\) and a fixed finite noisy prefix. It has one common possible sign reversal. This reversal commutes with every binary channel. Invert the matrices for indices \(n+1,n+2,\ldots\) on each finite block of tail signs. The stationary limit under the resulting law is the true stationary process or its reversal of sign names. Indeed the same conditional mixing bound as in §3 applies after this finite prefix at time \(n\). All the comparisons hold outside a common null set over the countably many choices of prefix. Taking \(n\to\infty\) eliminates the need to know the first valid depth, since the sign orientation is eventually fixed on the selected branch.

### 4.4. The calibrated support detects reflection

It remains to distinguish a stationary history law from the law with every sign reversed when the actual output probability coordinate is given. Each candidate law itself computes the map \(Z_A\) by the product formula in §4.1. The sign-reversed law gives \(1-Z_A(-b)\). Thus one need only exclude an accidental reflection symmetry of the output support at parameters where the sign law is asymmetric.

Suppose for each fixed \(b\) there exists \(b'\) with \(Z_A(b)+Z_A(b')=1\) identically in \(A>0\). At every sufficiently large \(A\), (U3) and (U4) order all signs increasingly and separate each sibling gap from every deeper gap by a strict size inequality. Indeed the constants there are uniform in all sufficiently large \(A\) and \(d_{n+1}/d_n\le e^{-3A}\). The assumed symmetry of the support therefore reflects the two children at the largest gap and recursively interchanges all signs. Consequently \(Z_A(b)+Z_A(-b)=1\) for every \(b\) and all sufficiently large \(A\).

Let \(t=e^{-A}\), and put
\[
   G(b,t)=\mathbb E[S_0\prod_{i\ge1}(1+t^{i^2} b_i S_i)],
   \qquad D(b,t)=\mathbb E[\prod_{i\ge1}(1+t^{i^2} b_i S_i)].
\]
The symmetry says \(G(b,t)D(-b,t)+G(-b,t)D(b,t)=0\). If the stationary sign law is asymmetric, some finite odd sign moment is nonzero, since products of signs form a basis on each finite cube. Translate its smallest index to zero and choose such a set \(\{0\}\cup J\) minimizing \(w=\sum_{i\in J}i^2\). In the expansion of \(D\) every nonzero odd moment has strictly greater weight than \(w\), since its indices start at a positive integer. In \(G\) every term even in \(b\) has weight at least \(w\) unless its coefficient vanishes. At degree \(w\) in \(t\) the symmetry identity thus gives twice the even terms of \(G\) at that degree. Distinct subsets give distinct sign monomials even for equal weights. Their linear independence contradicts the chosen nonzero coefficient. All expansions converge absolutely for \(|t|<1\). This proves that the assumed identities force symmetry of the stationary law.

Therefore if the sign law is asymmetric there is a fixed \(b\) for which no \(b'\) gives such an analytic identity. Apply the covering fact of §4.2 to \(Z_A(b)+Z_A(b')-1\) as \(b'\) varies. Outside a further set of Hausdorff dimension zero the support is asymmetric, so the observed support selects the correct candidate. If the law is symmetric the two candidates already agree. In either case the recovered law and \(A\) now give the true injective coding map. Its continuous inverse on its compact image restores the whole noisy conditional law, including the early signs. Apply §3 once more to obtain the conditioning level and, under full reachability, the conditional state. This completes Theorem V.

## 5. Positive dimension and a fully unlabelled inverse

Here the protocol admits a stronger geometric conclusion. Use instead
\[
                 \delta_i=q^i,\qquad 0<q<1 .
\]
Keep exactly the same scalar readings \(Y,Z\) and (U1). Give the observer only the metric probability space of this conditional distribution, up to **arbitrary measure-preserving bi-Lipschitz equivalence**. The order of its points on the line is discarded. The numerical value of \(q\) is unknown.

**Theorem W.** For every nonconstant smooth sensor and clock in §1 there is \(q_0>0\) such that for \(0<q<q_0\), at almost every conditioning value:

1. The observed probability is Ahlfors regular of dimension
   \[
                        d_*=\frac{\log 2}{-\log(q\rho)}>0 ,
   \]
   where \(\rho\) is the largest step eigenvalue seen by the centered sensor. The stationary sign entropy need not equal \(\log2\).
2. This single unlabelled metric probability space determines \(q,\rho\) and the entire stationary uncorrupted sign law up to global sign exchange. It therefore determines the minimal smooth realization under the hypotheses of [B1](sensors.md), including higher-band separating sensors. No simplicity hypothesis is imposed.

More precisely, any two experiments in this range whose conditional metric probabilities are measure-preservingly bi-Lipschitz equivalent at their respective typical levels have the same \(q,\rho\) and equal stationary laws up to sign exchange. The regular exponent alone is insufficient. Even the unweighted metric supports are bi-Lipschitz whenever \(q\rho\) agrees, by the proof below. The sign ambiguity is genuine, since replacing \(p\) by \(1-p\) and reversing the signs reflects the two probability coordinates.

### 5.1. Regularity of the conditional Cantor set

Choose \(q_0<1/10\), also smaller than \(\rho\). In the finite increment calculation of §4.1, real secants obey \(\|\widetilde E_i\|\le C q^i\). Comparing the coefficient of the last observation to its undisturbed value gives
\[
  \left|\rho^{-n}\langle f,\widetilde T_{n-1}Kf\rangle
                 -\rho^{-n}\langle f,K^n f\rangle\right|
            \le C_f \sum_{i\ge1}(q\rho_1/\rho)^i .
\]
Choose \(q_0\) sufficiently small to make this at most \(d/2\) in the notation of (U2). It follows that the increment \(Z^{(n)}-Z^{(n-1)}\) has sign \(b_n\) and magnitude between \(c_f(q\rho)^n\) and \(C_f'(q\rho)^n\), uniformly in \(n\) and the prefix. Decrease \(q_0\) again to make all later increments together smaller than half the lower bound. Then the order is strictly increasing, and the distance for a split at \(n\) is comparable to \((q\rho)^n\). Thus the coding is bi-Lipschitz for the homogeneous binary ultrametric with contraction \(\lambda=q\rho\).

Write \(\tau\) for the fair product probability on the address space and \(\mu_y\) for the conditional law of the noisy future given \(Y=y\). Its continuous density relative to \(\tau\) is
\[
          H_y(b)=
             \mathbb E\!\left[\prod_{i\ge1}(1+q^i b_i S_i)
                                  \ \middle|\ Y=y\right] .       \tag{W1}
\]
Use a regular conditional law of the hidden trajectory and signs, so that this identity, first at finite lengths, gives a common version for all \(b\) by uniform convergence. The density lies between \(\prod_i(1-q^i)\) and \(\prod_i(1+q^i)\). Both bounds are uniform for \(q<1/10\), and the ratio of the common upper to common lower bound is strictly less than two. Consequently the conditional cylinders have masses comparable to \(2^{-n}\), proving Ahlfors regularity. The observed probability on the line is the image of \(\mu_y\) by the coding.

### 5.2. A fair reference recovered without point order

Suppose \(h\) identifies two conditional spaces, written in their own address coordinates. Their regular dimensions must agree, so both homogeneous metrics have the same \(\lambda\). Let \(H,H'\) be the densities in (W1), with primes for the second model. Then
\[
                   H(b)=H'(h b),\qquad h_*\tau=\tau'.           \tag{W2}
\]
To see this, take the length-\(n\) cylinder \(C_n\) through \(b\). The inverse Lipschitz bound ensures that \(h(C_n)\) is a union of cylinders of length \(n+k\) for a fixed integer \(k\) independent of \(n,b\): its distance from the image of the complement is at least a constant times \(\lambda^n\). Thus \(\tau'(h(C_n))/\tau(C_n)\) is an integer multiple of \(2^{-k}\). By preservation of the observed measure, continuity of the densities and shrinking diameters, these ratios converge to \(H(b)/H'(h b)\). This is therefore a positive dyadic rational. The inverse argument shows its reciprocal is also dyadic, so it is an integral power of two. The uniform density bounds place it strictly between \(1/2\) and \(2\). It equals one at every point, which gives both assertions of (W2). A bi-Lipschitz identification given only on full-measure subsets extends to the supports by completion.

### 5.3. The density induces an order on a dense open set

We show that on a dense union of cylinders \(H_y\) is locally strictly monotone for lexicographic order. This applies also to unbiased sensors, where the first-order test by the mean vanishes.

Write \(g=2p-1\), \(m=\int g\), \(D_j(b)=\prod_{i\le j}(1+q^i b_i S_i)\) with \(D_0=1\). The increment in the partial expectations defining (W1) is
\[
        q^n b_n A_{n,y}(b),\qquad
        A_{n,y}(b)=\mathbb E[S_nD_{n-1}(b)\mid Y=y] .
\]
If \(m\ne0\), the coefficients \(A_{n,y}\) converge uniformly in \(b\) to \(m H_y(b)\). Indeed truncate the product at a fixed \(l\) at a cost \(O(q^{l+1})\) and use uniform convergence \(K^{n-l}g\to m\) by smoothness, followed by \(l\to\infty\).

If \(m=0\), set \(g_\rho=\Pi_\rho g\ne0\). We have uniform convergence \(\rho^{-l}K^l g\to g_\rho\), since it holds in every graph norm of \(L\) by spectral expansion. Use
\(D_{n-1}=1+\sum_{j<n}q^j b_j S_j D_{j-1}\), with \(j\ge1\), and condition at the last selected index. Uniformly in \(b\),
\[
 \begin{split}
      \rho^{-n}A_{n,y}(b)&\longrightarrow C_y(b),\\
      C_y(b)&=\mathbb E[g_\rho(X_0)\mid Y=y]\\
        &\quad+\sum_{j\ge1}(q/\rho)^j b_j
        \mathbb E[S_j g_\rho(X_j)D_{j-1}(b)\mid Y=y].
 \end{split}                                                    \tag{W3}
\]
The geometric majorant is summable because \(q<\rho\). The formulas require only countably many finite conditional identities, and the uniform bounds allow any common typical \(y\).

The continuous function \(C_y\) cannot vanish identically on any cylinder. Fix the first \(l\) symbols and integrate \(b_j C_y(b)\) over the independent fair remaining signs, for \(j>l\). Divided by \((q/\rho)^j\), this coefficient equals
\[
  \mathbb E[S_j g_\rho(X_j)D_l(b)\mid Y=y]
   =\mathbb E[(K^{j-l}(g g_\rho))(X_l)D_l(b)\mid Y=y].
\]
Terms with larger index in (W3) disappear by averaging their last sign. As \(j\to\infty\), the displayed quantity tends to
\(\|g_\rho\|_2^2\,\mathbb E[D_l(b)\mid Y=y]>0\) by uniform convergence of the smooth product under \(K^{j-l}\). This proves the claim even with an arbitrary conditional distribution of the initial hidden state.

In either case we have a continuous limiting coefficient nonzero on a dense open set, and the increments of \(H_y\) have form \(\xi^n b_n(C_y(b)+o(1))\) there, with \(\xi=q\rho\) in the balanced case and \(\xi=q,\ C_y=mH_y\) otherwise. At any point of nonvanishing, take a small cylinder on which the coefficient stays of one sign and its maximum absolute value is less than twice its minimum. Shrink the cylinder further to control the uniform error in all subsequent increments. Since \(\xi<1/10\), the term at a first disagreement dominates both later tails. This yields the desired strict local order, with either orientation allowed.

### 5.4. Alignment and channel calibration

Intersect the dense open sets of §5.3 using \(h\). There is a cylinder in the first space on which \(H\) is strictly monotone, with image inside a cylinder on which \(H'\) is strictly monotone. By (W2), \(h\) preserves or reverses order on this first cylinder. Its image is a finite union of cylinders at some common depth \(k\) at least that of the chosen cylinder. Each image cylinder in this union has preimage an ordered clopen interval of fair mass \(2^{-k}\). In their order these intervals partition the chosen initial cylinder, so they are precisely its depth-\(k\) subcylinders. Indeed ordered clopen intervals are finite consecutive unions at a common finer level; their lengths and starting endpoint inside the parent prescribe the cuts uniquely. Recursing by equal fair halves gives finite words \(w,w'\) of **the same length** \(k\) and a fixed sign \(\omega\) such that
\[
                           h(wb)=w'(\omega b)
                                  \quad\text{for every tail } b .
\]
Thus on one matched pair of cylinders the conditional laws of the noisy tail signs agree up to a simultaneous reflection.

The unknown \(q\) is visible in this tail law. For \(i>k\),
\[
 \mathbb E[B_iB_{i+1}\mid Y=y,\ B_{1:k}=w]
       =q^{2i+1}\mathbb E[S_iS_{i+1}\mid Y=y,\ B_{1:k}=w].
 \tag{W4}
\]
The final conditional expectation tends to \(\langle g,Kg\rangle>0\) by the Markov property and uniform mixing on the smooth observable \(gKg\). Strict spectral positivity and \(g\ne0\) give the strict sign. The \(1/(2i+1)\)-th powers of the left side therefore recover \(q\); the adjacent product removes the orientation ambiguity. Both matched laws have the same \(q\), and the common regular dimension identifies \(\rho\).

Apply the inverse binary channel matrices after the matched prefix. The resulting laws of the genuine tail symbols, conditional on the respective earlier data, agree up to the one fixed sign exchange. By mixing, their remote block limits recover the stationary laws with that same convention. This completes W.

### What the construction adds

The known family of noisy probes supplies the hierarchical scale of the scalar support. The dynamics still enters in the visible eigenvalue and in the conditional masses. All positive gaps and the unit sampling time remain fixed. The use of a backward forecast leaves the conditioning event on the other side of the Markov cut. It need not provide a density for the state at that cut. The input is a single conditional distribution. Observation of exact probabilities is essential to the proposed deconvolution. For example, on a length-\(k\) block starting at one the smallest channel singular value is \(\prod_{i\le k}\delta_i\).

## 6. Why the ordinary unmarked fiber has no unrestricted inverse

Return to the ordinary forecast of one sign from the complete earlier sign history. Forget the names of the histories in its exact fiber, retaining their metric and posterior probability. Even among smooth separating sensors of arbitrarily high finite bandwidth this observation can be identical in **every dimension \(d\ge2\)**: all the fibers can be singletons. In particular separation of the source does not imply richness of the unmarked posterior fiber.

Take the flat rectangular \(d\)-torus with coordinates of period \(2\pi\), first metric radius \(L>1\) and other radii one. Divide by the free isometric involution
\[
           (x_1,x_2,x_3,\ldots)\longmapsto
                    (-x_1,x_2+\pi,x_3,\ldots).
\]
On the quotient the first positive eigenspace is simple, generated by \(\cos x_1\), since the sine at that frequency is excluded. Use a smooth \(0<p<1\) from a sufficiently high complete band that separates and has nonzero component along this eigenspace. Such choices follow from [I2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) after affine rescaling. Let \(e\) be the first unit eigenfunction oriented so \(b=\langle p,e\rangle>0\).

For the heat step at a fixed sufficiently large time, write \(\rho\) for the leading centered eigenvalue. Then \(K/\rho\) on centered functions is uniformly close in operator norm to the projection onto \(e\), by the next spectral gap. The centered updates with the ordinary signs are
\[
             F_s(v)=K\left(\frac{p_s(1+v)}
                              {\int p_s(1+v)}-1\right),
             \qquad p_+=p,\quad p_-=1-p .
\]
They contract an invariant ball of radius \(C\rho\) into itself by the bounded denominators and small centered norm. Uniformly there, with \(\beta=\int p\),
\[
             \rho^{-1}(F_+(v)-F_-(w))
                       =\frac{b}{\beta(1-\beta)}e+o(1).
\]
For each common sign the derivative divided by \(\rho\) is close to an operator taking values in the line of \(e\), with coefficient on \(e\) equal in the limit to
\[
            \frac{\int p_s e^2}{\int p_s}
                    -\left(\frac{\int p_s e}{\int p_s}\right)^2>0 .
\]
The strict inequality is the variance of a nonconstant function under an everywhere positive density. Thus for sufficiently large fixed time the narrow positive cone about \(e\) is preserved by both derivatives and by their segment averages. Choose it sufficiently narrow that pairing with \(p\) is strictly positive there. The first discrepancy gives a vector in the cone, every common update preserves it, and the scalar forecasts differ. Continuity and injectivity on compact histories prove the assertion about all fibers.

This obstruction concerns the unmarked fiber as a space. If instead an actual infinite history with its ordered sign names is supplied from a typical fiber, ordinary ergodicity and disintegration already recover all stationary frequencies almost surely. The metric inverse W dispenses with that information by using a different, fully specified experiment.
