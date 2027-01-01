# Trace review and the information in an untagged arc

The full-curve and tagged-fragment proofs of [Tr](trace.md) hold under the stated hypotheses. There is a further local result for the original probe with **one singular point**. For any infinite compact system with an orbit visiting every open set infinitely often, almost every auxiliary angle makes **each nonempty open arc determine the embedded dynamics**. Time translation and finite prehistory require separate treatment. Below we classify all local correspondences, including a discrete exceptional change of angle and discount, and show why that change is impossible in the dense product case.

## 1. Checks on the two inversions

For a single profile the derivative of order \(j\le k-1\) near the origin is \(O(|u|^{k-j})\). The next derivative is bounded off zero and the derivative of order \(k-1\) is continuous through zero. Thus the latter is Lipschitz even across zero. Taylor remainders divided by \(|u|^k\) after removing the degree-\((k-1)\) jet are uniformly bounded. This justifies termwise passage to the ordinary degree-\(k\) coefficient at a point away from every center, or after removing its unique centered summand. Arbitrarily close centers cause no issue. For the tagged construction the same bound is summable against \(2^{-\ell}\lambda^n\).

In (Tr4) the factor \(B_v-b'A_v\) equals the coordinate Jacobian divided by \(p\). Its sign and that of \(p^{-k}\) matter under reflection, but absolute harmonic ratios eliminate both. On the compact full curve, the tangent-normal multiplier of the fundamental is continuous and bounded away from zero. If the measured log amplitudes are \(-an+e_n\), \(|e_n|\le C\), no two labels with separation exceeding \(2C/a\) can reverse order. Thus the sorting, counting and recovery of angular length in Tr are valid for any tie breaking. The forward shift is the sole rotation of the recovered set into itself omitting exactly one point, once one of the two orientations is used to express its signed angle. The radial converse uses a neighborhood of the graph where the target radius stays positive. The neighborhood can have variable width, including for negative radial slope.

In the tagged case the nonzero frequency indices are exactly \(1,\ldots,q+2\). After recovering \(\ell\), division by \(2^{-\ell}\) gives the upper envelope in Tr, since each open subarc contains time-zero tags and the frame multiplier is continuous there. **A tagged fragment also determines its angular domain.** In a correspondence each time-zero tag must retain its own rational turn. The induced angular map therefore agrees with the identity on a dense set. Consequently equivalent tagged fragments have equal angular domains, discount, signed angle and state track, and conversely these data suffice by restricting the radial adjustment in Tr. Identical full tracks need not make fragments from different portions of their curves equivalent.

## 2. Exact classification for the original probe on an open arc

Use turns \(\alpha=\omega/(2\pi)\), \(\alpha'=\omega'/(2\pi)\) in \((0,1)\), and log discounts \(a,a'\) as in Tr. Take \(q\ge1\). Represent proper open arcs by lifted open intervals \(I,J\) of length at most one. At a return of the first orbit to \(I\) write \(s_n=n\alpha-j_n\in I\), with \(j_n\) integral. Write \(y_n=f(T^nx)\), and use primes on the other side.

**Theorem TrA.** A \(C^k\) ambient equivalence exists exactly under the following conditions.

* The channel counts agree. There is a bijective affine map \(h:I\to J\), \(h(s)=cs+b\), with \(|c|\in\exp(2\pi\mathbb Z)\).
* There are integers \(U,V,W,Z,B,M\) such that
\[
 \begin{split}
 c&=U+V\alpha',\qquad c\alpha=W+Z\alpha',\qquad b=B+M\alpha',\\
 UZ-VW&=\operatorname{sign}c,\qquad a'=|c|a .
 \end{split}                                                       \tag{TrA1}
\]
* The integers
\[
       m(n)=Zn-Vj_n+M
            =n/|c|+V s_n+M                                      \tag{TrA2}
\]
map the nonnegative return times in \(I\) bijectively to the nonnegative return times in \(J\), and \(y'_{m(n)}=y_n\) on these times.

The same criterion holds for \(C^{k,1}\) changes. For \(C^{k+1}\) changes one must additionally have \(V=0\). In that case \(|c|=1,\ \alpha'\equiv\pm\alpha,\ a'=a,\ m(n)=n+M\), and smooth changes suffice.

**Necessity.** In the angular coordinates the induced map \(h\) is \(C^1\) with nonzero derivative. By (Tr4) at every return point both its first two cosine coefficients after transformation must be positive and have zero sine component. The first forces the log of the absolute horizontal derivative into \(\pi\mathbb Z\). The second forces the amplitude multiplier to be positive and the first then gives \(\log |h'|\in2\pi\mathbb Z\). Density and continuity give the affine map. The use of turns on both sides leaves \(h'\) unchanged from the radian convention. The relative harmonic magnitudes give the state matches.

Put \(D=\mathbb Z+\alpha\mathbb Z\), \(D'=\mathbb Z+\alpha'\mathbb Z\). If \(d=n\alpha-j\in D\), \(|d|<|I|\), choose a sufficiently late return in \(I\cap(I-d)\). Both that time and its shift by \(n\) are nonnegative returns to \(I\), so \(cd\in D'\). The small elements generate \(D\). For instance subtract enough multiples of a fixed small positive member to leave a remainder of smaller absolute value. Applying the same argument backwards gives \(cD=D'\). Thus \(c,c\alpha\) are an integral basis of \(D'\), giving the first two identities in (TrA1) with determinant \(\pm1\). One matched point supplies \(b\in D'\).

The coefficient of \(\alpha'\) in \(h(s_n)\) is exactly its target time by irrationality. This is \(Zn-Vj_n+M=(Z-V\alpha)n+Vs_n+M\). Since \(c(Z-V\alpha)=UZ-VW\), and return times grow to infinity, \(Z-V\alpha=1/|c|\). On a smaller closed subinterval of positive length the fundamental transformation factor is bounded above and below, giving \(an-a'm(n)=O(1)\) along an unbounded subsequence. This yields the discount relation.

**Sufficiency and the differentiability threshold.** Write \(R(s)\), \(\widetilde R(s')\) for the radial graphs. The required radial factor at a matched point is
\[
       g(s_n)=\frac{\kappa'}{\kappa}c^k
                       \exp[-a'(Vs_n+M)] .
\]
Use the smooth nonzero function \(g\) given by this formula everywhere on \(I\). Then
\[
                  D_0(s)=\widetilde R(h(s))-g(s)R(s)              \tag{TrA3}
\]
is locally \(C^{k,1}\). To see this, pair all returning summands. Around their common center \(s_n\), the log phases agree by \(\log|c|\in 2\pi\mathbb Z\). Where both cutoffs are one, the paired difference is just
\[
  \kappa\lambda^n [g(s_n)-g(s)] H(T^n x,2\pi(s-s_n)).
\]
The extra vanishing factor gives the \(C^{k,1}\) bound, uniformly before the discount. Away from those centers the translated cutoffs have uniform bounds through order \(k+1\) on compact subintervals, using also that unmatched centers are outside the angular domain. In the lifted coordinates any extra periodic copies are separated from each compact interior subinterval, on either side. Thus the series converges with the stated regularity. The map \((s,v)\mapsto(h(s),g(s)v+D_0(s))\) is the desired diffeomorphism near the arc. If \(V=0\), the matched profiles cancel exactly near each center, and \(D_0\) is smooth.

For necessity at \(C^{k+1}\), suppose the angular and radial components of a change are \(A(s,v),B_1(s,v)\). On the graph \(A(s,R(s))=cs+b\). Its vertical derivative must vanish everywhere on the arc. Otherwise the implicit function theorem would give a \(C^k\) graph on an open subarc, precluded by the dense exceptional points. Consequently (Tr4) and continuity give \(\partial_v B_1(s,R(s))=g(s)\).

Thus \(D_0\) is the restriction of \(B_1(s,v)-g(s)v\), whose vertical derivative vanishes along the curve. At any center, replacing \(R\) by its degree-\((k-1)\) Taylor polynomial in this restriction costs \(O(|s-s_n|^{2k})\) by Taylor expansion in the vertical variable. Since \(2k>k+1\), \(D_0\) has an ordinary Peano expansion through order \(k+1\). Yet if \(V\ne0\), the centered summand of (TrA3) has a nonzero logarithmic wave at that order, with factor proportional to \(-g'(s_n)\). All other paired terms have ordinary coefficients there, summable by the uniform \(C^{k,1}\) bound just established. The contradiction forces \(V=0\). This proves TrA.

**The exceptional rescaling occurs.** Take \(c=e^{2\pi}\), irrational by the [transcendence of \(e^\pi\)](https://mathworld.wolfram.com/GelfondsConstant.html). Put \(\alpha=1-1/c,\ \alpha'=\{c\}\), \(I=(0,1/c)\), \(J=(0,1)\), \(h(s)=cs\) and \(a'=ca\). Every integer \(m\ge1\) in the target corresponds to \(n=\lfloor cm\rfloor\), with \(s_n=m-n/c\) and \(cs_n=\{m\alpha'\}\). These are exactly the returns. Constant identical state tracks realize a \(C^{k,1}\) equivalence with a different discount. The same example restricts to smaller intervals. Outside a countable set of auxiliary angles no exceptional rescaling is possible, since \(V\ne0\) forces \(\alpha=(Z-1/|c|)/V\).

## 3. One untagged patch for a dense product orbit

**Theorem TrB.** Suppose \(Y=f(X)\) is infinite, with induced continuous map \(S=fTf^{-1}\), and
\[
                  \{(y_n,n\alpha\bmod1):n\ge0\}
                   \text{ is dense in }Y\times\mathbb T .         \tag{TrB1}
\]
Then every nonempty open patch of the original single-singularity trace, up to ambient \(C^k\) equivalence, determines \(Y,S,\lambda\) and the auxiliary rotation up to sign. More precisely any competitor agrees with \(S\) on \(Y\), and its recorded orbit from its first matched time onward stays in \(Y\). Its earlier finite prehistory can differ. In particular two competitors satisfying the dense product condition have identical embedded systems. On the returns their indices differ by a fixed integer.

**Proof.** Use TrA and write \(S'\) for the competitor's map in its embedded coordinates. All small subintervals of \(I\) have return values dense in \(Y\) by (TrB1). Therefore \(Y\) is the closure of the observed return vectors and a subset of the target's embedded space. The map \(S\) is onto since a tail of the dense product orbit remains dense, the product having no isolated points.

Consider the pairs of positive time lags
\[
          (l,L)=(l,Zl-Vj),\qquad l>0,\quad |l\alpha-j|<|I|.
\]
When \(L\ge1\), the return pairs whose first phase lies in \(I\cap(I-l\alpha+j)\) show that
\[
                            (S')^L|_Y=S^l .                       \tag{TrB2}
\]
Indeed the two matched times differ by that same \(L\) by (TrA2), and the starting vectors are dense in \(Y\). Every sufficiently large \(l\) as above gives \(L>0\), because \(L=l/|c|+V(l\alpha-j)\).

The pairs \((l,j)\) satisfying the small-difference condition even with \(l\) sufficiently large generate \(\mathbb Z^2\). The map \((l,j)\mapsto l\alpha-j\) identifies this group with \(D\), whose small members generate it. Every such member \(d\) is the difference of two members of absolute value below \(|I|\) with arbitrarily large positive time indices. Choose the first in the open overlap of \((-|I|,|I|)\) and its translate by \(-d\), using density of arbitrarily late irrational returns, then add \(d\).

Under \((l,j)\mapsto(l,Zl-Vj)\) the resulting group therefore contains \((0,-V)\) and \((1,Z)\). Positive sums of pairs in (TrB2) still satisfy that identity, since both sides map \(Y\) onto itself. If \(V\ne0\), express \((0,|V|)\) as a difference of two positive sums. The right sides of (TrB2) agree, so surjectivity gives \((S')^{|V|}|_Y=\mathrm{id}\). Then any single positive pair \((l,L)\) gives \(S^{l|V|}=\mathrm{id}\), impossible for a dense orbit on infinite \(Y\).

Hence \(V=0,\ Z=1\), giving the claimed angle, discount and index relation by TrA. Write \((1,1)\) as a difference of positive sums and cancel the common surjective right factor to obtain \(S'|_Y=S\). In particular the entire target trajectory after any matched observation remains in \(Y\). When both systems satisfy (TrB1), the target return closure is its own whole state space too. This proves TrB.

The proof describes how to read the map in any compatible unexceptional angular and time coordinates. For each sufficiently large admissible \(l\), close the observed pairs at that lag to get the graph of \(S^l\). The lags generate \(\mathbb Z\), so compositions give two powers with exponents \(b+1,b\). The pairs \((S^b y,S^{b+1}y)\) for \(y\in Y\) give exactly the graph of \(S\), including when \(S\) is not invertible. A common unknown translation of the time labels does not affect this construction.

There is also a direct way to obtain candidate angular coordinates. At each distinguished point take the tangent as the local horizontal axis. By (Tr4) the complex phase of the second Fourier coefficient divided by the first is \(-\log |p|\bmod 2\pi\), where \(|p|\) is the local arc speed per radian in the displayed plane. Here Fourier coefficients use the positive \(e^{ijt}\) modes. These phases have a unique continuous circle-valued extension by density. A continuous lift on the open interval determines the speed up to a factor in \(\exp(2\pi\mathbb Z)\). Integrating its reciprocal against arclength determines angle up to that discrete scale, sign and translation. For each scale and sign, assigning integer return labels to any two distinguished points leaves only countably many candidate rotations and translations, by subtracting their angle equations modulo one. For an admissible return labeling the log fundamental magnitudes divided by the indices tend to \(-a\) along returns to a compact interior subinterval. TrB guarantees agreement on the embedded map among all compatible presentations under its hypotheses. This is an exact inverse, with no finite stopping or noise guarantee.

**Almost every auxiliary angle works.** Suppose the selected orbit in the infinite compact metric space visits every nonempty open set infinitely often. For each member of a countable base list its increasing visit times \(n_j\). For any nonzero integer \(h\),
\[
   \int_0^1\left|\frac1N\sum_{j=1}^N e^{2\pi i h n_j\alpha}\right|^2\,d\alpha
                 =\frac1N .
\]
Orthogonality gives the identity. Along \(N=m^2\) it implies almost sure convergence to zero by summability, and the gaps between squares are relatively negligible. Intersect the resulting full-measure sets over all base members and frequencies. Trigonometric approximation gives equidistribution on every visit list and therefore (TrB1). The same single chosen angle now works for all patches.

**Why some extra condition is needed.** Take an irrational \(\alpha\), a small open interval \(I\subset(0,1/2)\), and an increasing circle homeomorphism \(H\) fixing zero with \(H(s)=2s\) on \(I\). For example choose \(\sup I<1/2\), use that formula from zero through \(\sup I\), and interpolate linearly to one. Embed the circle identically in both experiments inside a positive square. Take maps \(H R_\alpha H^{-1}\) and \(R_{2\alpha}\), both starting at zero, with the same auxiliary rotation \(\alpha\). They give identical embedded states at every return to \(I\), so their untagged fragments there are smoothly equivalent by TrA. Both orbits are dense, but the dynamics are not conjugate. A conjugacy of the two rotations would lift to a map \(L(s)=\pm s+\) a bounded periodic term, with \(L(s+\alpha)=L(s)+2\alpha+j\) for some fixed integer \(j\). Iteration contradicts irrationality. For an independent finite-prehistory ambiguity, one can append a new isolated initial state mapping to the old first successor and replace the initial observation on an arc avoiding phase zero. All positive-time returns then agree. The dense tags of Tr remove both obstructions without imposing a recurrence condition.
