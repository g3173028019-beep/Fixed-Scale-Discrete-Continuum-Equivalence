# How much displacement is needed at a fixed accuracy?

Take the first complete band of the square \(d\)-torus of period \(2\pi\), one fixed \(t>0\), and the finite positive likelihoods from [Theorem 9](precision.md). Use the [accuracy criterion of Theorem 10](approximation.md), keeping the reversible step, band isometry, band action and complete cutoff exact. Write \(L=\log(1/\delta)\) and \(A\) for the jump cap in units of the prescribed separation. The reference continuum is fixed, including \(t\) and the strictly positive readout strength \(\epsilon\). The transported affine likelihoods must be probabilities at each site, hence the eigenletters are uniformly bounded by \(1/\epsilon\).

**Theorem 11.** For sufficiently small error \(\delta>0\), the infimal jump ratio in \(n\) coordinates is
\[
   A_{\min}(\delta,n)\ \asymp\
       \begin{cases}
          L^{(d/n-1)/3},& n<d,\\
          (\log L)^{1/d},& n=d,\\
          1,& n>d.
       \end{cases}                                                 \tag{24}
\]
The upper bounds hold simultaneously with \(O(L^{d/3})\) sites and diameter \(O(L^{d/(3n)})\) in spacing units. The lower bounds use only the uniform absolute word errors, with no bound on site count and allowing countably many sites. Thus the transition from an unbounded to a bounded jump cost already detects the exact discrete minimum \(d+1\). In dimension four the critical cost at \(n=4\) is \((\log\log(1/\delta))^{1/4}\).

The exact-depth predecessor [AP](../dcet21/audit_patch.md) uses actual intersections of local row spans. Here the intersections could all disappear under perturbation. We give a quantitative replacement, including the effect of sites with arbitrarily small masses.

## 1. Quantitative local recovery from words

Use probability coordinates. Denote a continuum character by \(e_p\), \(p\in\mathbb Z^d\), and a generator \(e_s\), \(s\in\{0,\pm e_1,\ldots,\pm e_d\}\), by its frequency, with \(s=0\) the unit. Here the \(e_i\) in the index set denote coordinate unit vectors. Let \(g_s\) be the corresponding complex combinations of the transported marks, \(g_0=1\). Their sup norms have a uniform bound. A half word is obtained from one by successive operators \(P M_{g_s}\). On the smooth side the corresponding operator takes \(e_p\) to \(\exp(-t|p+s|^2)e_{p+s}\).

Fix an integer \(m\) large, with \(m^3\le cL\) for a sufficiently small constant. For \(|p|_\infty\le 3m\) choose one shortest coordinate path to \(p\). Divide its discrete half word by the continuum heat factor along the path, giving \(h_p\). Then \(h_0=1\) and \(\|h_p\|_\infty\le e^{C m^3}\). Constants in the rest of the proof can change, depending only on the dimension, time and fixed readout.

For a path word \(W\) of length \(O_d(m)\) applied to \(h_p\), let \(a_W(p)\) be its additional heat factor and \(s_W\) its net increment. Whenever both needed indices are in range,
\[
          \|W h_p-a_W(p)h_{p+s_W}\|_{L^2(\pi)}
                           \le e^{-L/2+C m^3}.                     \tag{25}
\]
Indeed the squared norm expands into four inner products. Each is a combination of word probabilities, by reversing one half and conjugating its letters, with a blank at the center. The sum of absolute coefficients is bounded by \(e^{Cm^3}\), since each generator has a fixed expansion in likelihoods and heat normalizations cost at most \(e^{Cm^3}\). The smooth squared norm is zero. This proves (25) without assuming exact products or a lower bound on any mass.

Let \(H(x)=(h_p(x))_{|p|_\infty\le m}\). The next assertion uses a **common** collection of row coordinates for every scale \(1\le s\le m\). For each \(|q|_\infty\le s\) there are coefficients supported within \(b+ds\) jumps from \(x\), \(b=2d\lceil\sqrt{2m}\rceil\), such that
\[
  \left\|\sum_y c_{xq}(y)H(y)-{\bf e}_q\right\|_2
              \le \pi_x^{-1/2}e^{-L/2+C m^3},
  \qquad |c_{xq}(y)|\le e^{C m^3}\frac{\pi_y}{\pi_x},
  \qquad \sum_y|c_{xq}(y)|\le e^{C m^3}.                           \tag{26}
\]
Here \({\bf e}_q\) is the coordinate vector in the row space.

