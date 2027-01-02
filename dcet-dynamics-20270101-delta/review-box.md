# Packing costs and an all-scale upper box bound

I checked the three optima and the profile realization in [the fixed-horizon constructions](box.md). The bounds in (B3) hold as stated. The countability of the transient labels there matters for packing dimension. Allowing compact sets of labels gives a different optimum. Here is a lower bound in general and an exact family separating all four notions. The last section gives an all-scale upper bound beyond the explicit constructions.

## 1. Deleting a set of small upper capacity entropy

Let \(h_U(E)\) denote upper capacity entropy, defined using the limit as \(\epsilon\downarrow0\) of the upper exponential growth rate of covering counts in the length-\(n\) Bowen metric at diameter \(\epsilon\). Write
\[
 h_c(E)=\inf_{E\subset\bigcup_{i=1}^\infty E_i}\sup_i h_U(E_i).
\]
These are intrinsic by uniform continuity. The order of operations is part of the definition. The resolution limit in \(h_U\) precedes the countable-cover infimum. We need no identification with other definitions of packing entropy. Use \(-\infty\) for empty sets and put
\[
 \Gamma^c_j(A)=\inf_{B\subset A,\ \dim(A\setminus B)<j} h_c(B),
\]
using covering dimension and \(\dim\varnothing=-\infty\). Write \(Q_P(a)\) for \(a\) times the infimum of packing dimension at the usual Lipschitz cap. We use the standard countable-cover formula for packing dimension on compact metric spaces, the infimum over countable covers of the supremum of upper box dimensions of their members. To recall the proof for ball packings charged by nominal diameters, finite packing premeasure in exponent \(s\) bounds counts of disjoint balls at each small equal radius by \(O(r^{-s})\). Maximal separated sets then give upper box dimension at most \(s\). Conversely upper box dimension below \(s\) gives zero packing premeasure in exponent \(s\) by summing over dyadic radii, since the centers in any one bin of disjoint balls are separated at its lower radius. Taking countable covers proves the formula.

**Proposition PB.** For every compact system
\[
             Q_P(a)\ge\sup_{j\ge0}\{aj+\Gamma^c_j(X)\}.            \tag{PB1}
\]
In fact the right side can be strengthened to the supremum over all chains in (RC4), replacing \(\Gamma_j\) there by \(\Gamma^c_j\).

Fix an admissible metric \(\rho\). The bound \(h_U(E)\le a\overline{\dim}_B(E,\rho)\) follows since diameter \(\epsilon e^{-an}\) implies Bowen diameter at most \(\epsilon\) for length \(n\). Thus \(h_c(E)\le a\dim_P(E,\rho)\) by countable covers. Suppose \(A\) is sigma-compact and \(p=\dim_P(A,\rho)<\infty\). Cover \(A\) by compact subsets of upper box dimension at most \(p+\eta\), using closure without increasing the dimension and intersecting with compact pieces of \(A\).

For any Lipschitz tuple \(f:X\to\mathbb R^j\), almost every level has fiber in \(A\) of packing dimension at most \(p-j\), interpreted as empty if negative. Indeed on one cover piece of upper dimension below \(b\), use at most \(2^{nb}\) closed sets of diameter \(2^{-n}\) for large \(n\). The integral over levels of the number of sets whose images contain the level is at most \(C2^{n(b-j)}\). With any \(\eta>0\), outside a null set the count is eventually below \(2^{n(b-j+\eta)}\) by summability of the exceptional volumes. Take countably many covers and exponents approaching \(p\) and zero, respectively. Countable stability gives the bound.

Take a tail-dense sequence of real Lipschitz functions and independently translate each by an absolutely continuously distributed constant of magnitude below \(1/i\) at index \(i\). Almost surely every \(j\)-fold intersection of distinct zero sets inside \(A\) has packing dimension at most \(p-j\). Removing their countable union leaves covering dimension below \(j\) by the basis-boundary induction in [§1.2 of the entropy recursion](review-caps.md). This proves \(ap\ge aj+\Gamma^c_j(A)\), also immediate at \(j=0\).

To iterate, \(\dim_P(A,\rho)\ge r+\dim_P(E_r(A),\rho)\) on every nonempty stratum. Indeed use the countable cover of that stratum by compact pieces carrying uniform forcing balls as in [Theorem M](meetings.md). On each such piece take a Lipschitz tuple inside its ball, then a small level shift satisfying the preceding packing slice bound. The corresponding fiber inside \(A\) maps by \(T\) onto a set containing the piece. Lipschitz maps do not increase packing dimension, proving the claim by countable stability. Iterating and applying the terminal bound proves the strengthened assertion.

## 2. Four distinct optimal costs

