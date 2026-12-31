# A single untagged bit detects the torus dimension

The binary hierarchy in [Theorem 23](binary.md) encodes several observation times. On a square torus the following stronger form uses **one actual heat time and one scalar eigenfunction**. No timing information enters the alphabet. The experiment has the same full binary shift as its topological support in every positive dimension.

Take the square torus of period \(2\pi\), delete the unused coordinates, and write
\[
 f(x)=\sqrt2\sum_{i=1}^d a_i\cos x_i,\qquad
 \sum a_i^2=1,\qquad a_i\ne0 .
\]
Phases are removed by translation and coefficients may be made positive. Use a fixed \(t>0\), \(r=e^{-t}\), and likelihoods \((1\pm\epsilon f)/2\) with \(0<\epsilon<1/\|f\|_\infty\). Write \(N\) for the maximum length tested and \(\delta\) for the absolute tolerance per consecutive word. Put \(H=\min\{N,(\log(1/\delta))^{1/3}\}\) with the usual infinite values for all lengths or zero error.

**Theorem 24.** Among stationary reversible hidden Markov models reproducing these word probabilities, with arbitrary binary emissions and positive separation, the least jump ratio in \(n\) coordinates has order, for large finite \(H\),
\[
             \begin{cases}
                  H^{d/n-1},& n<d,\\
                  (\log H)^{1/d},& n=d,\\
                  1,& n>d .
             \end{cases}                                           \tag{53}
\]
One can simultaneously use \(O(H^d)\) sites, optimal even among directed finite hidden models. Exact all-length realization by a stationary reversible hidden model with a finite jump bound has minimum \(d+1\). The prediction quantities of [Theorem 9](precision.md) for this bit have orders \(L^{d/3},L^{1+d/3}\), respectively, with \(L=\log(1/\delta)\). In particular the exponent in the first count detects the number of active directions even for a single eigenletter of differential rank one.

The upper bounds follow by restricting the full-band constructions to this readout. The fixed interval or time construction [D §§4–6](../dimensions_20261227/duality_max.md) can take the bounded low labels uniformly as close to the original tuple at each conditional node as needed by choosing the low perturbation small. Equivalently apply the infinite tensor profiles in D with the low rounding argument [DZ §§2–3](../dcet22/depth_size.md). The strict likelihood margin then preserves positivity and permits a common five-coordinate model when \(d=4\). Indeed D (16) bounds the scalar perturbation by \(4\eta\|f\|_\infty\), so choose the auxiliary perturbation \(\eta\) with \(4\eta\|f\|_\infty<\epsilon^{-1}-\|f\|_\infty\). At finite precision use [the spatial truncation](upper-review.md) and at finite depth the [AP construction](../dcet21/audit_patch.md), with the same margin. The scalar likelihood is an affine combination of the full band, so the compressed-action proof applies. The lower bounds need no assumption on hidden band actions or mark values.

## 1. Many orthogonal directions with just one multiplier

Set \(K e_p=r^{|p|^2}e_p\), \(e_p=e^{ip\cdot x}\). A step \(M_f\) moves a Fourier vector by one signed coordinate and costs a positive coefficient from a fixed finite list. One may prescribe a sequence of squared lengths starting at zero, with an energy projection immediately after each multiplication. If the incoming vector occupies a single signed permutation orbit of \(p\), the next possible energies form a list of size at most \(2d\), namely \(|p|^2+1\pm2|p_i|\). Choosing one energy therefore gives a vector in a single new orbit. Distinct starting coordinates of the same magnitude lead to the same orbit. All contributing coefficients are positive.

For each strictly decreasing integer tuple \(j_1>\cdots>j_d\ge1\), \(j_1\le m\), first grow one coordinate from zero to \(j_1\), then a fresh coordinate to \(j_2\), and so on. At each tick choose the energy giving the prescribed increase. At least one path survives. Different tuples yield orthogonal nonzero vectors. Include the constant as well. Normalize to obtain \(\binom{m}{d}+1\) nested orthonormal directions \(\phi_p\) indexed by these tuples and the empty one.