To verify this, first apply a common path with net shift \(-q\) to each input \(h_p\), and divide by its heat factor at \(p=q\). Then apply linear combinations of loops of length \(b\) with net shift zero. If the partial sums of a loop are \(v_1,\ldots,v_b\), its multiplier at input \(k=p-q\) is
\[
        e^{-bt|k|^2}\exp(-2t k\cdot\textstyle\sum_j v_j)
                              \exp(-t\textstyle\sum_j |v_j|^2).
\]
The sum of partial sums can be any \(u\in[-2m,2m]^d\cap\mathbb Z^d\). Use a length-\(2a\) block per coordinate with \(a=\lceil\sqrt{2m}\rceil\). Opposite increments in symmetric positions, or two zeros, give independent signed contributions \(1,3,\ldots,2a-1\). They fill all integers between \(-a^2\) and \(a^2\) by induction. Undo the last constant factor at cost at most \(e^{C b^3}\). In each coordinate take the polynomial
\[
        \prod_{j=1}^{2m}
          \frac{(z-e^{2tj})(z-e^{-2tj})}
               {(1-e^{2tj})(1-e^{-2tj})}\ z^{-2m},
                     \qquad z=e^{-2t k_i}.
\]
Its Laurent coefficients have bounded absolute sum depending on \(t\) uniformly in \(m\), since the product of \(((1+e^{-2tj})/(1-e^{-2tj}))^2\) converges. It is one at \(k_i=0\) and zero at all other required integers. Multiply these polynomials over the coordinates. Thus the ideal row output is exactly \({\bf e}_q\), because \(h_0=1\). For the actual output apply (25) to each **entire concatenated word** and use the evaluation bound \(\pi_x^{-1/2}\). The absolute kernel of a path of length \(j\) is dominated by \(C_0^j P^j\), whose entries are at most \(C_0^j\pi_y/\pi_x\) by detailed balance. This proves (26).

## 2. Removing negligible sites

Assume \(1\le A\le L^{C_0}\) with a fixed \(C_0\) larger than all exponents needed in (24), since larger jumps already give the desired lower bounds. The lower bound one follows from a positive-energy eigenmode. The centered upper spectral bound is \(\rho=e^{-t}<1\), so the lazy step has centered norm at most \(\xi=(1+\rho)/2<1\). Write
\[
                     E(a)=\{x:\pi_x\ge e^{-a}\}.
\]
All these sets for \(L/16\le a\le L/4\) are nonempty of polynomial size in \(L\). For a direct proof the \(j\)-step lazy neighborhood has size at most \(D_j=(1+2Aj)^n\). If \(p_*\) is the largest mass, then \(1\le D_j(p_*+\xi^{2j})\): at a site of largest mass the squared counting-row norm of the lazy power is at most \(p_*+\xi^{2j}\), and Cauchy applied to its probability row gives this bound, since counting entries dominate probability entries there. Choosing \(j\asymp\log L\) sufficiently large gives \(p_*\ge1/(2D_j)\). Applying the same centered bound with \(j\asymp L\) to the complement of the ball from this site gives outside mass at most \(\xi^{2j}/p_*<e^{-L/4}\). Packing proves the assertion.

For \(n<d\), take the largest site and \(m=\lfloor c L^{1/3}\rfloor\), with a sufficiently small fixed \(c>0\). At \(s=m\) the approximations in (26) have exponentially small errors. The corresponding square matrix is within operator norm \(o(1)\) of the identity, proving at least \((2m+1)^d\) sites in a ball of \(O(m)\) jumps. Packing proves the first lower bound.

