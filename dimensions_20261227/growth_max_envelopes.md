# A sharp test for uniform growth envelopes above the torus exponent

27 December 2026. Companion to [the lattice realization GM](growth_max.md). This result separates the integer dimension of Euclidean placement from a real polynomial ball exponent of an abstract support graph.

## 1. Exact growth criterion

Let \(d\ge1\). Use the flat \(d\)-torus and a finite heat band containing the real and imaginary parts of a lattice basis of characters, with the unit. Fix a positive heat step and compare every positive-gap stationary word, at arbitrary lengths and on the full argument spaces, by one unital isometry of the observed bands intertwining their steps. The microscopic models are probability chains on countably many positive atoms, reversible, with bounded observed functions. An undirected transition-support edge has fixed length \(a>0\); radii below are in steps.

**Theorem GE.** For every nondecreasing \(L:[1,\infty)\to[1,\infty)\) of finite values there exists such a model with
\[
       \sup_x |B_R(x)|\le C R^d L(R) \qquad(R\ge1,\ R\in\mathbb N)    \tag{21}
\]
for some finite \(C\), if and only if
\[
                         \sum_{k\ge0}\frac1{L(2^k)}<\infty .        \tag{22}
\]
Equivalently \(\sum_{j\ge1}1/(jL(j))\) must converge. When \(L(2R)\le C_L L(R)\) for \(R\ge1\), a model can be chosen with \(|B_R(x)|\asymp R^d L(R)\) uniformly over all centers and radii. No doubling is required for the upper-envelope equivalence (21)–(22).

In the existence direction one can retain every observation and spectral assertion of GM, including arbitrary finite torus cutoffs, a finite free affine quotient, complete low spectral bands and a common construction for a prescribed compact interval of positive heat times. The lower direction concerns the stated visible character basis on a torus. It uses neither completeness off the visible band nor a spectral gap for the full transition.

**Corollaries.** The real exponents \(q\) for a bound \(\sup_x |B_R(x)|=O(R^q)\) are exactly \(q>d\), each attainable with uniform two-sided order. At the finest polynomial index there are also graphs with \(|B_R(x)|\asymp R^d(\log(2+R))^{1+\epsilon}\) for any \(\epsilon>0\), but none with upper order \(R^d\log(2+R)\). Thus \(\lim_{R\to\infty}\log |B_R(x)|/\log R\) can equal \(d\) even when a uniform order-\(d\) polynomial bound is impossible. For \(d=4\) this coexists with the sharp integer Euclidean threshold \(n=5\) of GM and C6. An abstract graph with a given real growth exponent is not thereby embedded in Euclidean space.

## 2. Necessity, including irregular envelopes

Use the finite interpolation and visibility conclusions of [Theorem C6](../reconstruction_20261226/dimension_count_flat.md), equations (4) and (7) and their proofs. For every site \(x\), the rows of the unique transported isometry have frequency support \(\mathcal S_x\subset\mathbb Z^d\) containing 0. If \(k\) of its frequencies have pairwise sup-distance greater than \(4k\), then
\[
           |B_{(4d+5)k+1}(x)|\ \ge\ k V_d(k),\qquad
           V_d(k)=\#\{p:|p|_1\le k\}\ge c_d k^d .
\]
Moreover the sets \(I_p=\{x:p\in\mathcal S_x\}\) are \(|p|_1\)-dense in the graph for every \(p\). These are finite-word deductions at the one fixed step, independent of a growth assumption.

Suppose (21) holds and (22) fails. There are infinitely many \(j\) with \(L(2^j)\le j^2\), since otherwise the reciprocal series would converge. Choose such a \(j\) arbitrarily large and \(k=\lfloor(2^j-1)/(4d+5)\rfloor\). The proposed upper bound at radius \((4d+5)k+1\) is at most \(C\,2^{dj}j^2\), strictly less than \(c_d k^{d+1}\) for all sufficiently large such \(j\). Fix one. A maximal \(4k\)-separated subset of each \(\mathcal S_x\), using strict separation \(>4k\), has at most \(k-1\) members. Thus all rows have a common finite cardinality bound \(T=(k-1)(8k+1)^d\).

