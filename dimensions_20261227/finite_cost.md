# The joint cost of resolution and finite observation order

27 December 2026. Fix the first complete band of the square \(d\)-torus in angular coordinates, with normalized Haar measure. Use first multiplier \(e^{-t}\), \(0<t\le1\), and any integer \(q\ge2\). Compare all stationary words through \(2q\) or \(2q+1\) factors at arbitrary nonnegative integer waits. The lower estimates only need the static tensors and the central-gap tensors at 1 and 2 between two simultaneous groups, each group of size at most \(q\). The upper construction in [the companion note](finite_cost_grid.md) uses a single positive definite step, with the full cutoff, for all the stated words. The constants below depend only on \(d\).

## 1. Sharp laws

Set \(H=t^{-1/2}\) and define
\[
             B=\max(q,H\sqrt q),\qquad
             r_0=\min(1,\sqrt{qt})=q/B .
\]
Every identity is at fixed positive time. With fixed microscopic edge length \(a>0\) and continuum radius \(aH\), use physical heat time \(a^2\). The estimates are uniform in the **two** freely prescribed parameters \(q,t\).

**Theorem C1.** In every finite reversible positive-mass realization, the transported first phases are unit-modulus at every site and define a tuple on the angular torus. No labels or identification are supplied in advance. In the usual torus distance the following bounds hold.

| Quantity | Necessary bound | Attained order in one periodic grid model |
|---|---|---|
| Distinct tuples, hence total sites | \(\ge c B^d\) | \(\asymp B^d\) |
| Destinations of **each** row with distinct tuples | \(\ge c q^d\) even within distance \(C r_0\) of its start | \(\asymp q^d\) |
| Maximum displacement in **each** row | \(\ge c r_0\) | \(\asymp r_0\) |
| Minimum separation among distinct tuples | \(\le C/B\) | \(\asymp 1/B\) |
| Required jump radius in units of a \(d\)-dimensional bounded-density lattice | \(\ge c q\) | \(\asymp q\) |

The last row uses an independent microscopic packing upper bound \(C_0(1+R)^d\) and the row count, so its constants may also depend on \(C_0\). For microscopic exponent \(n\) the same reasoning requires \(1+R\ge c q^{d/n}\). For the upper construction the microscopic coordinates form a Cartesian periodic lattice, with each axis-neighbor edge assigned length \(a\). The observed angular separation in that example is of order \(1/B\), so for \(qt\le1\) its recovered physical separation is of order \(a/\sqrt q\). One must distinguish this recovered spacing from the actual microscopic edge.

**Immediate order ceilings.** If a model has \(N\) sites and at most \(D\) destinations per row then
\[
            q\le C\min\{N^{1/d},\,tN^{2/d},\,D^{1/d}\}.
 \tag{C1}
\]
If the recovered distinct phase values are separated by at least \(\delta\) in angular units then \(q\le C\min(\delta^{-1},t\delta^{-2})\). Thus a fixed lower separation \(c/H\), corresponding to a fixed fraction of \(a\) at physical radius \(aH\), imposes an order ceiling independent of \(H\). If the allowed recovered jump radius is \(R_0\) in angular units, with \(R_0\) below a fixed small constant, then \(q\le C R_0^2/t\). Merely having \(N\asymp H^d\) or \(O(1)\) recovered physical jump radius in units of \(a\) already bounds the order. The comparison with a fixed-time countable construction for all **strictly positive** gaps is different because here even the lower estimates use simultaneous products.

## 2. The row rule forced by the tensors

