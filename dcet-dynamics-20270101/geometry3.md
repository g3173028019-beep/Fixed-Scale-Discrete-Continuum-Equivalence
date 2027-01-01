# Conditional escape, entropy cost and the remaining directed case

The [alternating cuts](geometry2.md) prove \(n\ge d\) under a mild concentration hypothesis. Here that hypothesis is dropped. If \(n<d\), the missing dimension forces a polynomial tail in **every one-sided filter**, even for a list of sites selected after seeing the observations. It forces a positive relative entropy cost for confinement to **any** list of \(N\) sites at each of a sparse sequence of times. In particular all finite traps have polynomial escape times. A separated real coding can then have a strict discrepancy between local dimension and small-order Rényi dimensions. These are necessary conditions on a hypothetical realization. They leave the existence of an unrestricted heavy-tailed realization open.

## 1. Fixed-length tests and the assumptions

Use a stationary reversible heat output process on a compact connected manifold with finite alphabet, compared at one positive heat step with a countable stationary Markov model, of transition \(P\), stationary probability \(\pi\), and arbitrary site emission probabilities \(g_x(a)\). Hidden reversibility, any norm cutoff, mixing and stationarity of the conditional initial laws below are unnecessary. We assume a separated placement in \(n\) coordinates with jump ratio \(A<\infty\), and the continuum tests described next.

Write \(X_a=M_{a}K\) in the emit-then-move convention, where \(M_a\) multiplies by the likelihood and \(K\) is the heat step. The unit letter gives \(K\). A homogeneous word operator of length \(m\) is a fixed signed or complex linear combination of products of exactly \(m\) such ticks, allowing a blank by summing all symbols. Suppose there are \(D\) pairs \(T_i,W_i\), with fixed lengths \(b_1,b_2\), such that
\[
   T_i W_j1=\mathbf1_{i=j}\,1,\qquad
   b=b_1+b_2,\qquad B=(1+2Ab)^n<D.                              \tag{E1}
\]
The lengths and the lists need only be chosen once. In particular this holds whenever \(n<d\) for the separating torus experiment of [AC §4](geometry2.md), including an oblique metric. Choose the cutoff \(m\) there large so \(D\asymp m^d\) beats the packing bound at length \(O(m)\). Use common lengths by padding \(W_j\) on its right and \(T_i\) on its left by blank heat ticks. More explicitly, the torus proof first uses the move-then-emit letters \(K M_a\). The shifts in \(W_j\) are padded at the input side before constructing the dual list. The backward shifts in \(T_i\) are padded on the output side of the filter. For each label all loop monomials already have a single common length, and the unpadded returning test produces a constant or zero, so these pads preserve the identities. Convert an entire move-then-emit test pair to the present convention by adding one common initial blank tick and putting a heat step after its last multiplication, which preserves the terminal unit. The initial blank belongs to \(T_i\). This costs one tick and uses the same pairwise factorization.

The argument applies to any known fixed-length selectors satisfying (E1). All constants below can depend on these lists, the experiment and the placement bounds. They are independent of the chosen time windows, hidden site masses and any conditions on the observed past.

## 2. A single interval with an arbitrary prior

For \(N\ge1\) fix
\[
       k=\lceil C_1\log(2+N)\rceil,\qquad L_N=kb,\qquad
       N(1+2Ab_1)^n B^{\,k-1}<D^k/2,                             \tag{E2}
\]
with \(C_1\) large enough. Let \(p\) be the continuum output law for \(L_N\) ticks from **any** initial probability of the heat state. Let \(q\) be any output law from **at most \(N\) possible starting sites** in the placement, with arbitrary initial weights, time-dependent transitions on the same geometric support and arbitrary memoryless emissions. Later sites are unrestricted. Then
\[
                    \|p-q\|_{\rm TV}\ge c N^{-\beta}              \tag{E3}
\]
for fixed \(c,\beta>0\). The same lower bound holds for a subprobability \(q\) with the indicated factorization, with total variation interpreted as half the absolute sum.

Indeed use \(k\) successive pairs from (E1), alternating \(T_{i_l}W_{j_l}\) and \(T_{j_l}W_{i_l}\) for odd and even \(l\). Matrix rows are \((i_l)_l\) and columns \((j_l)_l\). The continuum matrix is \(I_{D^k}\) for every starting probability. At each cut inside a pair record the hidden state just after the last tick of its first member. The paths between cuts can be summed independently at fixed cut sites. Each such block uses row indices alone or column indices alone. Thus the matrix for \(q\) has rank at most the left side of (E2), since the first cut has at most \(N(1+2Ab_1)^n\) possible sites and each subsequent cut has at most \(B\) choices. Different transitions in different clock slots preserve this argument. If the largest absolute coefficient sum of one pair is \(J\ge1\), the matrix norm of the discrepancy is at most \(2(DJ)^k\|p-q\|_{\rm TV}\). A singular matrix is at least unit distance from the identity. This proves (E3).

