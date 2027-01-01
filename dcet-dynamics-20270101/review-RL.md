# Final check of RL1–RL2 and sharp nonattainment

The delayed-window argument in [review-light.md](review-light.md) works with its corrected \(3M+K\) horizon. In particular the two infima discussed there need not be minima. For each positive integer \(D\) there is a path-connected compactum of covering dimension \(D\) and a homeomorphism of entropy \(\log 2\) on which **both** infima fail to be attained. The upper bound \(D+h/a\) in (RL1) is sharp for every \(a>0\), even simultaneously for one initial metric.

## 1. Contact count and metric audit

I checked (RL1)–(RL2) together with the filter of [light.md, §2](light.md).

* The simultaneous residual choices have the correct order. The number of extra coordinates needed for the delayed tests is fixed by the finite comparison list and \(D\). Their particular values, the time delay and the periodic set do not need to be specified before taking the residual sections. The inverse used in (RL3) is an inverse on the periodic set only. The approximation there gives the required open neighborhood after the delay is chosen.
* In the first contact count use the stated horizon \(3M+K\). For an array starting at time \(t<K\), an averaging offset \(p<M\) and a window offset \(j<2M\), the largest queried index \(t+p+j\) is \(K+3M-3\). The time \(t+M\) lies in every corresponding window. Thus a jumping indicator has vanishing weight at its discontinuity, and an uncounted color has identically unit unnormalized score in all the needed windows. The two level clusters are disjoint. A repeated contact of the same test at two times in the outer or gate count would put the repeated state in \(Y\), where the required value of \(u\) is impossible. These facts justify adding the three counts before applying the common bound \(D\).
* Freezing the weights changes each inner entry by at most \(2K/M<\epsilon/2\). It keeps every forced binary answer exact because all colors then give the same answer. An inactive outer bit with a fractional value can simply be named zero when its gate is one. Only the active fractional outer bits, fractional gate entries and indicated color weights need real parameters. Remaining color weights follow from (RL8), with denominator at least one even at \(k=D\). Prefix sums, interpolation, minima, maxima and means give a uniform parameter Lipschitz bound. There is no need to record any time among the long delayed windows.
* At fixed weak order the \(Q\)-labels distinguish zero exactly. In one member of the length-\(N\) coarse join with those labels, any position where \(A\) is still ambiguous and \(Q>0\) satisfies (L5) for every candidate. Indeed the first comparison is within the fixed tolerance by the oscillation bound. Some contributing second comparison has \(g_i>-c/3\) by its forced-zero rule. The \(m\)-block count therefore bounds the number of such labels without specifying future positions in the join. For \(Q\) itself each threshold pattern in a residue class is a union of \(L\)-term intervals, so a block of length \(L\) has a complementary interval at most. This gives the required exponential count with the stated choice of \(L\).
* For zero-level contacts the separate delayed comparisons can use distinct nearby test coordinates. Their common extension before subtracting the ordered shifts keeps these tests ordered after a sufficiently small perturbation everywhere, including outside the periodic set. For \(D=0\) the single color requires no spacing condition. Thus the argument applies to the least zero-level bound itself.
* The limit metric requires only the selected subsequence of scales. With \(b=s>a\), the template errors, changes after stage \(s\), weights of later coordinates and the tail in time are all \(O(e^{-aN_s})\). The logarithmic covering bound divided by \(aN_s\) tends from above to \(D+h/a\). Neither an upper box estimate between these scales nor uniformity in \(a\) is being used. Conversely, the residual avoidance argument for a compatible Lipschitz metric of dimension \(s'<\infty\) gives \(D_*\le\lfloor s'\rfloor\). Infimizing (RL1) by sending \(a\) to infinity proves (RL2), with no assumption of attainment.

## 2. A lower bound with a full-dimensional family of fibers

Let \(q\ge2\) be integral, \(\Sigma=\{1,\ldots,q\}^{\mathbb Z}\) the two-sided full shift, \(h=\log q\). Suppose a compact metric system contains an invariant copy of
\[
               (\Sigma\times[0,1]^D,\ \sigma\times{\rm id}).
\]
For any compatible metric \(\rho\) making the whole map Lipschitz with finite constant \(L\), necessarily \(L>1\), and
\[
                  \dim_H(X,\rho)\ge D+\frac{h}{\log L}.           \tag{A}
\]
The restriction of \(\rho\) to that copy need not have product structure.

Indeed the closed sets for the different symbols at position zero in the copy have minimum separation \(\kappa>0\). Two sequences differing at position \(n\ge0\) must be at distance at least \(\kappa L^{-n}\), regardless of their cube coordinates. This precludes \(L\le1\) by compactness. Consequently projection to the nonnegative shift coordinates is Lipschitz into the one-sided shift with first-disagreement distance \(L^{-n}\).

