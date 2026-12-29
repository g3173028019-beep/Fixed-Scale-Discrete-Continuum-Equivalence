# Simultaneously optimal finite site count, degree and Euclidean jump range

27 December 2026. Retain the finite band and positive-gap comparison of [FP1](finite_positive_lower.md) and the fixed time assumptions of [FP2](finite_positive_upper.md). Let \(q=\lfloor m/2\rfloor\) for observation order \(m\ge2\). The countable constructions can be replaced by finite systems of optimal order in the site count. The critical spatial scale requires some care, since a direct truncation to a box of side comparable to the horizon would overcount the sites by a logarithmic factor.

**Theorem FP3.** With a visible character basis on a flat \(d\)-torus, the minimum number of sites is \(\asymp q^d\). For each integer \(n\ge1\) there is a single finite model of this size on an \(a\)-separated subset of \(\mathbb R^n\), with the following properties at once.

* Positive masses, reversible positive semidefinite step, full spectral cutoff and every word through \(m\) factors with arbitrary strictly positive waits.
* Uniformly bounded degree and a uniform positive lower bound on nonzero entries independent of \(m\), with Euclidean jumps bounded by \(C a\max(1,q^{d/n-1})\) for \(n\ne d\) and \(C a(1+\log q)^{1/d}\) for \(n=d\).
* The sites can fill a rectangular integer lattice box at spacing \(a\), with every ordinary nearest-neighbor edge in the support. For \(n>d+1\) a box in a coordinate \((d+1)\)-plane suffices. The [refinement FP4](finite_positive_mass.md) also gives full \(n\)-dimensional cubes of the same order in every dimension.

All three growth orders are sharp by FP1. The constants of the upper bound are allowed to depend on the fixed metric, step, cutoff and dimensions. As in FP2 the upper construction also works on the finite affine quotients, where the lower hypothesis need not apply.

**Proof of the lower count.** The positive-gap Gram argument in FP1 supplies orthonormal \(f_p\) for all \(|p|_1\le q\), giving \(V_d(q)\ge c_d q^d\) sites. The spatial obstructions of FP1 apply equally to finite sets.

## 1. Finite head graphs

Use Section 2 of FP2 verbatim on a **finite** connected head graph \(Y\). The geometric leaf law is normalized on its finite vertex set. The only estimates on this law use ratios on paths and summation over at most \((1+\Delta)^r\) nearby sites, unchanged on finite graphs. Its tree parent proof also applies without alteration. Thus it suffices to realize (FP13) for a type box \(0\le u_i\le U\) with \(U\asymp1+m\) and a bounded-degree head graph with \(O(U^d)\) vertices, using uniformly bounded \(D,K_0\). Enlarging the auxiliary type bound by a constant factor is allowed. Extra head edges are permitted if head degree stays uniformly bounded and the required displacement upper bound is respected. All bounds on \(\Delta,D,K_0\) below are dimension dependent only.

To place a cycle of even length \(A\) in a straight interval of \(A\) integer sites, enumerate its vertices in cyclic order by
\[
                      0,2,4,\ldots,A-2,A-1,A-3,\ldots,1 .
\]
This bijection changes each cyclic nearest-neighbor distance into an ordinary distance of at most two, including the wrap. Products have the same coordinatewise bound. We use this permutation on the spatial cycles and may add to the head graph the inverse images of all ordinary interval edges. This prevents a spurious long physical jump at the periodic boundary.

## 2. Placement below the torus dimension

For \(n<d\) use the tags of FP2 Section 5 with \(K=\lfloor\log_2(1+dU)\rfloor\). Replace \(\mathbb Z^n\) there by \(n\) cycles of common length \(A=2^{K+1}\), so \(A\asymp U\). Compute (FP15) with the least nonnegative representatives of the input, and reduce the rounded coordinates modulo \(A\). The step estimates survive this reduction. Each unrounded coordinate, known modulo \(2A\) up to its two possible values, still determines the two possible residues modulo \(4s\) for its stage, since \(s=2^k,\ k\le K\). Thus the multiplicity proof and tag edges are unchanged. In each spatial cell there are \(M^n\asymp U^{d-n}\) strings as in FP2. The total number of heads is \((AM)^n\asymp U^d\). Permute the \(A\)-cycles into intervals as above and use the \(M^n\) positions in a block of side \(M\) to enumerate the strings. Include all inverse images of ordinary nearest-neighbor edges as extra head edges. Every head transition changes physical location by at most \(C M\) lattice units. As in FP2 pad each final cell to a fixed integer \(n\)-th power of sites and place these in its own fixed-size block. This yields the required bounds and the claimed full box.