**Filters.** Let \(s\) be the entire observed past strictly before a tick. Given \(s\), the future output is a heat output from a random initial density. This statement needs only equality of the stationary output laws. The conditional hidden initial law is the usual prediction of the next site. Restricting it to \(F\), for any \(N\)-site set \(F\), gives a subprobability of future words dominated by the true one, of deficit exactly the conditional mass of \(F^c\). Thus
\[
        \Pr\{H_0\notin F\mid Y_{(-\infty,-1]}\}\ge c N^{-\beta}.
                                                                    \tag{E4}
\]
The same holds for the posterior after the present emission, by starting the test at tick one and enlarging \(F\) by the bounded neighborhood of its successors. It also holds in the opposite time direction, using stationary reversal. All finite sets are covered on one full-measure event by countability. Thus the list can be selected from the observed history. This is stronger in its range of lists than a bound for an externally prescribed \(F\).

## 3. Entropy price of many constraints

Let \(t_1,\ldots,t_J\) be deterministic times with \(t_{i+1}-t_i\ge L_N\). At each time take a list \(F_i\) of at most \(N\) hidden sites. The lists can be chosen together using any observations strictly before \(t_1\). Write \(\mathcal Y_-\) for that past. Then
\[
 \Pr\{H_{t_i}\in F_i\ (1\le i\le J)\mid\mathcal Y_-\}
                \le \exp(-c_2 J N^{-2\beta}).                      \tag{E5}
\]
This holds without any lower bound on the probabilities of emissions or transitions.

**Proof.** Fix the observed past and denote the event of the restrictions by \(E\). If its conditional probability is positive, condition the original hidden path on \(E\). On the finite time horizon ending at \(t_J+L_N-1\), the hidden transitions become time dependent, supported on the old edges. Indeed, future restrictions multiply each row at time \(t\) by their likelihood from the destination at \(t+1\), including any constraint there, and one normalizes by the row sum. Rows unused under conditioning are irrelevant. The emissions remain unchanged. Upon additionally observing a prefix strictly before \(t_i\), the hidden law at \(t_i\) is still supported on \(F_i\), and the conditional transition rule on the following block still has this form.

Use the chain rule for relative entropy of the output under \(E\) against the unconditioned output given the same initial past. Split the segment into the \(J\) disjoint \(L_N\)-blocks starting at \(t_i\) and the intervening pieces. Given a common observed prefix, the unconditioned next block comes from some initial heat probability, while the conditioned one starts on at most \(N\) sites. The conditional divergence is therefore at least \(2c^2 N^{-2\beta}\) on every tested block by (E3) and Pinsker's inequality. The intervening pieces have nonnegative divergence. Data processing bounds the whole output divergence by \(-\log\Pr(E\mid\mathcal Y_-)\), the cost of conditioning the joint trajectory. This proves (E5). The past restriction on the choice of lists matters. A selection using the interior outputs of the tested blocks could destroy their conditional Markov factorization.

**Consequences.** For a fixed deterministic sequence of lists and times, (E5) also gives exponential decay of the fully observed posterior probabilities of all successive constraints for almost every output, with half the exponent for all sufficiently large \(J\), by Markov's inequality and Borel–Cantelli.

For any set \(F\) of \(N\) sites, let \(P_F\) be the killed transition. Keeping the walk in \(F\) for \(T\) ticks implies the sampled constraints of (E5) at spacing \(L_N\), so
\[
  \Pr_\pi\{H_0,\ldots,H_{T-1}\in F\}
              \le \exp(-c_2\lfloor T/L_N\rfloor N^{-2\beta}).
\]
All retained starting sites have positive mass. The exponential rate of the left side is the spectral radius \(r(P_F)\), either by comparison with maximal row sums of \(P_F^{T-1}\) or by finite Perron theory. Consequently, for \(\gamma=2\beta+1\), increasing constants as needed,
\[
 \begin{split}
  1-r(P_F)&\ge c_3 N^{-\gamma},\\
  \sup_{x\in F}\mathbb E_x T_{F^c}&\le C_3 N^{1+\gamma},\\
  \sum_{x\in F,y\notin F}\pi_x P_{xy}&\ge c_4\pi(F)N^{-(1+\gamma)} .
 \end{split}                                                     \tag{E6}
\]
For the last two estimates use \(G=(I-P_F)^{-1}\), \(G(x,y)\le G(y,y)\) by first hitting, and \(\operatorname{tr}G\le N/(1-r(P_F))\). The stationary law on \(F\) equals the incoming flow multiplied by \(G\). This improves the exponential-in-a-power escape bound [D7](directed.md) to a polynomial in the placement-deficient case.

