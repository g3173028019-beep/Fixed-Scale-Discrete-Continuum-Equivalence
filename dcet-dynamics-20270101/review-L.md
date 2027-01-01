# Review of L1–L4 and a limit of local inversion

The conclusions of [L1–L4](regularity2.md) hold under the stated hypotheses on **both** compared models. In particular, the local inverse does not need the generation labels or an initial cylinder boundary. The two mechanisms are distinct. L1 uses a common exponential scale per generation. L3 permits variation along the tree but requires sufficiently near-half rank splits, at a threshold depending on the visibility and distortion bounds.

Section 3 below gives an obstruction to dropping that hypothesis in the general observable class. Even an exact local affine match of the two scalar graphs can then coexist with different entropy rates. This counterexample does not concern the narrower family of actual heat forecasts.

## 1. Constant scales and the two discounted experiments

### L1. Recovering the hidden dyadic grids

The marker count identifies \(\lambda\), since an open rank interval includes a whole cylinder with all its descendant markers and the upper estimate counts all possible words. Bounded vertical distortion and a common multiplier change only the constants.

The fair-coordinate order maps are homeomorphisms precisely because of full support and absence of atoms. Neither these maps nor their inverses need preserve Lebesgue classes. The argument correctly obtains local Lipschitz control of the **induced comparison** from the markers. If a fair depth-\(n\) interval has image of length \(d\), an interior dyadic interval of length at least \(d/8\) supplies a target marker of size at least a constant times \(d^{|\log\lambda|/\log 2}\). Its preimage is an interior jump, hence of depth at least \(n\). This gives the required dyadic bound, and the covering argument extends it to ordinary intervals. The inverse bound uses the other model's marker.

In the fair coordinates, the locations \(2^{-n}(i+\theta)\) of all first-model markers of generation \(n\) are equally spaced. Their images have dyadic denominator at most \(2^{n+B}\). The positive slopes between neighbors therefore belong to a fixed finite set on each compact interior interval. At any differentiability point the secant bracketing the point tends to the derivative, even if the point lies very close to one endpoint. The essential maximum of this finite set of actual derivative values is attained on a set of positive measure. At a differentiability point in that set the bracketing slopes eventually attain the same maximum exactly. Absolute continuity makes the comparison affine on a whole such interval. The reverse comparison gives a dyadic reciprocal there. Hence the slope is a power of two and the intercept dyadic. This last step would fail with an arbitrary real intercept, but the affine piece contains a marker with dyadic image.

After returning to measured ranks the descendant alignment implies comparability of the two conditional tail laws on every cylinder and thus on all Borel sets. Conditioning on a fixed positive cylinder preserves almost-sure block frequencies. Distinct ergodic laws have incompatible such frequencies. This verifies the conclusion without assuming the unobserved fair-coordinate changes were absolutely continuous.

### L2. Innovation and dimensions

Solving the transfer eigenfunction and contrast equations gives \(R(sz)=\lambda R(z)+(1-\lambda)({\bf1}_{s=+}-q(z))\). Boundedness kills the iterated remainder. At the first crossing the two unreduced tails have opposite signs. After deleting one more symbol the right address is all minus and the left all plus. This gives the **minus** sign of the final term in (L6). Near one it dominates all suffix contributions, which are uniformly bounded since \(\rho<\lambda\). The same estimate with two outer tails gives increasing exterior values of each cylinder. The reversed order at its inner endpoints makes the child hulls overlap. The compact coded graph has full interval projections in each cylinder, whereas the ordinary graph may lack a countable set of endpoint values. The two graphs have the same closure and box dimensions.

For the pointwise statement, a positive-frequency opposite sign prevents a terminal constant run of linear length along a typical address. In detail, if \(j_k\) are occurrences of either sign then \(j_k/k\) tends to a finite positive number, hence \((j_{k+1}-j_k)/j_k\to0\). Together with the uniform rank child bounds this gives the subexponential edge correction. The pressure-root stopping sum in (L5) has the correct sign, since the Gibbs mass of a stopped cylinder for \(u\psi+\log\lambda\) is comparable to \(L_w^u\lambda^{|w|}\).

For (L7), take the common-prefix length \(n\) and divide the vertical difference by \((1-\lambda)\lambda^n\). Its Laurent coefficient of degree zero has absolute value at least \(2\eta\). The negative coefficients are bounded by \(C\rho^{j-1}\) at degree \(-j\), and all nonnegative coefficients are bounded. Thus the compact family on the open annulus has no identically zero limit, including along prefixes tending to infinity. Finite-order real sublevel estimates are therefore uniform on a compact discount interval. In the ball calculation, a split at depth \(m\) costs at most \(e^{-m(H-\delta)}\) in the sampling measure and the vertical test contributes at most \(C e^{-sj+msa_0}\). The horizontal rank bound excludes \(m<j/(\Lambda+\delta)\) for large \(j\), up to harmless rounding. The resulting geometric series and its convergence requirement \(H>s a_0\) give the claimed lower bound. The almost-every-discount quantifier remains necessary for this proof.