Take the full two-sided \(m\)-shift with entropy \(h=\log m>0\). Use the tagged spaces (B2), but allow multiple compact label sets with the same cube dimension by giving them separate tags. Use only dimension \(D\ge1\). For the first family let \(E\) contain **all** sequences supported on a prescribed subset \(P\subset\mathbb N_0\). Put \(A(n)=|P\cap[0,n)|\), and write
\[
           u=\liminf_n hA(n)/n,\qquad v=\limsup_n hA(n)/n.
\]
Then \(h_B(E)=u\) and \(h_c(E)=v\). Cylinder covers give both upper bounds, since any fixed extra window costs only a constant. For the Bowen lower bound use the uniform product probability on the free positions. A sufficiently small length-\(n\) Bowen set has mass at most \(m^{-A(n)}\), so a variable-length cover cannot have arbitrarily small cost below exponent \(u\). For the other lower bound, in any countable cover of \(E\) at least one member has positive outer probability within \(E\). At length \(n\) it consequently requires at least a fixed positive multiple of \(m^{A(n)}\) Bowen sets at the fixed symbol resolution.

For a second family use the original **countable** labels of §1 of (B2) on free positions \(P'\) with density oscillating between \(w/h\) and \(z/h\), where
\[
                         0\le u\le v\le w\le z\le h .
\]
All four numbers can be prescribed by alternating successively dominant blocks of the two endpoint densities in each mask, using differences of floors inside each block. Partial-block averages are within vanishing error of convex combinations of the preceding average and current target.

**Theorem PB2.** For this homeomorphism the attained optimal costs are
\[
 \begin{array}{ll}
 Q_H(a)=\max(h,Da+u),&Q_P(a)=\max(h,Da+v),\\
 Q_-(a)=\max(h,Da+w),&Q_+(a)=\max(h,Da+z).
 \end{array}                                                       \tag{PB2}
\]
In particular all four are strictly ordered when \(u<v<w<z\) and \(Da+u\ge h\). Even with the two box profiles and Hausdorff profile held fixed, the packing profile varies throughout the indicated interval.

The base gives cost at least \(h\) for all notions. Any deletion leaving covering dimension below \(D\) meets every cube at tag zero of the first family. Its projection onto the shift therefore contains \(E\). This gives \(Da+u\) by (RC4) and \(Da+v\) by (PB1), since projections intertwine and both entropy notions decrease under projection. The second family alone gives the box lower bounds by (B4).

For the upper bounds use exactly the discounted metrics of (B3). Within any fixed first-family tag, covering at \(e^{-an}\) costs at most \(\exp(Dan+hA(n)+o(n))\) by the product cylinders. Lower box bounds Hausdorff dimension there, and upper box bounds packing dimension. Both dimensions are countably stable across the tags. Countable second-family labels contribute at most dimension \(D\) for each. For global box counts all relevant first-family tags together still cost at most \(\exp(Dan+hA(n)+o(n))\) since only \(O_a(n)\) tags need separate covers, and at most \(O_a(\sqrt n)\) extra symbol positions occur, exactly as in (B3). Their upper exponent \(Da+v\) is at most the second family's lower exponent \(Da+w\), yielding the claimed limits. The bounds apply at every cap with the same initial metric. Entropy is \(h\) also directly, as each fixed tag has upper capacity entropy at most \(h\) by the shift projection and a fixed finite cover of its cube coordinate at any fixed resolution. The phase dimension and meeting number are \(D\) by the closed sum theorem and invertibility.

The reverse ordering of the middle two costs occurs as well. Omit the second family. At the first family's tag zero there are exactly \(m^{A(n)}\) initial words and one full cube per word, giving (B4) with this count. Thus \(Q_-=Q_H=\max(h,Da+u)\) and \(Q_+=Q_P=\max(h,Da+v)\). In particular packing and lower box optima are incomparable in general.

## 3. An all-scale upper bound under a periodic-boundary condition

**Theorem PB3.** Suppose \(h=h_{\rm top}(T)<\infty\), \(D=D_*(T)<\infty\), and
\[
                  \dim\partial\operatorname{Fix}(T^p)\le0
                                      \quad(p\ge1).               \tag{PB3}
\]
Then there is one compatible metric \(d_0\) whose discounted metrics satisfy, for every \(a>0\),
\[
    \overline{\dim}_B(X,d_a)\le D+h/a,\qquad
    d_a(x,y)=\sup_{t\ge0}e^{-at}d_0(T^tx,T^ty).
\]
This includes systems without periodic points. In the zero-entropy case all four optimal dimensions at every positive cap are exactly \(D\). At positive entropy the bound is sharp by the fixed-horizon examples. Their periodic sets lie in the zero-dimensional base.

The extra step beyond [the January threshold argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/topological.md) is to retain labels at every intermediate threshold refinement. The number of new small intervals per old interval tends to infinity slowly. This absorbs the extra cost of recording gaps while giving a bound at every radius.

Choose a sequence of continuous functions \(g_i\) separating every ordered pair by values below \(1/4\) and above \(3/4\), having at most \(D\) distinct point-index rational contacts on any orbit, and avoiding rational values on the boundaries in (PB3). These are simultaneous residual conditions on a countable product of function spaces, with tail density supplying separation. Use [the residual patch argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/stable.md) and clopen approximation on the compact zero-dimensional boundaries. For any fixed finite list of coordinate-rational comparisons and horizon \(m\), there is a positive tolerance within which the same \(D\) bound holds for near contacts. Otherwise a compactness limit of \(D+1\) distinct pairs yields exact contacts. Any two merging at distinct times with common index would hit a rational value at a fixed point of the time difference. This point lies in the interior of its fixed set, so the states already coincided before the limit, a contradiction.

Put \(M_j=j+2\), \(L_0=1\), \(L_j=\prod_{b=1}^j M_b\), \(m_j=2^j\). At level \(j\), introduce one interval with rational center in \((1/3,2/3)\) for coordinate \(j\). In each old interval of each preceding coordinate choose \(M_j\) different rational centers in its interior. Make the new closed intervals about these centers disjoint within each coordinate, with rational endpoints, lengths below \(2^{-j}\), and small enough that hits to **all** current intervals together have at most \(D\) distinct point-index pairs in each block of \(m_j\) times. This is possible by the preceding tolerance fact. Divide each parent's probability equally among its children, starting at mass one. The resulting nonatomic probability for coordinate \(i\) has continuous distribution function \(R_i\). An interval at level \(j\ge i\) has mass \(L_i/L_j\). A gap, including either exterior gap, has no variation of \(R_i\).

A label specifies the interval or gap containing a point's value, with endpoints assigned to the closed interval. For fixed level \(s\) the entire length-\(n\) label sequence of all \(i\le s\) has at most
\[
                         \exp((h+1/s)n)
\]
possibilities for all \(n\ge N_s\), for a sufficiently large \(N_s\). Indeed choose a block length \(b\) with \(D\log 2/b<1/(3s)\). Take a fixed open cover on which oscillations are smaller than the near-contact tolerance for the rational endpoints at horizon \(b\) and smaller than half the least spacing within each coordinate. Cover its \(n\)-fold join at rate at most \(h+1/(3s)\) for large \(n\). Within each member only positions near an endpoint can vary, with two possible labels there. Encode once the equality pattern of the orbit segment, with at most \(1+n^2\) possibilities from the first repeat. For a fixed pattern, varying positions cost at most \(D\) bits in each block, since repeated identical point-index pairs receive the same label. This proves the estimate, absorbing the last block and polynomial overhead.

Choose a strictly increasing sequence \(B_s\) with \(B_s\ge s N_s+\log L_s+s\). Set
\[
        d_0(x,y)=\sup_i e^{-B_i}|R_i(g_i(x))-R_i(g_i(y))|.
\]
The separating property and decaying weights give a compatible metric. At radius \(e^{-an}\) keep coordinates through the largest \(s\) with \(B_s\le an\). For each fixed \(a>0\), eventually \(s>a\), hence \(n\ge N_s\). Start with the preceding level-\(s\) code for these coordinates, retaining its orbit equality pattern. Let \(J\) be the least index with \(\log L_J\ge an\), so \(J\ge s\). Refine only the retained coordinates through level \(J\).

At level \(j>s\), a gap of the preceding level needs no refinement. Among the interval labels of that level, there are at most \(D\lceil n/m_{j-1}\rceil\) distinct point-index pairs. Their locations and repetitions are already determined by the previous labels and equality pattern. Each pair costs at most \(2M_j+1\) choices for the new interval or new gap. Consequently the additional log count is bounded by
\[
 \begin{aligned}
 D\sum_{j=s+1}^J\lceil n/m_{j-1}\rceil\log(2M_j+1)
 &\le Dn\sum_{j>s}2^{1-j}\log(2M_j+1)
        +D\log L_J+O_D(J)\\
 &\le Dan+o(n).
 \end{aligned}
\]
The tail series tends to zero, \(J=o(n)\), and the last overshoot in \(\log L_J\) is at most \(\log M_J=o(n)\). Matching codes give diameter at most \(e^{-an}\) in \(d_a\) since each retained interval has weighted mass at most \(1/L_J\), and omitted coordinates and times have weight at most \(e^{-an}\). This proves the all-scale claim by monotonicity between consecutive geometric radii.

The near-contact step uses (PB3). Without it, genuinely different states can coalesce in a limit at a periodic boundary, so their labels cannot simply be charged once. I have not established this all-scale upper estimate for arbitrary finite \(D_*\) and finite entropy, or a converse to (PB1) in general.