In particular a stationary trajectory has polynomially large spatial excursions almost surely. In a ball of radius \(R\) centered at its starting site, (E6) bounds the maximal mean exit time by \(C(1+R)^{n(1+\gamma)}\). Iterating the conditional Markov inequality on blocks of twice that length bounds the survival probability by \(2\exp[-cT/(1+R)^{n(1+\gamma)}]\), uniformly in the center. For any \(\alpha<1/(n(1+\gamma))\) use \(R=T^\alpha\) and Borel–Cantelli. Thus
\[
     \liminf_{T\to\infty}
       \frac{\log(1+\max_{0\le j\le T}|H_j-H_0|)}{\log T}
                   \ge \frac1{n(1+\gamma)}                        \tag{E7}
\]
in the site coordinates. The assertion also holds for almost every hidden trajectory given almost every output by disintegration.

## 4. The bridge with exterior observations fixed

Take a central interval of \(T_N=O(\log(2+N))\) ticks and condition on all outputs outside it. For a suitable fixed choice of \(T_N\) and constants \(c_5,\beta_1>0\) one has, almost surely, simultaneously for all lists of at most \(N\) sites,
\[
  \Pr\{H_t\notin F\text{ throughout the interval}
                         \mid Y_{\rm exterior}\}\ge c_5 N^{-\beta_1}.
                                                                    \tag{E8}
\]
If the hidden likelihoods satisfy \(\inf_{x,a}g_x(a)\ge\theta>0\), (E8) holds even conditional on **the entire output**, with a different finite exponent. In particular, the sorted posterior of the hidden state at any specified tick then has a uniform polynomial lower tail. No event of exceptional observation histories is needed beyond a single null set.

**Proof.** Use \(k=\lceil C_6\log(2+N)\rceil\) pairs and add \(u=\lceil C_7 k\rceil\) blank guard ticks on each side, so \(T_N=kb+2u\). The heat endpoint densities \(v,w\) at the two exterior cuts are the half-step history vectors in [(H7)](hidden.md). They have mean one and uniformly bounded \(L^2\) norm by half-step smoothing. For a central operator word \(Z=M_{a_1}K\cdots M_{a_{kb}}K\), the conditional scalar is
\[
                  \frac{\langle v,K^{u+1/2} Z K^{u-1/2}w\rangle}
                       {\langle v,K^{kb+2u}w\rangle}.
\]
This follows by using the symmetric half-step transfer on each tick and summing the guards, first for finite exterior histories and then by conditioning. The heat gap and the bounded densities give an error \(O(e^{-c u})\) from the stationary central probability, uniformly in the ordinary word. After expansion of all pairs and taking the norm of the matrix the error is at most \(C(DJ)^k e^{-c u}\). Fix \(C_7\) so this is at most \(1/4\).

Under exterior conditioning the hidden path law still factors through the cuts. The two exterior observations supply initial and terminal likelihoods, while the interior transitions keep their original factors. The formula is valid for entire exterior histories by increasing finite-window conditioning, or directly by the hidden Markov property at the two endpoints. Restrict the first cut to the \(AT_N\)-neighborhood of \(F\). This contains every path that visits \(F\) at any tick of the interval. The conditioned matrix so restricted has rank bounded by \(N(1+2AT_N)^n B^{k-1}<D^k/2\) for \(C_6\) large enough. Its distance from the full conditioned matrix is at least \(3/4\). The norm error is at most \((DJ)^k\) times the probability of the omitted paths, proving (E8).

Each prescribed interior output has conditional likelihood at least \(\theta^{T_N}\) on every hidden path if the floor is present. Dividing by its marginal probability costs no decrease, so (E8) passes to full conditioning with only a polynomial loss. Countability makes the assertion simultaneous in the lists, window lengths and shifts. In particular a list can now be chosen after reading the full output.