In the copy let \(A_i,B_i\) be the two opposite faces for cube coordinate \(i\), with all symbolic coordinates allowed. Define
\[
                   g_i(x)=\frac{\rho(x,A_i)}
                               {\rho(x,A_i)+\rho(x,B_i)} .
\]
The distance functions are Lipschitz and the denominators bounded away from zero. On each fixed two-sided fiber \(\{z\}\times[0,1]^D\) the vector of \(g_i\)'s maps onto the entire standard cube. To see this for an interior target \(v\), take a Brouwer fixed point of the coordinatewise clamping to \([0,1]^D\) of \(u\mapsto u+v-g(z,u)\). The prescribed face values exclude boundary fixed points, so \(g(z,u)=v\). Compactness supplies the boundary values as well.

Together these coordinates give a Lipschitz surjection from the invariant copy to the one-sided shift times the ordinary \(D\)-cube with the maximum metric. A radius-\(r\) ball there has mass at most \(C r^{D+h/\log L}\) under uniform Bernoulli times Lebesgue measure, by the required common prefix. This proves (A). For \(D=0\) use only the projection.

## 3. Simultaneous sharpness on a connected compactum

For \(D\ge1\) use the cone \(F=(\Sigma\times[0,1])/(\Sigma\times\{0\})\) and put
\[
 X=F\times[0,1]^{D-1},\qquad
 T([z,t],y)=([\sigma z,t],y).
\]
This is a homeomorphism of a compact path-connected space. Its entropy is \(h\) by the factor from the shift times the identity and the invariant region \(t\ge1/2\). The latter is the copy required in (A). Its cube fibers show \(\dim_{\rm top}X\ge D\). For the opposite bound the metric below has upper box dimension at most \(D\) before discounting.

For \(z,z'\in\Sigma\) set
\[
 \gamma_0(z,z')=\sup_{j\in\mathbb Z} e^{-j^2}\,1_{\{z_j\ne z'_j\}},
 \qquad
 \gamma_a(z,z')=\sup_{j\in\mathbb Z}
 \begin{cases}
 e^{-aj}1_{\{z_j\ne z'_j\}},&j\ge0,\\
 e^{-j^2}1_{\{z_j\ne z'_j\}},&j<0
 \end{cases}
 \quad(a>0).
\]
Use the cone metric
\[
      c_\gamma([z,t],[z',t'])=|t-t'|+\min(t,t')\gamma(z,z')
\]
and take its maximum with the Euclidean cube distance on the remaining \(D-1\) coordinates. Write \(d_0\) for this metric using \(\gamma_0\), and \(\rho_a\) for the one using \(\gamma_a\). The cone triangle inequality follows by comparing at the smallest of the three radii. If the intermediate radius is the smallest, the extra radial length covers the possible angular shortfall since \(\gamma\le1\). The product-to-cone projection is Lipschitz.

At scale \(e^{-n}\) the shift with \(\gamma_0\) needs \(q^{O(\sqrt n)}\) cylinders, and the one with \(\gamma_a\) needs at most \(q^{n/a+O_a(\sqrt n+1)}\). Combining with a Euclidean mesh gives
\[
              \overline{\dim}_B(X,d_0)\le D,\qquad
              \overline{\dim}_B(X,\rho_a)\le D+h/a .
\]
Since \(\operatorname{Lip}_{\rho_a}T\le e^a\), (A) proves equality for \(\rho_a\) even in Hausdorff dimension.

In fact one base metric suffices. For \(j\ge0,\ n\ge0\),
\[
           e^{-an-(j-n)^2}=e^{-aj}\exp(a(j-n)-(j-n)^2)
                         \le e^{a^2/4} e^{-aj}.
\]
For \(j<0\) the left side is at most \(e^{-j^2}\). Thus
\[
          d_a=\sup_{n\ge0}e^{-an}d_0(T^n\cdot,T^n\cdot)
                          \le e^{a^2/4}\rho_a .
\]
Combining the upper box bound with (A) gives
\[
           \dim_H(X,d_a)=\dim_B(X,d_a)=D+h/a,\quad
                           \operatorname{Lip}_{d_a}T=e^a
                       \qquad\text{for every }a>0 .
\]
In particular the least contact bound is \(D\) by (RL2), also by the light-map result. The minimum dimension at any fixed Lipschitz cap \(e^a\) is attained and exactly \(D+h/a\). Allowing arbitrary finite Lipschitz constants gives infimum \(D\), never attained. Multiplying (A) by \(\log L\) gives the HausLip infimum \(h\), also never attained because \(D\log L>0\). The two infima are approached at **opposite** ends of the discount range.

The same shift without a cone gives the \(D=0\) example. The dimension infimum zero is unattained, but HausLip is attained. For another contrast, on the circle \(z\mapsto z^q\) has entropy \(\log q\) and ordinary Lipschitz constant \(q\), so both minima are attained in dimension one. At zero entropy (RL1) already attains dimension \(D_*\). HausLip need not be attained there. For \(x\mapsto x^2\) on \([0,1]\) a metric attaining cost zero would have to make the map nonexpanding, so its iterates would be equicontinuous. This fails at one, independently of compatible metric on a compact space.