The analytic marker argument identifies an explicit **sufficient** class by excluding the zero set of a selected reverse-word function on \((\rho,1)\). It does not show that every one of those excluded values actually destroys the inverse. Nor does an arbitrary rival with no marker hypotheses fall under L1 just because the first model satisfies them.

### L4. Retrospective heat forecasts

For two unnormalized propagated densities, their ratio after one step is an average of the old ratio. The averaging probabilities share a component of mass \(m/M\), with \(m,M\) the kernel bounds. Their oscillation contracts by \(1-m/M\). The ratio remains in its initial positive range, so normalization at the end does not spoil the uniform exponential estimate. No weak-sensor or simple-eigenvalue condition enters.

The repeated-sign identity \(P_s(n)=\langle1,(K^{1/2}M_{p_s}K^{1/2})^n1\rangle\) has exactly \(n\) observed likelihoods and \(n-1\) intervening steps. Positive spectral moments give increasing ratios by Cauchy–Schwarz. The second ratio is \((1+\epsilon^2\langle f,Kf\rangle)/2\) for both runs. This proves the positive endpoint difference (L13), enough for L1 and the non-Hausdorff conclusions for any bounded normalized centered \(f\).

For an eigenletter the adjacent-forecast identity (L14) follows by subtracting \(r b_z\) from \(r(b_z+s\epsilon\int f^2\,d\mu_z)/(1+s\epsilon b_z)\). The variance lower bound is \(m\) because \(\inf_b\int(f-b)^2\,d{\rm vol}=1\) and \(\mu_z\ge m\,{\rm vol}\). Hence for opposite initial signs one of the Laurent coefficients of degrees zero and one has a fixed absolute lower bound. This replaces the innovation's degree-zero estimate. The stronger Hausdorff conclusion in L4 was checked under exactly this eigenletter assumption.

## 2. Variable weights in L3

The argument must avoid treating an affine approximation at a point as uniform relative control on arbitrarily deep descendants. The proof does so. Here are the checks at the three places where the uniformity matters.

1. **Two exact interior matches.** Once the parent endpoints agree within the chosen tolerance and the first interval has small affine error, the root markers bound each model's local scale by \(K/a\) times the other. For \(|f|\le2\) the image of the marker \(c_{wfv}\) therefore has size at least \(a^2\alpha^2 A'W'_u/K^2\). Its depth inside the second cylinder is bounded by one fixed \(R\), independently of depth elsewhere. Distinct boundaries through that depth are separated by at least \(b^{R+1}\) in relative coordinates. Near-half subdivisions move each such finite label from its dyadic position by at most \(C_R\eta\). This proves the forced label in (L10), including when the second model uses a different marker for visibility. In a child the two matches for \(f=s-\) and \(f=s+\) have limiting relative separation \(1/2\). Subtracting their two exact affine comparisons cancels the unknown location error and controls the new child length. Substitution controls the child endpoints. The error passed to the next generation is \(O_M(\eta+\delta)\) relative to the parent length and has **no additive term proportional to the preceding endpoint tolerance**.
2. **First aligned pair.** Good tails form a compact set disjoint from all eventually constant tails. Under a contradiction sequence with \(\eta,\delta\to0\), their limiting points are nondyadic and interior to both dyadic grids. Their overlap has positive length. A fixed marker from each side strictly inside this overlap makes the two scales comparable along the subsequence, with no uniform lower bound on the overlap needed. Every other fixed marker in the overlap has bounded relative depth in the opposite grid. Consequently the limiting comparison takes each such marker into a dyadic boundary there. Consecutive markers in both directions make the limiting length ratio and its reciprocal dyadic. The common dyadic subinterval around the limiting point then supplies finite descendant labels agreeing to the required tolerance. This establishes a uniform finite bound \(H\) by contradiction.
3. **Positive density of matches.** With \(b=1/3\) the time change \(m(n)\) has bounded multiplicity and linear growth, since the thresholds \(dL_{z|n}\) crossing the same second cylinder lie within a factor \(1/b\). The ergodic frequencies of failures of the two good-tail events therefore cost at most the factor \(1+C^2\) stated there. For each fixed \(N\), choose a bracketing depth \(j\) with \((1-b)^j<b^{B+H+N+1}\). Only the finite set of generations through \(H+N+j+O(1)\) is needed to bracket the observed point by matched markers. Differentiability at the initial point suffices on all these descendants for every sufficiently late good index. The shifts \(k,l\le H\) may depend on the index and on \(N\), but the union bound for empirical-frequency words uses only \(H+1\) possible offsets on either side. First take densities for fixed \(N\), then let \(N\) tend to infinity. This proves equality of the stationary laws without claiming an infinite exact label match for one fixed affine approximation.

The heat application uses the uniform marker lemma of [R11, Section 11.1](regularity.md). Its uniformity matters. A marker whose visibility constant tended to zero arbitrarily rapidly with the strength would not by itself justify choosing \(\eta\) small enough uniformly. The cited lemma fixes all these quantities for each designated finite collection and compact multiplier range.