Each required projection can be made on its input by a polynomial in \(K\) with zero constant term,
\[
               \frac{x}{r^j}\prod_{i\ne j}\frac{x-r^i}{r^j-r^i},
\]
using the finite list just described and desired energy \(j\). The distinct integer energies are \(O(m^2)\), so coefficients cost \(e^{O(m^2)}\) without any small-divisor assumption. Normalization costs at most \(e^{O(m)}\) by keeping one positive path. Since \(f\) is a linear combination of the two likelihoods and their sum represents a blank, each \(\phi_p=W_p1\) uses words with \(O(m)\) steps and coefficient sum \(e^{O(m^3)}\), with an exterior heat on the left. This proves the lower bounds on width, mixture entropy and site count by the trace, volume and Gram rank arguments of [Theorems 9–10](approximation.md). It also supplies the test vectors for the local lower bound. Recovering a single orbit vector costs no attempt to identify each member separately.

## 2. A short filter using no directional information

The delicate point is to select the constant on **all** input frequencies of size \(O(m)\) in \(o(m)\) steps, using only the scalar \(f\). It is insufficient to follow a chosen path from the known input zero in this calculation. We force a path up to a signed permutation using only heat ratios of nearby ticks.

**Lemma.** On the Fourier box \(|p|_\infty\le m\), the projection onto constants is the restriction of a linear combination of words in \(K,M_f\) with exterior heat factors, positive waits, length \(O(\sqrt m)\) and log coefficient cost \(O(m^{3/2})\).

Write \(k=\lceil\sqrt m\rceil\), \(D=2(d+1)\), and choose a fixed integer \(b>10D\). Start with a fixed number of scalar multiplications sufficient to reach
\[
                   \gamma_0=(db,(d-1)b,\ldots,b)
\]
from zero by unit increases. Use one heat at each position including the two ends. Call this portion the preparation. A chosen trajectory reaches \(\gamma_0\) with positive coefficient. Starting there, prescribe the following **test pattern** of increments. For \(a=1,\ldots,d\), in this order use \(k\) successive cycles
\[
                          e_1,e_2,\ldots,e_d,e_a .
\]
This specifies a pattern in the analysis of the word. All implemented multiplications are still \(M_f\). Write \(\gamma_i\) for the target partial frequencies, \(H_i^0=r^{|\gamma_i|^2}\) after \(i\) pattern increments. Write \(H_i=r^{|\lambda_i|^2}\) for any actual path with increments \(\mu_i\in\{\pm e_j\}\). Additional blanks multiply its coefficient by a monomial in the \(H_i\). Let \(d_i=|\lambda_i|^2-|\lambda_{i-1}|^2\).

At positions \(i<j\) at distance at most \(D\), if \(\mu_j=\mu_i\) then \(|d_j-d_i|\le2D\). If \(\mu_j=-\mu_i\) then \(|d_j+d_i|\le2D+2\). These follow by expanding \(d_i=1+2\lambda_{i-1}\cdot\mu_i\). For two **different** target axes the target differences have absolute value \(>2D+2\). In fact at cycle boundaries the coordinate gaps are at least \(b\), since the extra counts of earlier groups always dominate the later ones. Within cycles each coordinate differs from its value at the preceding boundary by at most two. The compared positions add at most \(D\) further changes. The target sums are also \(>2D+2\) for all pairs.

For every such nearby pair eliminate all values \(|s|\le2D+2\) of the integer sum \(d_i+d_j\), and for distinct target axes eliminate the same list of differences \(d_j-d_i\). For a difference use
\[
              H_j H_{i-1}-r^s H_{j-1}H_i ,
\]
and for a sum use \(H_j H_i-r^s H_{j-1}H_{i-1}\). Divide each factor by its value on the target. Every target denominator has magnitude at least \(e^{-O(k^2)}\), since the exponents are integers, \(r\) is fixed and all target frequencies have size \(O(k)\). There are \(O(k)\) factors. Every surviving cycle therefore assigns its first \(d\) positions to distinct actual axes. The final position must use the axis of its intended repeated increment with the same sign. The tests across consecutive cycles force identical assignments and signs throughout, since all positions of two neighboring cycles are within distance \(D\). Thus a single signed permutation \(w\) carries all target increments to the actual ones.