Write \(U=(U_1,\ldots,U_d)\) for the transported coordinate phases, using complexification of the real tensors. The static fourth identities give \(\||U_j|^2-1\|_2^2=0\). For any \(l\in\mathbb Z^d\) with \(|l|_1\le q\), take the product of the requisite signed phases, denoted \(U^l\). Expanding the squared residual using the central gaps 0, 1 and 2 proves
\[
                     P U^l=e^{-t|l|^2} U^l .
\]
Indeed its norm, autocorrelation and the norm of its propagation equal the three corresponding smooth entries. Thus on **each** starting row the probability measure \(\nu\) of the coordinatewise ratios \(\overline{U(x)}U(Y)\) has exactly the moments
\[
               \int e^{\mathrm i l\cdot\theta}\,d\nu(\theta)
                   =e^{-t|l|^2},\qquad |l|_1\le q . \tag{C2}
\]
These are the moments of \(\gamma_t\), the law of independent \(\sqrt{2t}\) times standard Gaussians reduced modulo \(2\pi\). All row bounds below concern **distinct ratios**, regardless of how microscopic weights are split. The rank bound on the whole row follows immediately by testing squared magnitudes of polynomials in \(e^{\mathrm i\theta_j}\) of degree \(\le\lfloor q/d\rfloor\) per variable. Their differences of exponents lie in the tested range. The smooth row has full support and their Gram matrix is positive definite, so at least \((1+\lfloor q/d\rfloor)^d\) ratios occur. The main additional assertion is that this many up to constants are forced even in a small neighborhood.

## 3. Local rank at the scale \(\sqrt{qt}\)

For \(0<r\le1\), write \(\|h\|_r\) for the \(L^2\) norm under normalized Lebesgue measure on \([-r,r]^d\). If \(h\) is an ordinary polynomial in the phases of degree at most \(l\ge1\) per variable, then
\[
     |h(\theta)|^2\le
         [C(1+Z(\theta)/r)]^{2dl}\|h\|_r^2,\qquad
          Z(\theta)=\max_j |e^{\mathrm i\theta_j}-1|.
 \tag{C3}
\]
In one dimension take \(l+1\) disjoint intervals of length \(r/(2(l+1))\), equally spaced with centers at the midpoints of the \(l+1\) equal pieces of \([-r,r]\). In each choose a sample with absolute value at most \(2\sqrt{l+1}\|h\|_r\). The circle distance in chord units between samples \(i,j\) is at least \(c r |i-j|/(l+1)\). In the Lagrange formula the numerator at any argument is at most \((Z+r)^l\) and the denominator at sample \(j\) is at least \((cr/(l+1))^l j!(l-j)!\). Sum, using \(\sum_j1/[j!(l-j)!]=2^l/l!\) and \(l!\ge(l/e)^l\). This gives (C3) in one dimension. Apply one coordinate at a time and integrate the preceding inequalities to get the product version. The bound also holds for the same cube translated to any center, after rephasing.

Suppose \(qt\le1\), set \(r=\sqrt{qt}\), and take \(l=\lfloor q/(4d)\rfloor\). For \(l=0\) use constants. Each row satisfies
\[
               E_\nu(Z/r)^{2q}\le d\,4^q ,
\]
since each individual \(2q\)-th chord power is a trigonometric polynomial of degree \(q\) and the Gaussian \(2q\)-th moment is at most \((4qt)^q\). The smooth measure on \([-r,r]^d\) dominates its normalized Lebesgue measure times \((q/\pi)^{d/2}e^{-dq/4}\), using only the central Gaussian. Therefore
\[
  \int |h|^2\,d\nu=\int |h|^2\,d\gamma_t
                       \ge e^{-C_d q}\|h\|_r^2.
\]
On \(Z>K r\), \(K\ge1\), use (C3) and \(2dl\le q/2\) to bound the same discrete integral over that set by
\[
                \|h\|_r^2(2C)^{2dl} K^{-2q+2dl}\,d\,4^q .
\]
Choose \(K\) fixed large enough depending only on \(d\) to make this less than half the preceding lower bound for every \(q\ge2\). Thus no nonzero such polynomial can vanish at all atoms with \(Z\le K r\). Their number is at least \((1+l)^d\ge c_d q^d\). Chord and angular distances are comparable componentwise. If \(qt>1\) the whole-row estimate suffices with a constant radius equal to the torus diameter. This proves the local rank assertion for every row.