## 3. A finite auxiliary box of dimension \(d+1\)

For the remaining two cases we build a common head graph on \(d\) long cycles of length \(A\) and one short cycle of length \(h\). Choose powers of two
\[
         h\asymp_d \log(2+U),\qquad
         A\asymp_d U/h^{1/d}.
\]
Take \(h\) a \(d\)-th power, \(h=2^{k_0}\) with \(k_0\) divisible by \(d\), and \(A=2^{k_1}\). We use the following explicit size inequalities, for \(U\) sufficiently large:
\[
 \begin{split}
      h&<A,\qquad k_1-k_0\le h/8,\\
      B&=2+\lfloor dU/(2A)\rfloor,\qquad B^d\le h/8 .
 \end{split}                                                        \tag{FP17}
\]
For example take \(h\) the first such power at least \(32\log_2(2+dU)\), then \(A\) the first power at least \(16dU/h^{1/d}\). For bounded \(U\) enlarge \(U\) to a fixed size meeting these estimates. The total number \(A^d h\) of vertices is \(\asymp U^d\). Denote the horizontal coordinates by \(x_1,\ldots,x_d\) and the short coordinate by \(y\). Use at least the ordinary cycle-product edges. We describe the image of each leaf under the maps \(F_u\).

Write \(j=|u|_1\). For dyadic size \(s=2^k\) and any input coordinate \(x\) represented in its defining interval put
\[
         c_k(x)=2s\lfloor x/s\rfloor+s,\qquad
         \epsilon_k(x)=\big(c_{k+1}(x)-c_k(x)\big)/s\in\{-1,1\}.
\]
For an unrounded integer \(z\) in an axis of length \(a_0\) use the output \(\lfloor(z-1)/2\rfloor\bmod a_0\). Each known output gives at most two possible residues of \(z\) modulo \(2a_0\). In the formulas below the short coordinate is rounded this way in the first range only. Put \(e_1'=0\) and \(e_i'=u_{i-1}\) for \(2\le i\le d\).

**First range, \(0\le j<2(h-1)\).** Choose \(k<k_0\) with \(2(s-1)\le j<2(2s-1)\), and write \(l=j-2(s-1)\), \(0\le l<2s\). The unrounded horizontal and short coordinates are
\[
 \begin{split}
       z_i&=c_k(x_i)+\epsilon_k(x_i)\min(l,s)+e_i',\\
       z_*&=c_k(y)+\epsilon_k(y)\max(0,l-s).
 \end{split}
\]
This is the two-coordinate schedule of [GM, Lemma GM1](growth_max.md). It starts at identity. Each unit change \(u\to u+e_i\) changes unrounded coordinates by at most two, even across the stage endpoint. The multiplicity bound remains uniform after cyclic rounding. In the first half the 2-adic valuation of \(z_*\) determines \(k\); in the second it is the valuation of \(z_1\) minus one. These are read modulo the respective doubled side lengths. The moving unshifted coordinate has residue \(s+t\) or \(3s-t\) modulo \(4s\), with \(t=l\) in the first half and \(t=l-s\) in the second. Thus it determines the remaining progress. There are only the two rounding choices per coordinate, and \(4s\) divides both doubled side lengths. Each \(u_i\), \(i<d\), is then determined up to a bounded choice of residues by the corresponding shifted coordinate and \(u_i\le j<4s\). Finally \(u_d\) follows from the level. At the formal endpoint \(j=2(h-1)\) the short coordinate after rounding is the constant \(y_0=\lfloor(h-1)/2\rfloor\), since \(c_{k_0}(y)=h\) on the entire input cycle.