One can always obtain the floor for an **additional experiment** by independently refreshing the visible letter from a uniform law with a fixed probability \(\varepsilon\in(0,1)\) on each tick. The original likelihoods are linear combinations of the new ones and the unit, so (E1) persists. This changes the conditioning information. The deduction for the unaltered two-sided posterior requires the floor in this argument. The one-sided estimates (E4) have no such restriction.

## 5. Small-order dimensions when the placement is deficient

Let \(p_1\ge p_2\ge\cdots\) be the sorted positive posterior masses of the starting site under either one-sided filter of §2, or under the two-sided posterior with the floor in §4. In each case there are uniform \(c_8,\beta_2>0\) with
\[
                  \sum_{i>N}p_i\ge c_8 N^{-\beta_2}.
\]
Put \(q_*=1/(1+\beta_2)\). For \(0<q\le q_*\) one necessarily has \(\sum_i p_i^q=\infty\). Otherwise monotonicity gives \(p_i=o(i^{-1/q})\), and summation would contradict the lower bound, including at equality. The conditional Rényi entropy at all those orders is therefore infinite before the path takes even one further step.

There is also a compact real representation. Assume the class is irreducible, let \(D_0\) bound the number of successors and choose an integer base \(B_0\ge2D_0\), \(B_0\ge3\). At a given conditioning history partition \([0,1]\) into consecutive intervals of lengths \(p_i\), in sorted order with a fixed tie break on states. Within each interval encode successor choices by distinct digits in \(0,2,\ldots,2D_0-2\) in base \(B_0\), as in [H, §6](hidden.md). Denote the resulting conditional measure by \(\mu\). The scaling by initial probabilities is part of the chosen chart. For \(0<q<q_*\) its lower Rényi dimension satisfies
\[
 \underline D_q(\mu)
       =\liminf_{\delta\downarrow0}
           \frac{\log\sum_{I\in\mathcal G_\delta}\mu(I)^q}
                {(1-q)\log(1/\delta)}
       \ \ge\ \frac{q_*-q}{1-q},                                 \tag{E9}
\]
where \(\mathcal G_\delta\) is a grid of mesh \(\delta\).

Indeed put \(N=\lfloor\delta^{-q_*}\rfloor\). If \(p_N\ge\delta\), each grid cell meets the interiors of at most two of the first \(N\) intervals, up to null endpoints. By concavity, the sum of powers is bounded below by \(2^{q-1}\sum_{i\le N}p_i^q\ge 2^{q-1}N\delta^q\). If \(p_N<\delta\), each grid cell receives at most \(3\delta\) mass from the remaining short intervals because the sum of their lengths meeting the cell is at most \(3\delta\). Their contribution is at least \((3\delta)^{q-1}c_8N^{-\beta_2}\). Both estimates give a constant multiple of \(\delta^{q-q_*}\).

In the two-sided setting of H with the floor, the measure is exact dimensional of ordinary local dimension \(h_{\rm hid}/\log B_0\). Each fixed starting state occupies a positive-length interval and the within-state coding is bi-Lipschitz at its own scale. The conditional path law is non-atomic by H, so endpoints do not matter. For the one-sided past conditioning the corresponding entropy is \(H(H_1\mid H_0)\), by the Markov property and the ergodic theorem along the future. The same non-atomic conclusion holds when this entropy is positive. Increasing \(B_0\) can make that local dimension strictly smaller than the right side of (E9). The divergent small-order moments of the initial mass and the exponential number of typical hidden continuations are distinct effects. The comparison between their numerical dimensions depends on the coding.

## 6. General smooth experiments with mixed waits

Suppose the real smooth likelihoods have \(d\) linear combinations with independent differentials on a chart, \(n<d\), and all mixed words match on a nondegenerate compact interval \(I\subset(0,\infty)\) with common stationary masses and jump cap. We can establish (E4) on **every fixed past schedule**, and the entropy and escape conclusions (E5)–(E7) for one fixed randomized schedule, without exact homogeneous selectors.

First choose \(m\) large and \(D=\binom{m+d}{d}>(1+2A(2m+1))^n\). Express the \(D\) coordinate monomials as length-\(m\) lists of alternating heat steps and multipliers, with blanks at the input end. If all their heat times are set equal to \(s\), their Gram determinant after application to \(1\) is real analytic in \(s>0\) and tends to the strictly positive ordinary polynomial Gram determinant as \(s\downarrow0\). Thus at some \(s\in I\) they can be orthonormalized into \(W_i1\) as in [AC §2](geometry2.md). Each \(W_i\) has length \(m\) and begins with heat. Only the choice of independent continuum vectors uses the analytic parameter. All actual tests use times in \(I\).

