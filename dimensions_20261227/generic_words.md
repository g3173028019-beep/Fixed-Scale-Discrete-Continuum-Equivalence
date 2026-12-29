# Exact generic ranks for every finite collection of waiting patterns

## 1. A normal form

Let \(f_1,\dots,f_b\), \(b\ge1\), be real eigenfunctions from distinct positive eigenlines of a simple spectrum. Use a metric satisfying [EA](generic_algebra.md) or [CP](curvature_surface.md). Write \(V=\langle1,f_1,\dots,f_b\rangle\), \(K_t=e^{-tH}\), and \(\mathcal D=\bigcup_{\sigma>0}\operatorname{ran}e^{-\sigma\sqrt H}\). Use all positive real delays in forming the following formal expressions, or just the allowed positive integer multiples of the given step. These expressions are unpropagated at the free end.

1. Every \(f^\alpha\) of total degree at least two is a base expression.
2. For any expression \(w\), \(t>0\), and \(|\alpha|\ge1\), form the next expression \(f^\alpha K_t w\).

Equal labels at **every** position mean the same expression. We treat a product of probes with no intervening wait as a single commutative monomial. Delete unit factors, adding the neighboring waits. A wait applied directly to one eigenfunction contributes only its nonzero scalar. Thus the innermost pair of nonconstant factors reduces to a degree-two monomial even when those two factors have positive separation. If the next factor has zero gap the innermost block can be longer. These rules reduce any half word with at least two nonconstant eigenletters to a nonzero scalar times \(K_s w\), \(s\ge0\), for one formal expression \(w\). A word with fewer reduces to a member of the basis of \(V\) up to a scalar. The rules apply to basis letters. Arbitrary inputs then follow by multilinearity.

**Theorem EW.** The expressions \(w\) are linearly independent modulo \(\mathcal D\). All \(K_s w\) with distinct pairs \((s,w)\), \(s\ge0\), together with a basis of \(V\), are linearly independent. The set of \(f_i\) together with the \(K_s w\) for \(s>0\) is algebraically independent. These conclusions are simultaneous over all choices of real delays, with no exceptional schedules.

**Proof.** Suppose a collection of expressions is independent modulo \(\mathcal D\). All its translates with distinct \((s,w)\) are independent modulo \(V\). Indeed in a finite relation with value in \(V\), cancel the least delay using injectivity of heat and its bijective restriction to \(V\). The leading combination belongs to \(\mathcal D\), since the terms with larger delays still have a positive heat factor. Its coefficients vanish. Repeat.

For the base expressions a combination in \(\mathcal D\) would give a polynomial relation among \(f_i\) and one extra smoothed function. Extend the \(f_i\) to a basis modulo constants of their span with that function. The relation is impossible by polynomial independence in \(\mathcal D\), as the left side has only monomials of degrees at least two and the new function is affine in the basis.

Induct on a common bound for the number of outer operations. From the preceding stage, any finite list of distinct positive translates of those expressions together with the \(f_i\) is linearly independent modulo constants. All lie in \(\mathcal D\). Hence they are algebraically independent. Each expression at the next stage, including the earlier expressions, is a distinct monomial of degree at least two in these indeterminates, either just a pure base monomial or a monomial in the \(f_i\) times one translated letter. The same basis extension with any proposed \(\mathcal D\)-valued sum proves independence modulo \(\mathcal D\). Induction and the least-delay argument prove EW. \(\square\)

## 2. Counts when every gap is positive

For a prescribed integer heat step, allow at most \(q\ge2\) nonconstant factors and internal gaps from \(1,\ldots,D\) with \(D\ge1\), and allow \(W\) different nonnegative outer waits for the propagated halves. Include the band and the unit. Their exact span dimension is
\[
     b+1+W\,\binom{b+1}2\sum_{l=0}^{q-2}(bD)^l .                 \tag{EW1}
\]
Indeed the first pair has \(\binom{b+1}2\) choices. Each additional nonconstant letter and its gap have \(bD\) choices. Distinct outer waits retain each distinct expression by EW. If padding with units introduces longer effective internal waits in a different protocol, count the resulting distinct labels after reduction instead. Formula (EW1) concerns precisely the indicated nonconstant tuples.