Fix a center \(o\). For \(1\le |p|_1\le R\), balls of radius \(|p|_1\) centered on \(I_p\cap B_{2R}(o)\) cover \(B_R(o)\). Summing finite incidences gives
\[
           \frac{|B_{2R}(o)|}{|B_R(o)|}
              \ \ge\ \frac1{CT}\sum_{1\le |p|_1\le R}
                      \frac1{|p|_1^d L(|p|_1)} .                   \tag{23}
\]
Nonnegative frequencies on shell \(l\) already number \({l+d-1\choose d-1}\). The sum diverges by grouping \(l\) in dyadic intervals and using monotonicity, which also proves the series equivalence in §1. Thus the ratio in (23) eventually exceeds \(2^{d+1}\) at every dyadic radius. Iterating contradicts (21) on the same infinite subsequence \(L(2^j)\le j^2\). This proves necessity without assuming \(L(R)=o(R)\).

## 3. Reducing the construction to a bounded-degree graph of heads

Here is the spatial input needed by the proof of GM in place of its Euclidean anchors. Let \(Y\) be an infinite connected graph of maximum degree \(\Delta_Y<\infty\) and graph distance \(d_Y\). Suppose maps \(F_u:Y\to Y\), \(u\in\mathbb N_0^d\), satisfy
\[
 \begin{split}
      F_0(x)&=x,\\
      d_Y(F_u(x),F_v(x))&\le D
                 &&(\|u-v\|_\infty\le1),\\
      \sup_{y\in Y}\#\{u:y\in F_u(Y)\}&\le J
 \end{split}                                                        \tag{24}
\]
with finite positive integers \(D,J\). Then there is a model with the observation and spectral assertions of GM whose support has ball bounds
\[
      \inf_{x\in Y}|B^Y_{R-2}(x)|
         \ \le\ |B_R(z)|\
         \le\ C_1\sup_{x\in Y}|B^Y_{C_2R}(x)|\qquad(R\ge3).         \tag{25}
\]
The constants are independent of \(z\). We give the changes to GM explicitly.

1. A cluster is again \((u,F_u(x))\), merged at equal type and anchor. Take \(\mu(x)=c_b b^{d_Y(o,x)}\) for small \(b>0\) with \((\Delta_Y+1)b<1\) and \(\Delta_Y b<1/128\). This is summable by bounded degree. Use the same geometric type law as GM. At level \(j=|u|_1\), (24) gives \(d_Y(x,F_u(x))\le Dj\).
2. In Lemma GM2 assign every level \(j\ge2\) to the head \(F_u(x)\), using a simple shortest path of length at most \(Dj\) to define its directed flow from \(x\). At a vertex \(y\) the incoming and outgoing flows are each bounded by \(\mu(y)\) times
\[
       \sum_{j\ge2}{j+d-1\choose d-1}
        \frac{(1-r)^d r^j}{1-(1-r)^d}
           (\Delta_Y+1)^{Dj} b^{-Dj}.
\]
   This is \(O(r)\) for fixed \(b,D,\Delta_Y,d\), so the same reversal of flow at level one gives the required coupling of all nonheads to heads. Its displacement is at most \(D+1\).
3. Choose head parents one step closer to the root. For the nonhead parents of GM §4 replace \(5^n\) by \(A_Y=(\Delta_Y+1)^D\). There are at most \(A_Y\) candidates for the given predecessor type and at most \(d A_Y\) possible children. Thus (6) of GM becomes \(\Delta_Y b+d A_Y^2 r<1/64\), achieved by decreasing \(r\). Use the edges of \(Y\) to form \(E_{\rm grid}\), adding the unused fraction of the degree bound as holding. The proof of the gap and domination of the conditional expectations is unchanged. The maximum anchor displacement in the motion called \(D\) in GM is at most \(D+1\) in the notation here. Its support includes all edges between neighboring heads, and every nonhead is connected to a head by the coupling.
4. GM §§5–8 now apply verbatim. None of those arguments uses coordinates on the head graph. At §9 take the quotient in the same manner and replicate every site twice to supply infinite nullity. For noncompactness choose the high generic translated frequency orbit of GM §9. At one fixed active type \(u\) for this orbit the diagonal coefficient of (14) of GM is \(w_u(v)^2>0\) times identity on the entire type. There are infinitely many such clusters since \(F_u\) moves a leaf by at most \(D|u|_1\) and \(Y\) has finite balls. At each cluster the normalized invariant sum of these labels on that cluster alone has diagonal quadratic form \(b_v(\tau)w_u(v)^2>0\), using orthogonality and trivial stabilizer phases. They form an orthonormal sequence, impossible for a compact operator with this fixed positive diagonal.
5. Each head is the anchor of at most \(J\) clusters, each with uniformly bounded conditional size. Each step moves the anchor by at most \(N(D+1)\). Every site is at most one support step from some head site, and every adjacent pair of heads in \(Y\) gives all pairs of positive site transitions. These facts prove (25) directly, including after replication. Edges of the resulting abstract support graph are given length \(a\).