Form (AC5) with \(k\) pairs. Each pair is an ordinary word of \(2m+1\) symbols, including a central blank between the two heat steps at the cut. The gaps inside pairs are \(s\). Let the \(k-1\) joining times vary independently. For the following randomized version assume the hidden step entries are measurable in time and choose the times iid from the equal mixture of the atom at \(s\) and the uniform law on \(I\). Record the times as well as the output letters. The hidden motion after marginalizing the times has a fixed transition \(\bar P\).

**Many successful lists of joining times.** There are fixed constants \(C_9,C_{10}\) such that under independent uniform joining times the continuum matrix has at least \(D^k/2\) singular values above \(e^{-C_9 k}\) with probability at least \(e^{-C_{10} k}\). To prove this, take a fixed nondegenerate subinterval \(J\) strictly inside \(I\) and a fixed \(\eta>0\) with \(J+[0,\eta]\subset I\). For arbitrary offsets \(e_l\in[0,\eta]\) substitute the times \(z+e_l\). The determinant is holomorphic in \(\Re z>0\) with the same bound as in AC §3. The expansion (AC7) at large \(z_*\) works unchanged because every centered remainder has norm at most \(\|K_{z_*}-\Pi\|\). In particular the determinant has magnitude at least \(2^{-kD^k}\) there. The argument with the logarithmic potential in AC §3 works uniformly for normalized Lebesgue measure on any closed subset of \(J\) of length at least half its length. The densities are uniformly bounded, and the potential at \(z_*\) has a common positive lower bound. Thus at least half of \(J\) must give determinant magnitude at least \(e^{-C k D^k}\) for some fixed sufficiently large \(C\), by applying the bound to a putative closed bad sublevel set. This gives the stated singular values as in AC. Averaging the common shift uniformly over \(J\) and the offsets independently uniformly over \([0,\eta]\) gives a law dominated by \((|I|/\eta)^{k-1}\) times the independent uniform law on \(I^{k-1}\). This proves the asserted probability.

Add \(u=\lceil C_{11} k\rceil\) initial blanks at time \(s\). Starting at an arbitrary heat probability now perturbs the stationary matrix by less than \(e^{-C_9 k}/2\) in norm for sufficiently large \(C_{11}\), by the positive-time heat bound, exponential decay on centered functions and the fixed coefficient costs. Requiring all the internal pair times and initial blank times at the chosen atom still leaves probability at least \(e^{-C_{12}k}\) for a successful schedule. The last transition after the last symbol can be arbitrary. For any such fixed schedule, the first cut from \(N\) starting sites has at most \(N C(1+k)^n\) possibilities and every subsequent cut at most \((1+2A(2m+1))^n<D\). Taking \(k=\lceil C_{13}\log(2+N)\rceil\) large enough gives the analogue of (E3) uniformly on these successful schedules.

For (E4) it suffices to append one successful deterministic future list to the given past. This requires no measurability in time. The same conclusion applies to the reverse time orientation. For (E5) with iid scheduling include each time index in its tick's observed symbol. Conditional on any earlier prefix, the target law of the next block's times is the fixed product law \(\lambda\). In the competing law conditioned on the restrictions, let that schedule law be \(\lambda'\ll\lambda\). Given the schedule the conditional hidden path still factors through the cut sites with the same jump cap. The site restrictions produce a time-dependent transition law on the same support, since all later times can be averaged in the terminal likelihood. On each successful schedule the conditional total variation distance of the ordinary output blocks is at least \(c N^{-\beta}\). If \(\lambda'\) assigns the good schedules at least half their target probability, the conditional divergence term in the chain rule is bounded below by an inverse polynomial. Otherwise the divergence of the schedules themselves is bounded below by an inverse polynomial by Pinsker. Thus after changing the exponent and constants, (E5) holds with the same logarithmic spacing. The unconditioned site chain has transition \(\bar P\), so (E6)–(E7) hold for this step. The result does not assert a gap or the same escape bound at every deterministic time.

## 7. Scope

The entropy argument suppresses long visits to a small alphabet of **sites**, even with exterior information or widely spaced constraints. It forces diffuseness and large excursions in a putative placement below \(d\). It does not give an upper bound on the mass tails of such a realization. In particular a countable distribution with a polynomial tail can have finite Shannon entropy and infinite small-order Rényi entropies simultaneously. The unrestricted directed question therefore remains beyond these estimates.