For completeness, a coordinate also has some jump of at least \(c r_0\). Put \(j=\min(q,\lfloor1/t\rfloor)\) and \(Y=1-\cos\theta_1\). For \(G\) standard normal, the event \(\sqrt j\le |G|\le2\sqrt j\) has probability at least \(\sqrt{2/\pi}\exp(-2j)\). There \(\sqrt{2t}|G|\le2\sqrt2<\pi\), so \(Y\ge4jt/\pi^2\) for the corresponding Gaussian angle. By (C2),
\[
                   (E_\nu Y^j)^{1/j}\ge jt/24 . \tag{C4}
\]
Since \(jt\ge\tfrac12\min(qt,1)\), the maximum displacement has the asserted lower bound.

## 4. Counting disjoint neighborhoods

The fourth-order identities for the first phases imply that the global tuple set is \(C\sqrt t\)-dense on the torus by [F2](finite_growth.md). To recall why, on each row the sines of the angle increments have zero means and covariance \((1-e^{-4t})I/2\), and the fourth moment of the chord tuple is \(O(t^2)\) by the elementary second harmonic identity. In each tangent direction interpolation gives positive projected displacement \(\ge c\sqrt t\) on some jump of length \(\le C\sqrt t\). Following such jumps decreases the distance to a target in a fixed small patch until the residual is \(O(\sqrt t)\). A bounded number of overlapping patches reaches any target. For \(t\) bounded below the density constant can be enlarged.

When \(qt\le1\), choose a maximal subset of tuples with pair distances greater than \(3C_1 r_0\), where \(C_1 r_0\) is the local rank radius from Section 3. Enlarging by the density error covers the torus by balls of radius \((3C_1+C)r_0\), so there are at least \(c r_0^{-d}\) centers. The local rank neighborhoods are disjoint. Each contributes at least \(c q^d\) distinct tuples, yielding \(c(q/r_0)^d=c B^d\) globally. If \(qt>1\) the whole-row bound alone gives \(cB^d\). The separation bound follows by ordinary torus packing, with at least two tuples guaranteed by the first band. This completes the necessary geometric bounds.

## 5. A further price in individual transition probabilities

Write \(p_{\min}(x)\) for the smallest **positive nonloop** transition probability in a row. Zero transitions, including forbidden edges, are ignored.

**Theorem C2.** In every row as above,
\[
             p_{\min}(x)\le C_d q^{-d}
                              \exp[-c_d\min(q,t^{-1})] . \tag{C5}
\]
The order on a logarithmic scale is attained by the same [periodic grids](finite_cost_grid.md) as C1. In particular a uniform positive lower transition bound \(p\) forces \(\min(q,t^{-1})\le C_d\log(C_d/p)\), in addition to the polynomial row-size obstruction. If all nonloop probabilities of a row are equal, their count is at least \(c_d q^d\exp[c_d\min(q,t^{-1})]\). Indeed the nonloop probability is bounded below uniformly by \((E Y)^2/E Y^2\), with \(E Y=1-e^{-t}\ge t/2\) and \(E Y^2\le3t^2\) for \(q\ge2\).

In the regime \(t\) small and \(qt\) large there is a sharp exponent. For every \(0<\varepsilon<\pi/4\), there are constants \(A_{d,\varepsilon},C_{d,\varepsilon}\) such that \(qt\ge A_{d,\varepsilon}\) implies
\[
         p_{\min}(x)\le C_{d,\varepsilon} q^{-d}
                       e^{-d(\pi-2\varepsilon)^2/(4t)} . \tag{C6}
\]
Conversely the explicit grid has
\[
        p_{\min}(x)\ge c_d q^{-d}t^{-d/2}e^{-d\pi^2/(4t)}
                               \qquad(qt\ge16).
\]
Consequently the best possible value of \(-t\log(q^d p_{\min})\), minimizing over realizations with \(p_{\min}\) the global minimum, has leading constant \(d\pi^2/4\) whenever \(t\) is small and \(qt\) large. These asymptotics describe the cost of exact individual finite systems.