Condition (24) requires local motion for neighboring **types**, while keeping uniformly bounded the number of types using any one head.

## 4. An auxiliary graph with dyadic gates

Assume first that \(L\) in (22) is dyadically doubling. Choose integers \(m_0=0\), and for \(k\ge1\)
\[
                m_k=c+\lceil\log_2 L(2^k)\rceil
\]
with \(c\ge1\) so that \(\sum_{k\ge1}2^{-m_k}\le1\). These integers are nondecreasing and tend to infinity. Their increments \(m_{k+1}-m_k\) are bounded by a finite integer \(A\), including the first increment. Choose binary words \(\tau_k\) of lengths \(m_k\), \(k\ge1\), with none a prefix of another. To see existence, at stage \(k\) each earlier word rules out \(2^{m_k-m_i}\) of the \(2^{m_k}\) choices. The sum condition leaves at least one choice. Let \(\tau_0\) be the empty word, excluded from this prefix condition.

Take as heads
\[
              Y=\mathbb Z^d\times\mathcal B,\qquad
              \mathcal B=\{\text{infinite binary strings with finite support}\}.
\]
The ordinary edges are the lattice nearest neighbors at fixed string. A point of first coordinate \(y_1\) with \(y_1+1\ne0\) has a gate of level \(k=\nu_2(y_1+1)\), the exponent of 2 dividing that integer. At a gate, with spatial location fixed, allow both of the following undirected moves:

* Flip any single bit of index \(m_k<i\le m_{k+1}\).
* On a string beginning with \(\tau_k\), replace its first \(m_{k+1}\) bits by \(\tau_{k+1}\), keeping all later bits. Include the reverse edges to **all** possible preimages.

There are no gates at \(y_1=-1\). Loops from a replacement that changes nothing may be ignored. Degree is bounded by \(2d+A+1+2^A\), since at most \(2^{m_{k+1}-m_k}\) preimages occur at a gate. Every finite list of bit flips is possible by visiting the corresponding levels, so the graph is connected.

**Lemma GE1.** Uniformly in the center the head balls satisfy
\[
                         |B_R^Y|\asymp R^d L(R)\quad(R\ge1).
\]

**Upper bound.** Choose \(K\) least with \(2^K>2R\). A path of length at most \(R\) stays in the first-coordinate interval of radius \(R\). That interval contains at most one first coordinate admitting a gate of level at least \(K\). All other gates change only the first \(m_K\) bits. If the higher gate exists, at level \(k\ge K\), the substring from \(m_K+1\) through \(m_k\) can have at most three values: its initial value and the two corresponding substrings of \(\tau_k,\tau_{k+1}\). This remains true after arbitrarily many returns to that gate, including all inverse moves. The next \(m_{k+1}-m_k\) bits can have at most \(2^A\) possibilities, and subsequent bits are fixed. Hence at most \(3\cdot 2^A 2^{m_K}\) strings are accessible. The lattice part contributes at most \((2R+1)^d\), and \(2^{m_K}\le C L(R)\) by doubling.

**Lower bound.** From any head, visit gates of levels \(0,\ldots,K-1\) in increasing order by moving in the first lattice coordinate. A nearest gate of level \(k\) is always within \(2^k\) steps, as their coordinates form an arithmetic progression of difference \(2^{k+1}\). The travel cost is at most \(2^K-1\). At the chosen gates any first \(m_K\) bits may be prescribed at additional cost at most \(m_K\). The endpoint in the lattice can be identical for every bit choice. Since \(m_K\le AK\), choose \(K=\lfloor\log_2 R\rfloor-c'\), with \(c'\) a fixed sufficiently large integer and \(R\) sufficiently large. The total cost is at most \(R/2\). Each of \(2^{m_K}\) different strings now permits an ordinary lattice ball of radius \(\lfloor R/2\rfloor\). By doubling \(2^{m_K}\ge c'' L(R)\). Enlarge constants to cover the bounded range of smaller radii. \(\square\)