Put \(x=w^{-1}\lambda_0-\gamma_0\). On these paths \(H_i/H_i^0=r^{|x|^2+2x\cdot\gamma_i}\), and \(|x|_\infty\le m+O(1)\) for inputs in the given box. At successive cycle boundaries in group \(a\), the normalized factors form a geometric progression with ratio \(r^{2x\cdot B_a}\), \(B_a=\mathbf1+e_a\). The \(B_a\) span \(\mathbb R^d\). Take \(J=O(m)\) large enough that \(|x\cdot B_a|\le J\). Consider
\[
                 p(z)=\prod_{1\le |j|\le J}
                             \frac{z-r^{2j}}{1-r^{2j}}.
\]
Its coefficient absolute sum is bounded independently of \(m\) by the convergent product of \((1+r^{2j})/(1-r^{2j})\) over \(j\ge1\), squared. To implement a monomial of exponent \(j\in[0,2J]\), put \(\lceil2J/k\rceil\) normalized extra blanks at the \(k+1\) cycle boundaries of that group, choosing the boundary numbers in \(0,\ldots,k\) with repetition to sum to \(j\). The common factor is the normalized initial heat of the group raised to that number of blanks. Hence the polynomial vanishes when \(x\cdot B_a\ne0\), and at \(x=0\) it equals one. Testing each group forces \(x=0\). This costs \(O(k)\) additional ticks and \(O(k^3)\) log coefficient sum.

The preparation has fixed length. Every initial input that could survive now has bounded frequency because \(\lambda_0=w\gamma_0\). Precompose with the fixed heat polynomial preserving one and killing every positive energy in that bounded range. Call the resulting operator \(U\). It kills every nonconstant input in the box. On the unit at least one path survives, and **every** survivor has the target heat values throughout the pattern, so all inserted normalized factors equal one. The unmodified path coefficients are positive. Thus \(\|U1\|\ge e^{-O(k^3)}\), by counting the original multiplications and heat factors on a single target path. Finally \(U^*U1\) lies in the box for large \(m\) by the \(O(k)\) number of unit increments. It is orthogonal to all nonconstant vectors there. The word combination \(U^*U/\|U1\|^2\) is the required selector. The reversal and composition preserve the exterior heats and positive gaps. This proves the lemma.

## 3. From the filter to a dimension test

Let \(S\) be this selector on a box enlarged by a fixed factor to include all frequencies of \(W_q^* W_p1\) for indices through \(m\). Then
\[
                          S W_q^* W_p1=\delta_{qp}1 .
\]
The left testing operator for \(q\) through \(s\le m\) costs \(O(\sqrt m+s)\) transitions, with log coefficient cost \(O(m^3)\) for all tests. Use the same signed expansions in the two candidate emission probabilities. Reversibility calculates the squared error by two ordinary half words meeting at a blank. Thus the expected squared matrix error is at most \(\delta e^{C m^3}\), exactly (J3) of [the local determinant proof](jump-review.md). That proof applies with common dimensions \(1+\binom{s}{d}\), whose increments over geometric scales have order \(s^d\). Its top-scale rank bound gives \(H^{d/n-1}\), and summing the stable rank loss gives the critical logarithm. This proves (53). The proof permits repeated coefficients \(a_i\), including the fully symmetric sum. No hidden direction labels or coordinate multipliers were supplied.

**Consequences.** Every finite word has positive probability, so the topological output entropy is always \(\log 2\). Nevertheless the jump obstruction recovers \(d\) and the required finite-state size has exponent \(d/3\). The first and second moments of the binary process and its stationary marginal alone cannot distinguish dimensions: at every lag \(j>0\) the correlation of the \(\pm1\) signs is \(\epsilon^2 r^j\), independent of \(d\) and of the coefficient pattern. A two-state reversible chain with hidden signs of correlation \(r^j\) and emission bias \(\epsilon\) already reproduces those correlations. The dependence on dimension enters through repeated multiplications at distinct times.


## 4. A finite stopping rule for recovering the amplitudes

The one-bit law determines the whole multiset of squared amplitudes, even if \(d\) was unknown. The lag-one and lag-two correlations determine \(r,\epsilon\) by their ratio and scale. Follow the energy sequence \(0,1,4,\ldots,k^2\) by the filters in §1. On the axis at \(j\ge1\) the only possible next energies are \((j-1)^2,j^2+1,(j+1)^2\). Include the middle value also in dimension one. The first step costs one heat and every later projection at most three. The recovered vector is
\[
     \sum_i(a_i/\sqrt2)^k(e_{ke_i}+e_{-ke_i}),\qquad
     \|\cdot\|^2=2^{1-k}\sum_i a_i^{2k}.
\]
The squared norm uses two halves joined across one blank and costs at most \(6k-3\) positions. Newton's identities give the elementary symmetric functions of the positive \(a_i^2\). Their first vanishing index is exactly \(d+1\). Thus words through \(6d+3\) consecutive positions suffice, at most **27** for four active directions. Roots of the resulting degree-\(d\) polynomial recover the squared amplitudes with multiplicity. This test uses exact probabilities within the specified torus family.