**Proof of the moderate-order bound.** Take an atom with maximum \(Y\). By (C4) it has \(Y\ge jt/24\), so is a nonloop ratio. For \(p=\lfloor j/96\rfloor\), use \(E_\nu Y^p\le(2pt)^p\) from the Gaussian moment and \(1-\cos u\le u^2/2\). The total probability at that atom is at most \(2^{-p}\), with the trivial bound for \(p=0\). If \(qt\le A\) for any fixed \(A\), then \(j\ge c_A q\). Absorb \(q^d\) in half this exponential, proving (C5) in that range. In particular the explicit inequality
\[
      \#\{\text{equal-probability nonloop neighbors in a row}\}
                     \ \ge\ 2^{\lfloor j/96\rfloor}/12
\]
holds when every nonloop entry in that row has the same value, without a homogeneity or rationality assumption.

**Proof of (C6).** Let \(C_\epsilon\) be the cube of angles within \(\epsilon\) of \(\pi\) in each coordinate modulo \(2\pi\). We show that \(\nu\) has at least \(c_{d,\varepsilon} q^d\) distinct atoms in \(C_\varepsilon\), with total probability at most \(C_{d,\varepsilon}e^{-d(\pi-2\varepsilon)^2/(4t)}\). The latter immediately gives a small nonloop transition.

For \(0<u<v<\pi\) there are nonnegative trigonometric polynomials \(B_j\le1\), of degree at most \(j\) in each variable, at least \(1/2\) on \(C_u\) and at most \(e^{-c j}\) off \(C_v\) for all sufficiently large \(j\). The constants depend on \(u,v,d\). In each coordinate put \(p=(1-\cos\theta)/2\), take the probability of at least \(j b\) successes in \(j\) independent Bernoulli trials of parameter \(p\), with \(\cos^2(v/2)<b<\cos^2(u/2)\), and multiply the probabilities. For \(p\le\cos^2(v/2)\) the factor is at most \((e^{-s b}(1-p+p e^s))^j\), strictly exponentially small for a fixed small \(s>0\) by the sign of the derivative at zero. Applying the same estimate to failures gives the lower bound on the inner cube. This proves the polynomial assertions directly.

Take \(j=\lfloor q/(2d)\rfloor\). First use \(u=\varepsilon/2,\ v=\varepsilon\). For phase polynomials \(h\) of degree at most \(l=\lfloor\alpha q\rfloor\) in each variable, \(0<\alpha<1/(2d)\), use (C2) for \(B_j|h|^2\). On the inner cube the Gaussian density is bounded below by \((4\pi t)^{-d/2}e^{-d\pi^2/(4t)}\). The translated version of (C3) bounds \(\|h\|_\infty^2\) by \(e^{C_{d,\varepsilon}l}\) times its normalized squared norm on that cube. Hence for \(h\ne0\)
\[
 \int B_j|h|^2\,d\nu
        \ge c_{d,\varepsilon} e^{-d\pi^2/(4t)-C_{d,\varepsilon}l}
                   \|h\|_\infty^2 .
\]
If \(h\) vanished at all atoms of \(C_\varepsilon\) the left side would be at most \(e^{-c j}\|h\|_\infty^2\). Choose \(\alpha\) sufficiently small, then \(A_{d,\varepsilon}\) sufficiently large in \(qt\ge A_{d,\varepsilon}\), to exclude this. Therefore at least \((l+1)^d\) atoms are necessary in \(C_\varepsilon\).

Now use \(u=\varepsilon,\ v=2\varepsilon\) and compare the mean of \(B_j\). The smooth probability of \(C_{2\varepsilon}\) is at most \(2^d e^{-d(\pi-2\varepsilon)^2/(4t)}\) by independence and the elementary Gaussian tail estimate on the unreduced angles. It follows that
\[
                 \nu(C_\varepsilon)
                 \le 2\big(2^d e^{-d(\pi-2\varepsilon)^2/(4t)}
                                   +e^{-c' j}\big).
\]
Enlarge \(A_{d,\varepsilon}\) to absorb the second term. This proves (C6) and, with any one fixed \(\varepsilon\), finishes (C5).