For \(n=d\), it suffices to use \(m=\lfloor L^{1/4}\rfloor\). Pick \(a\in[L/16,L/8]\) with
\[
               |E(a+L^{7/8})|\le 2|E(a)|.
\]
Such a pair exists by successive steps of length \(L^{7/8}\), since \(2^{cL^{1/8}}\) eventually exceeds every fixed polynomial. Write \(E'=E(a)\), \(E=E(a+L^{7/8})\). For \(x\in E'\) omit all \(y\notin E\) in (26). On the support the number of sites is polynomial and each omitted coefficient is at most \(e^{Cm^3-L^{7/8}}\). Using the uniform row bound, the new errors are at most \(e^{-L^{7/8}/2}\). Thus estimates at all good centers can use the same finite family of at most \(2|E'|\) rows.

## 3. A stable dimension count on nested cells

Measure Euclidean distance in units of \(Aa_{\rm sep}\), where \(a_{\rm sep}\) is the fixed microscopic spacing. One jump costs at most one. Start at \(R_0=32(b+d+1)\) and set \(R_i=8^i R_0\) through the last \(R_k\le m\). There are \(\asymp\log L\) such scales. Starting from \(E'\), take successively nested maximal \(R_i\)-separated subsets of the preceding good centers. At each level extend the selected good net to a maximal \(R_i\)-separated subset of the preceding extended net, starting from \(E\). Assign a good child to its nearest good parent, other children to nearest extended parents, and initial points of \(E\) to nearest extended level-zero centers.

Every assignment moves by at most the target radius. Before assignment to level \(i\), any point drifts by at most \(\sum_{j<i} R_j<R_i/7\). Thus every point of \(E\) within \(R_i/4\) of a good center belongs to its cell, because this center lies within \(R_i/2\) of the point's previous ancestor and every other candidate is farther away. Every good center has a good child by nestedness. The number \(G_i\) of good centers is at least \(c|E'|/(A R_i)^n\) by covering \(E'\) with the good nets at radius \(2R_i\) and packing.

For a cell \(Q\) write \(B_Q:\ell^2(Q)\to\mathbb C^{(2m+1)^d}\) for synthesis of its rows. Let \(r_i(Q)\) count singular values greater than \(\tau_i\), starting with \(\tau_0=e^{-L^{7/8}/4}\) and taking
\[
                \tau_{i+1}=\tau_i e^{C_1 m^3}
\]
for a sufficiently large fixed \(C_1\). All these thresholds are exponentially small since \(m^3\log L=o(L^{7/8})\). The norm of every synthesis and every matrix of reconstruction coefficients is at most \(e^{C_2m^3}\), by the polynomial number of rows and (26).

At a good cell take \(s_i=\lfloor R_i/(8d)\rfloor\). Its ball of \(b+ds_i\) jumps is inside the cell. Thus for the common coordinate space \(V_i\) of dimension \(d_i=(2s_i+1)^d\), (26) gives a right inverse up to operator error \(e^{-L^{7/8}/3}\). In particular \(r_i(Q)\ge d_i\), and the distance of the unit ball of \(V_i\) to the left singular space above \(\tau_i\) is at most \(\tau_i e^{C_3 m^3}\), by truncating the synthesis. That left space can be perturbed to contain \(V_i\) at the same dimension with projection error at most twice this bound. Indeed project \(V_i\) into the left space and replace just that projected subspace by \(V_i\), keeping its orthogonal remainder, which is already perpendicular to \(V_i\). The inverse on the projected copy has norm \(1+o(1)\). The perturbed synthesis therefore differs from the original by at most \(\tau_i e^{C_4m^3}\). For an extra cell simply truncate.

In each parent concatenate these approximations to its children. Their total error is below \(\tau_{i+1}\) by the polynomial size bound and the choice of \(C_1\). If \(g\) of its children are good, its rank above threshold is at most the sum of the child ranks minus \((g-1)_+ d_i\), since the adjusted ranges for these children contain the same coordinate space \(V_i\).

Let \(G_i\) be the number of prescribed good cells. Summing the rank loss through the levels and keeping at least \(G_k d_k\) at the top yields
\[
  2|E'|\ge |E|\ge \sum_{i<k}(G_i-G_{i+1}) d_i+G_k d_k
       =G_0d_0+\sum_{i=1}^k G_i(d_i-d_{i-1}).
\]
The right side is at least \(c|E'| A^{-d}\log L\) since \(d_i-d_{i-1}\gtrsim R_i^d\). This proves the critical lower bound.

## 4. Local upper bounds

Use the finite spatial construction [DGJ §§2–4](../dcet22/depth_labels.md) with the real Fourier basis labeled by coordinatewise absolute frequencies, so \(h=d\), without an auxiliary cover. Keep the box \(|p|_\infty\le R\) with \(R\asymp L^{1/3}\) and a sufficiently large leading constant. The mixed third moments and profile identities give, on **every retained vector**, the compressed multiplication followed by the retained heat step. To check at the boundary, the constant and every retained output channel have the Fourier matrix entries of the product: each nonzero high pair is multiplied by the reciprocal profile inner product in the conditional third tensor, then by that same inner product during propagation. A low interaction has profile inner product one. The orthogonal remainder is killed. Missing output channels are precisely the projection outside the box. The same is true for the blank. Take the low approximation in DZ3 small enough to retain strict positivity of all the chosen likelihoods. The required change is constant in \(R\).

Consequently the entire word law is exactly that of the **truncated continuous kernel** for the box. Its positivity and the proof of [Theorem 10 §§3–4](approximation.md) apply, since every omitted axis has \(C(p)\gtrsim R^3\). The target accuracy holds at all horizons with the specified \(R\). DGJ supplies \(O(R^d)\) sites, diameter \(O(R^{d/n})\) and jump ratio \(O(R^{d/n-1})\) for \(n<d\), \(O((1+\log R)^{1/d})\) for \(n=d\), and \(O(1)\) for \(n>d\). This completes (24).