**Second range, \(2(h-1)\le j<A+h-2\).** Use \(k_0\le k<k_1\) with \(s+h-2\le j<2s+h-2\), and put \(l=j-(s+h-2)\). The horizontal coordinates before rounding and the actual short coordinate are
\[
               z_i=c_k(x_i)+\epsilon_k(x_i)l+e_i',\qquad
               y'=y_0+(k-k_0).
\]
These agree with the preceding endpoint. At each stage change the spatial coordinates continue one step at a time and \(y'\) advances by one. The short coordinate determines the stage, \(z_1\) determines \(l\) up to the rounding choices, and the remaining residues determine \(u_i\) up to bounded alternatives since \(j<3s\). The formal endpoint is \(j=A+h-2\), where all horizontal centers are \(A\).

**Final range, \(j\ge A+h-2\).** Put \(t=j-(A+h-2)\), and define
\[
 \begin{split}
          z_1&=A+t,\qquad z_i=A+u_{i-1}\quad(2\le i\le d),\\
          W&=(t+B u_1+\cdots+B^{d-1}u_{d-1})/(2A),\\
          y'&=y_0+(k_1-k_0)+\left\lfloor \min(t/A,1) W\right\rfloor .
 \end{split}                                                        \tag{FP18}
\]
At \(t=0\) this matches the endpoint of the second range. Since \(t,u_i\le dU\), we have \(0\le W<B^d\). By (FP17) the short coordinate stays strictly below \(h\). Before applying the floor, the change in its last term on a unit type increment is at most \(B^d/A+(1+B^{d-1})/(2A)\), uniformly bounded. Thus nearby types have nearby anchors, even where \(t\) passes \(A\). If \(t<A\), then \(t,u_i<3A\), and their residues modulo \(2A\) leave a uniformly bounded number of choices. If \(t\ge A\), fix the at most \(2^d\) possible residue tuples of \(t,u_1,\ldots,u_{d-1}\) modulo \(2A\). After subtracting the floor of their known contribution to \(W\), the last term in \(y'\) is the integer with base-\(B\) digits
\[
     \lfloor t/(2A)\rfloor,\ \lfloor u_1/(2A)\rfloor,\ldots,
                         \lfloor u_{d-1}/(2A)\rfloor
\]
in that order from least significant. All digits are less than \(B\). Hence the high parts are uniquely determined. Again \(u_d\) follows from the level. Summing the three bounded multiplicities proves (FP13). The linear ramp in (FP18) is needed because the high-part expression can already be large when the previous stage ends.

## 4. The two placements

For \(n\ge d+1\) send the cycle coordinates to straight intervals by the permutation in Section 1 and include the preimages of ordinary adjacent pairs as extra head edges. All head edges have bounded physical length. Use a fixed block of \((d+1)\)-dimensional lattice sites at each head as before. This proves the constant jump bound and gives \(O(U^d)\) sites. For higher ambient \(n\) embed that box by adjoining zero coordinates.

For \(n=d\) permute the horizontal cycles into intervals, replace each horizontal output by a block of side \(h^{1/d}\), and put the \(h\) short-coordinate values bijectively in that block. Add preimages of ordinary adjacent pairs to the head graph. Every head edge then has physical length at most \(C h^{1/d}\) and the head degree is still bounded. Use a fixed \(d\)-dimensional block of sites at each such position. The resulting box has side comparable to \(A h^{1/d}\asymp U\), all ordinary lattice nearest neighbors present and maximum jump \(O((\log(2+U))^{1/d})\) in elementary units. Adding these edges **before** building the stochastic step is important. The final step is constructed with its exact band and tensors on the enlarged head graph, without altering a completed operator.

In all cases \(U\asymp1+m\), the constants in (FP13) are independent of \(m\), and the kernels are allowed to carry unobserved directions. The optional smoothing in FP2 Section 6 gives arbitrarily prescribed small nearest-neighbor log-mass differences with the same orders. This proves the asserted joint finite bounds. No global lower bound comparable to the reciprocal site count is asserted for the smallest stationary mass.