**Consequence.** Suppose every word through \(2q\) insertions and gaps \(1,\dots,D\) is required. Any finite discrete realization has at least
\[
          b+1+\left\lceil D/2\right\rceil\binom{b+1}2
                           \sum_{l=0}^{q-2}(bD)^l              \tag{EW2}
\]
sites. Indeed take \(s=0,\dots,\lceil D/2\rceil-1\) and join halves across a central gap \(s+s'+1\). The matrix is the Gram matrix of the corresponding halves after an extra half step on the smooth side. On the discrete side it factors through one extra transition between the two halves, so its rank is bounded by the number of sites regardless of the sign of hidden eigenvalues. The half step is used only to prove the rank of this measured matrix. It need never be implemented by the discrete model. The powers on the outside arguments of the innermost pair may all be set to one. For comparisons through \(2q+1\) insertions, a constant between halves permits all central gaps through \(2D\), so \(D\) replaces \(\lceil D/2\rceil\). For \(D=1\), (EW2) counts just the chosen unpadded tuples. The complete rank with padding is larger when \(q\ge3\). For \(h\ge2\) nonconstant letters there are \(h-2\) interior delays left after reducing the innermost pair and one outer delay. Distribute up to \(q-h\) extra unit positions among these \(h-1\) places. Any unused positions are padding at the innermost end. This gives \(\binom{q-1}{h-1}\) choices, and consequently
\[
       b+1+\binom{b+1}2\sum_{h=2}^q b^{h-2}\binom{q-1}{h-1}
                   =\frac{p^q+p}{2},\qquad p=b+1.
\]
This agrees with the independent rank recursion in CE and EA.

For the complete fixed band \(V\) of the earlier RH theorem, let \(N_D\) be the minimum number of sites with no spatial restriction and waits bounded by \(D\). Through four insertions one obtains the sharp site asymptotic
\[
        N_D=\frac{b(b+1)}{4}\,D+O(1),                         \tag{EW3}
\]
both with and without coincident observations. The previous [horizon theorem RH](../reconstruction_20261226/atomic_rank_horizon.md) gives the upper bound with coincidences because its truncated product space has dimension \(b+1+(\lfloor D/2\rfloor+1)\binom{b+1}2\), by EW. Equation (EW2) supplies the lower bound without coincidences. This identifies the slope in RH generically for each fixed band and prescribed step. Constants can depend on both. The bound counts sites, not distinct values of the observed probes.

## 3. Additional zero gaps and relations visible in the data

When zero gaps are allowed, group consecutive factors at one instant into an exponent tuple. The reduced base can be any monomial of degree at least two. Hence exact counting is still a finite enumeration of the distinct reduced labels. As one example, for a fixed upper length \(q\) the number of unpropagated distinct expressions with total size at most \(q\) and each positive internal gap in \(1,\ldots,D\) is
\[
 \sum_{\substack{j\ge0,\ h_0\ge2,\ h_1,\ldots,h_j\ge1\\
                    h_0+\cdots+h_j\le q}}
              D^j \prod_{l=0}^j\binom{b+h_l-1}{h_l}.
\]
All these patterns are available by taking the innermost group simultaneous. There is no additional factor for delay inside the last pair.

As a test against a generic smooth source with a prescribed number of simple eigenprobes, any extra rank loss among these distinct labels, detected by joining them as above, is an obstruction. The converse does not follow. The rank formula alone neither identifies the manifold nor enforces a positive stationary law. It explains how rapidly the information in finite words grows even with one scalar. For every finite set of those words, the [finite realization theorem A](../reconstruction_20261226/time_moments.md) still permits some finite positive law when the geometry and size of that law are unrestricted.