## 3. Counterexample for removing the near-half subdivision bound

**Proposition L−.** L3 becomes false for general symbolic observables if the near-half restriction is replaced by a uniform positive lower bound on both child probabilities. The failure occurs with exact local affine equivalence of the two scalar functions, all jumps visible, one common set of contraction bounds and distinct stationary entropies.

**Two clocks on the same label process.** Start with iid ordered letters \(A,B,C\) of respective probabilities
\[
                    a=2/5,\qquad b=1/4,\qquad c=7/20 .
\]
Read them by one of the following two complete binary prefix codes.
\[
 \begin{array}{c|ccc}
   &A&B&C\\ \hline
  \text{I}&00&01&1\\
  \text{II}&0&10&11
 \end{array}
\]
Use stationarity in **binary** time for each code. Explicitly, at a label boundary in I, emit 1 with probability \(c\) and return to the boundary state, or emit 0 and enter an intermediate state. There emit 0 or 1 with probabilities \(a/(a+b),b/(a+b)\) and return to the boundary. In II, emit 0 at a boundary with probability \(a\) and return immediately, or emit 1 and enter an intermediate state. Its next bit has probabilities \(b/(b+c),c/(b+c)\) for 0 and 1. Start each two-state chain in its stationary distribution.

Both laws are ergodic, nonatomic and fully supported. Every conditional next-digit probability after a finite prefix is a mixture of the state probabilities and lies in \([7/20,13/20]\). In particular this holds for every rank subdivision. Their entropy rates are
\[
             h_{\rm I}=\frac{H(a,b,c)}{2-c},\qquad
             h_{\rm II}=\frac{H(a,b,c)}{2-a},
\]
which differ. Indeed given the initial state the emitted bits determine the subsequent states. Conditioning on that initial state changes the block entropy by at most \(\log 2\); the average per-step conditional entropy is the ternary entropy times the stationary frequency of the boundary state. In particular a global interchange of bit names cannot explain the difference.

**The local grids.** In I, observing a 1 always puts the reader at a new label boundary. In II, a 0 does the same. Thus inside the cylinders \(D_{\rm I}=I_1\) and \(D_{\rm II}=I'_0\), after affine normalization to \([0,1]\), the rank subdivisions at complete labels are exactly the same ternary tree. At a ternary node of relative length \(P\), there are two cuts, one after \(A\) and one after \(B\). In I the binary parents of the cuts have relative lengths \((a+b)P,P\), respectively. In II they have lengths \(P,(b+c)P\). Every binary split in the selected cylinders occurs in this description, by parsing complete labels and at most one unfinished bit.

**The observables.** In either model give each binary node \(w\) the weight \(W_w=L_w^2\). For a jump in the interior of the selected cylinder \(D\), assign to each of the two cuts of a ternary node the **same** jump size
\[
                              J_w=(|D|P)^2 .
\]
Elsewhere assign \(J_w=W_w\). At all nodes
\[
            W_w\le J_w\le 3W_w,\qquad
           (7/20)^2\le W_{ws}/W_w\le(13/20)^2 .
\]
Indeed the smallest ratio of a binary parent length to its enclosing ternary length is \(b+c=3/5\). Thus (L9) holds with amplitude 3, visibility constant \(1/3\), empty marker, and \(\eta=3/20\).

Realize these jumps by a continuous symbolic observable. For a history \(z\) sum \(J_w\) over all cuts whose right symbolic endpoint \(w10^\infty\) is lexicographically at most \(z\). Each indicator is clopen on histories. The sum converges uniformly because at depth \(n\)
\[
              \sum_{|w|=n}J_w
                    \le 3\sum_{|w|=n}L_w^2\le 3(13/20)^n .
\]
The only cut separating the adjacent addresses \(w01^\infty,w10^\infty\) is the intended one, so these are exactly the jumps. The symbolic observable is even exponentially continuous, by the same tail estimate.

On the two open selected cylinders the affinely normalized profiles, after division by \(|D|^2\) and removal of a constant, agree pointwise. Thus horizontal alignment is affine and vertical size distortion can be taken **\(K=1\)** after the allowed rescaling. Yet the laws have different entropy. The near-half hypothesis in L3 excludes precisely this type of asynchronous reading in the proved smallness range. The example gives no optimal threshold and makes no claim that this ambiguity is possible for the original heat forecast.

One can reduce the subdivision error towards \((\sqrt5-2)/2\) with the same construction. Put \(s=(\sqrt5-1)/2\) and let \((a,b,c)\to(s^2,s^3,s^2)\) through positive triples with \(a\ne c\). At the limit all two-state emission probabilities are either \(s\) or \(1-s\). The same bounds on jump comparability persist for all sufficiently close triples because \(s^2+s^3=s>1/\sqrt3\). Thus the counterexamples can have \(\eta\) arbitrarily close from above to \(s-1/2\) while still giving different entropies.
