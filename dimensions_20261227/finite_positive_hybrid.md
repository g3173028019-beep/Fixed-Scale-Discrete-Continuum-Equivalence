# How many instantaneous phase constraints change the positive-gap cost?

27 December 2026. There are \(d+1\) cases depending on how many independent first phases pass the instantaneous norm test. Even one additional scalar can force an unbounded number of destinations per row. No pointwise phase property is assumed until the measured scalar implies it.

## 1. Joint sharp bounds

Use the complete first band of the square \(d\)-torus at a fixed positive time, with multiplier \(\beta=e^{-t}\in(0,1)\). Let \(m\ge4,\ q=\lfloor m/2\rfloor\). Compare all words through \(m\) at strictly positive gaps. For \(0\le r\le d\), include the following **one** scalar static test on a choice of \(r\) first coordinate phases under the same unknown band identification:
\[
                      \sum_{i=1}^r E |U_i|^4=r.                 \tag{FP23}
\]
Here \(U_i\) are their transported complex probes. The norm data already give \(E|U_i|^2=1\). Thus (FP23) is exactly the vanishing of \(\sum_i E(|U_i|^2-1)^2\). If the choice of axes is not specified, quantify over one common identification having this property for at least \(r\) different axes. The result concerns the class with this many required axes, not a claim of a preferred basis in an arbitrary abstract first eigenspace.

**Theorem FP5.** Put \(s=d-r\). Each of the following optimal orders is achieved simultaneously by reversible positive semidefinite steps with the correct cutoff. The constants in upper estimates can depend on the fixed heat time and dimensions, independently of \(m\).

* The minimum finite site count is \(\asymp q^d\).
* Every row needs at least \(c q^r\) destinations. Maximum degree \(O(q^r)\) is possible. For \(r\ge1\) the best possible minimum positive **nonloop** probability is of order \(q^{-r}\). For \(r=0\) it can be uniformly positive.
* For sites separated by \(a>0\) in \(\mathbb R^n\), the least possible maximum jump in units of \(a\), up to constants, is
\[
   \boxed{\displaystyle
           q^{r/n}\begin{cases}
                  q^{s/n-1},&n<s,\\
                  (1+\log q)^{1/n},&n=s,\\
                  1,&n>s.
                \end{cases}}                                  \tag{FP24}
\]
  This order holds both on finite placements of optimal size and on all of \(a\mathbb Z^n\), \(n\ge1\). When \(s=0\) only the last case occurs.
* If \(s\ge1\) the optimal uniform upper-envelope constant for graph balls in units of \(R^s L(R)\), for nondecreasing \(L\ge1,\ L(1)=1\), is \(\asymp q^r S_q(L)\), where \(S_q\) is the sum in [FP1](finite_positive_lower.md). Necessity already holds through radii \(R\le q\).

In particular when \(d=n=4\), with no static test the jump cost is \((1+\log q)^{1/4}\). Requiring a single first phase to have the smooth static fourth norm raises it to \(q^{1/4}\). Requiring all four raises it to \(q\) and forces **all** simultaneous-product tensors through the same order.

## 2. What equality of a single norm does

The use of arbitrary waits here can be reduced to gaps at most four. Let \(f_v\), \(|v|_1\le q\), be the orthonormal reached vectors defined by the Gram argument (FP3). Every \(f_v\) satisfies \(P f_v=b_v f_v\), \(b_v=e^{-t|v|^2}\). For \(v\ne0\) pair its defining propagated path with itself, adding zero, one or two further steps at the join. The corresponding original middle gaps are 2, 3, 4 and give the three entries of the squared residual. The zero vector index uses the constant.

For each signed letter \(e\) in a tested axis and every \(|v|_1\le q-1\),
\[
                       g_e f_v=f_{v+e}.                         \tag{FP25}
\]
Indeed (FP3) puts the difference in \(\ker P\). The second term is perpendicular to that kernel because its eigenvalue is positive. Both terms have norm one since \(|g_e|=1\) at every site by (FP23). Pythagoras proves the identity. Write \(U^k\) for a monomial of the tested axes, and use \(f_p\) for the frequency \((0,p)\) in the remaining axes. Thus
\[
          f_{k,p}=U^k f_p\qquad(|k|_1+|p|_1\le q).
\]
Consequently powers in the tested axes can be used **inside one local linear functional**. They need not be additional observed letters.