## 5. Moving frequencies on this graph

Let a leaf be \((x,\sigma)\in Y\). For \(u\in\mathbb N_0^d\) put \(j=|u|_1\) and choose \(k\) by \(2^k-1\le j<2^{k+1}-1\). Set \(s=2^k\), \(q=j-(s-1)\), so \(0\le q<s\). Use \(c_k(l)=2s\lfloor l/s\rfloor+s\), and let \(\varepsilon_i\) be the sign of \(c_{k+1}(x_i)-c_k(x_i)\). In all \(d\) coordinates move from the current center toward the next simultaneously. Put
\[
  z_1=c_k(x_1)+q\varepsilon_1,\qquad
  z_{i+1}=c_k(x_{i+1})+q\varepsilon_{i+1}+u_i
                                                 \quad(1\le i<d).
\]
Let \(h(z)=\lfloor(z-\mathbf1)/2\rfloor\), and let \(\sigma^{(k)}\) be \(\sigma\) with its first \(m_k\) bits overwritten by \(\tau_k\). Define
\[
                    F_u(x,\sigma)=(h(z),\sigma^{(k)}).              \tag{26}
\]

**Lemma GE2.** These maps satisfy (24).

**Proof.** At \(u=0\) the initial centers are \(2x+\mathbf1\) and the tag is empty, so \(F_0\) is identity. First compare adjacent types \(u,u+e_l\). Each unshifted coordinate changes by at most one and the shift changes by at most one. Thus the spatial parts of (26) are within \(d\) ordinary lattice steps after rounding. Within a stage the string is unchanged. On a stage change from \(k\) to \(k+1\) the new first spatial coordinate is
\[
              y_1=h(c_{k+1}(x_1))=s(2l'+1)-1
\]
for some integer \(l'\), with the scalar \(h\) here denoting the same downward rounding. This is precisely a gate of level \(k\). There is one allowed update from \(\sigma^{(k)}\) to \(\sigma^{(k+1)}\), or the string is already unchanged. Undirected edges cover a downward step. Types of sup-distance at most one can be connected by at most \(d\) of these unit type changes within the nonnegative orthant. Thus \(D=d(d+1)\) suffices.

For a fixed anchor, its binary string permits at most one \(k\ge1\) by the prefix condition, plus the possible stage 0. At each such stage there are at most two values of the unrounded first coordinate \(z_1\). Its residue modulo \(4s\) is \(s+q\) or \(3s-q\) and determines \(q\). Thus there are at most four possible levels in total. For each level the unrounded coordinate \(z_{i+1}\) has two possible values. Before the shift by \(u_i\) the residue is one of the same two possibilities \(s+q,3s-q\). Since \(0\le u_i\le j<2s\), there are at most four possible \(u_i\) per coordinate. The level determines the last type coordinate after fixing the first \(d-1\). This proves the final bound of (24) with \(J=4^d\). \(\square\)

Applying §3 and Lemma GE1 gives the upper and lower orders in Theorem GE for a doubling \(L\), because the constants in (25) only rescale the radius by fixed factors.

## 6. Removing doubling from the upper envelope

For an arbitrary nondecreasing \(L\) satisfying (22) set
\[
               l_k=\min_{0\le i\le k} 2^{k-i}L(2^i).
\]
Then \(l_k\ge1\), \(l_k\le L(2^k)\), and \(l_{k+1}=\min(2l_k,L(2^{k+1}))\) lies between \(l_k\) and \(2l_k\). Moreover
\[
       \sum_{k\ge0} l_k^{-1}
          \le\sum_{k\ge0}\sum_{0\le i\le k}
                     2^{i-k}/L(2^i)
          =2\sum_{i\ge0}1/L(2^i)<\infty .
\]
The function \(\widetilde L(R)=l_{\lfloor\log_2 R\rfloor}\) is nondecreasing, dyadically doubling and at most \(L(R)\). Apply the construction to \(\widetilde L\). This suffices for (21) and finishes the proof. \(\square\)

All the gates, clocks and type levels specify a single countable structure at the chosen positive scale. The summability test decides the existence of that structure rather than approximating it by truncations.