If \(r=d\), every reached vector is a genuine monomial. Its heat action is known through degree \(q\). Static products through degree \(2q\) follow by pairing halves. At degree \(2q+1\), the tensor of the two propagated halves with one central letter between them determines \(\langle f_p,g_e f_v\rangle\) after dividing by the known nonzero half-path factors. This agrees with the smooth scalar and gives the remaining static moments by splitting into two groups and a middle letter. For every pattern with zero or positive waits, the two halves through \(q\) factors propagate by their known monomial actions, and the final static pairing is correct. Thus the full bounded-order protocol with coincidences has been recovered even if \(P\) has a kernel.

## 3. Amplifying every local rank by the tested frequencies

For now suppose \(s\ge1\) and \(q\ge16\). Use the residual dimension \(s\) in the proof of FP1 with the shorter reserve \(q'=\lfloor q/2\rfloor\). Each linear functional there is a linear combination of paths of one common length \(N\), evaluated at one site \(x\). Denote it by \(\Phi\). All letters in the path are residual letters or the unit. For \(\ell\) in
\[
              A=\{k\in\mathbb N_0^r:|k|_1\le\lfloor q/8\rfloor\},
\]
form the new local functional \(\Phi P M_{U^{-\ell}}\), whose support radius is at most \(N+1\). For \(k\in A\) and every tested residual input \(f_p\) there is the identity
\[
    (\Phi P M_{U^{-\ell}})(U^k f_p)
       = e^{-(N+1)t|k-\ell|^2} U(x)^{k-\ell}\,
                                         b_p\,\Phi(f_p).        \tag{FP26}
\]
To check it use (FP25) before the extra step. During the residual path the frequency in the first group remains \(k-\ell\) and every step multiplies the smooth weight by the same additional factor \(e^{-t|k-\ell|^2}\). At evaluation the surviving monomial is \(U(x)^{k-\ell}\). The frequency reserve suffices since \(|k-\ell|_1\le q/4\) and the residual path and input use at most \(q'\). This also explains the use of a split orthogonal cometric here.

The matrix in \(k,\ell\) in (FP26) is invertible. After diagonal unit scalars are removed it is a Gaussian Gram matrix on distinct lattice points, strictly positive by integration against the strictly positive torus heat density. Consequently any functional testing one residual frequency among a prescribed list gives \(|A|\asymp q^r\) functionals on the enlarged list, separating that same residual frequency and all tested \(k\), at a cost of one more step. The case \(N=0,\ p=0\) alone proves the lower bound on every row. It works also for \(s=0\). For \(r>0\) this gives at least \(c q^r\) nonloop destinations for large \(q\), proving the upper bound on the smallest positive nonloop probability.

Here are the precise changes transporting FP1 to the enlarged lower bound. Let \(V(R)=\sup_x |B_R(x)|,\ A_0=|A|\).

1. In (FP6) use \(s\) dimensions. Its functionals have common length \((4s+1)k\). Formula (FP26) multiplies the lower bound by \(A_0\), at radius \((4s+1)k+1\). Hence (FP7) holds for the **residual** supports of \(f_p\) using the upper bound on \(V/A_0\), with the sparsity scale chosen smaller by a fixed factor to allow the extra step. The every-center lower bound becomes \(c A_0 R^s\) for \(1\le R\le q'\).
2. Formula (FP8) gives the residual separating functional at \(y\). By (FP26) obtain \(A_0\) independent separating tests at radius \(b+1\), testing all products of the residual list and \(A\). Each successful cell-frequency pair in (FP10) now contributes \(A_0\) independent dimensions, and the sum there uses \(V/A_0\) in place of \(V\).
3. The partition must also use the normalized growth. Take the random centers from a maximal set in \(B_{2r'}(o)\) of mutual distances strictly greater than 2, where \(r'\) denotes the large counting radius called \(r\) in (FP10). For \(R\ge4\) these centers still cover at the sampled radius. Their radius-one balls are disjoint, each with at least \(A_0\) points by (FP26) with \(N=0\). Thus at most \(V(4R)/A_0\) candidate centers enter the padding estimate, replacing \(V(3R)\) in (FP9). The radius \(b\) in that estimate is raised to \(b+1\).
4. The scale selection in FP1 Section 5 now applies to \(V/A_0\) with unchanged orders. In the telescoping ratio argument the initial ball contains at least \(A_0\) points, so the factor cancels there too. The choice \(R=2^{l-3}\) still covers the argument \(4R\) within \(2^l\). Replacing \(q\) by \(q'\) changes \(S_q(L)\) by at most a fixed factor because it begins with 1.

This proves the envelope lower bound. Euclidean packing gives the middle case of (FP24) by taking \(L=1\). For \(n<s\) use the every-center bound at \(q'\), and for \(n>s\) use the one-row bound. Bounded orders are absorbed into constants. The total site lower bound is the original Gram count \(V_d(q)\).

## 4. Attainment

For the \(r\) tested axes take a product of \(N\)-cycles with \(N\asymp 1+q,\ N>2q+1\), and the strictly positive law obtained by Fourier truncation through \(\lfloor N/2\rfloor\) in each coordinate, counting the Nyquist residue once for even \(N\). Increase the constant in \(N\asymp1+q\) so the omitted Gaussian tail is below half the positive heat-density minimum at the fixed time. The entries in this product are comparable to \(N^{-r}\). Positive definiteness, the complete first band and exact propagation on the necessary powers follow by Fourier orthogonality. These factors match even with coincidences. For the \(s\) remaining directions use the model of FP2 or FP3 with the original order \(m\). Take the independent product step and product masses. On both factors all nonconstant eigenvalues are at most \(\beta\); cross modes are below \(\beta\) by positivity. The complete first band is therefore the required one. Factoring every character word between the two factors, putting units on the unused factor at each instant, proves all strict-gap identities. Entry and degree orders follow from the full support on the first factor and the uniform bounds on the second. The graph balls have upper bound \(C q^r\) times the residual ball bound since each step projects to a residual step.

For the physical placement, replace each residual site by a block of side \(M\asymp q^{r/n}\) in \(n\) dimensions. Use the \(N^r\) tested labels in it, padding to \(M^n\) sites by bounded replication with equal proportions. This multiplies the jump bound of FP2 or FP3 by \(O(M)\), attaining (FP24) and preserving the other orders. Use the full cube version of [FP4](finite_positive_mass.md) for finite \(n>s\). When \(s=0\), use a singleton residual factor in the finite case. On the entire infinite lattice take a residual reversible positive semidefinite step with a gap placing its whole mean-zero spectrum below \(\beta\), all nearest-neighbor moves and loops, and uniform positive entry floor on its fixed support. The mean motion of FP2 Section 2 on the ordinary lattice, with a single slot and sufficiently many powers, has exactly these properties. All factors and block sizes are chosen once for the specified order.

## 5. What injectivity changes even without the scalar test

If \(P\) is injective, the positive-gap fourth test with central gaps 1 and 2 already forces \(|U_i|=1\) for every phase. For example the word with simultaneous pairs \(U_i\overline{U_i}\) can be accessed here by putting positive outside gaps 1 and 1 and dividing out \(\beta^2\) by reversibility and the band action. The central gap 2 gives \(\|P(|U_i|^2-1)\|^2=0\), using the known second norm. Hence injectivity gives the radius constraint. Thereafter induction on product length, using known lower-degree propagations to separate factors by unit waits and the two central gaps to test the next eigenvalue, gives all powers through \(q\) directly. Section 2 recovers the full coincidence protocol. Thus injectivity alone restores the \(r=d\) costs. The periodic models in [finite_cost_grid.md](finite_cost_grid.md) realize that branch with a positive definite step at the fixed time.

More generally, if two self-adjoint contraction steps are both injective and their bounded probes agree through any fixed order at **all** strictly positive waits, the zero waits follow without using phases. Replace each zero power by \(I-(I-P^2)^j\) on the corresponding side. The polynomial has no constant term, so equality holds at each \(j\) by multilinearity of the word in the intervening operators. These uniformly bounded operators converge strongly to \(I\) by the spectral theorem and injectivity. With finitely many bounded multipliers, taking the limit gives the zero-wait identity. This is interpolation in the operator calculus on the same two fixed systems. No spatial or time step is changed.

**Verification scope for FP1–FP5.** The [finite checks](finite_positive_checks.py) and [diagnostic source](finite_positive_checks.py) cover the signed path sums, an exact 26-coordinate interpolation test, an exact tenfold Gaussian rank amplification, sample prefix assignments, the three-range anchor schedule at three leaves with 361201 types each, a high-digit separator and the expander union estimate. These calculations test specific finite steps of the proofs. They neither enumerate the countable models nor establish the general theorems by computation.
