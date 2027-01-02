# How accurately must an unmarked clock tick?

For every fixed height bound the weak cosine inverse survives **arbitrary pairwise log errors strictly below a quarter of the common unit**, in addition to the locally vanishing drift in V13. The arithmetic argument by itself gives a sixth. A comparison of typical split laws removes the remaining clock alias. Sections RC4–RC5 use the onset calculations of the companion note and apply only in the stated weak window.

## RC1. Review and conventions

I find no blocking issue in the equal-length argument C1–C6 or the bounded-height rational argument C7–C15 of [commensurate](commensurate.md). In the latter the integer costs are coprime. The height bound is used in the comparison of the return profiles and in isolating one block cost. The lattice reconstruction itself needs no such bound.

* The normalized distances at the short onset are \(1\) or at least \(3\), with relative errors tending to zero because \(ek\to0\). The run forced through the first \(k-2\) digits after the initial sign also bounds the probabilities in the short strip at the join of the two test windows.
* The partial-threshold convention in C10 matters. A positive probability at a finite parameter does not by itself survive after the normalizing limit. At the first **positive limiting** entry the dyadic threshold is non-atomic even with the preceding digit fixed. For \(n<m\) the candidate with \(u\ge1\) extra letters at the next \(m\)-offset needs \(u\equiv0\bmod(m-n)\) and \(un\le m-n\). Thus only \(n=1,\ u=m-1\) survives, and the factor \(2^{-m}\) in its upper bound is correct.
* For C15 the alternating or repeating sign of a forced block is determined by the previous endpoint. A global reversal of the resulting sequence preserves the potential. In the exceptional clock \((1,2)\) the two variable-length blocks have distinct first digits once the preceding sign is set. Thus their Gibbs sum really is a pressure on free choices with a common **elapsed** cost, even though the word lengths differ.

For [UM and UN](unmarked.md), the two-dimensional limit-of-ratios statistic uses the past state, while the uniform fine-net statistic uses conditional probabilities. The choice of two prefixes in the same first-sign piece allows a single fifth point in the opposite piece. Uniform \(L^2\) control and \(L^1\) compactness of the intersection indicators justify passage between nearby chart tests even when intersections have no interior. In the finite-net entropy comparison, a selected representative is determined after its stopping prefix. Thus the entropy of its continuation is zero, and the only loss in counting \(k\)-blocks is at the initial boundary. Equality in entropy concavity then identifies the whole limiting conditional law by countably many finite marginals. The sign of the pressure curvature in UM11 is positive, and \(D=\xi-(s/t)\psi\) indeed has pair coefficients \(\tfrac12 b^{5j}-\tfrac12 b^{3j}-5b^j\) at first order. In UA4, varying arbitrarily late free digits after passing to a common cylinder is sufficient even for a negative depth shift. No finite autocorrelation inversion is needed. These checks use the earlier transfer and dimension results cited in those notes as inputs.

Keep the weak window \(A=2\rho-1/30\ge1/10\) and the two clocks of C. Write the true costs as \(\ell m,\ell n\), with \(m,n\) coprime positive integers. Equal lengths mean \(m=n=1\). The initial root convention in the comparison clock is immaterial. Let \(j(w)\) be the integer cost through prefix \(w\). A visible branch means a genuine split of the fiber. For a branch \(B\) write \(L_B=-\log\operatorname{diam} B\) using the chain metric of [V §7](variational.md) if necessary.

## RC2. A local error model with nonvanishing noise

Allow the following errors on the supplied compatible metric, where \(w=x\wedge x'\) and all statements are uniform at growing depth:
\[
 -\log d(x,x')=\ell j(w)+E(w)+N(x,x'),\qquad
      \max_{|w|=h,i=\pm}|E(wi)-E(w)|\to0,\quad
      \limsup_{|w|\to\infty}|N(x,x')|\le\delta\ell .              \tag{RC1}
\]
The drift \(E\) may be unbounded. The pair errors may be arbitrary and correlated, including adversarial errors without any statistical model. One may add any unknown constant to all log distances.

For \(\delta<1/2\) the deep tree is preserved by the chain metric. In fact the main log separation of adjacent prefix levels increases by at least \(\ell-o(1)\), and the pair error loses at most \(2\delta\ell+o(1)\). Thus the two pieces at a deep split have diameter below every cross distance. Each sufficiently shallow exit costs more by compact separation of the finitely many shallow pieces. As in V §7.1 the chain metric is a compatible ultrametric and the deep positive-diameter balls are exactly the split cylinders, with
\[
                         L_B=\ell j(w)+E(w)+N_B,\quad
                         |N_B|\le(\delta+o(1))\ell .
\]
Here the cross distance giving that branch is attained by compactness. All subset dimensions are unchanged by (RC1) since \(E(w)=o(|w|)\) uniformly. A bounded log difference between nested deep branches forces a bounded true depth difference.

The more general intrinsic hypothesis used below is this: the deep hierarchy is correct, log cost errors are uniformly sublinear, bounded log intervals contain only bounded true depth increments, bounded true depth increments have bounded log length, and along every fixed bounded-length chain fragment of nested branches, the errors \(L_B-\ell j(w)\) have **range** at most \((\theta+o(1))\ell\) at growing depth. Equation (RC1) gives \(\theta=2\delta\). Bounds on the range over a whole fragment are stronger than just summing bounds on the individual edges.

**Theorem RC.** The exact clock and sign-process inverse of C persists under this intrinsic error model whenever \(\theta<1/3\), in particular under (RC1) for \(\delta<1/6\). The original bound \(M\) on the integer heights is kept for identifying the process in a common weak window. The recovery of the unit \(\ell\) and the decoding of each bounded elapsed-time pattern hold **without** a height bound. No accuracy parameter below the displayed threshold is needed as input.

### Rich chains

There is a fixed integer \(g_0\) such that for every \(g\ge g_0\) and every \(r\ge1\), a typical fiber contains arbitrarily deep nested split chains with true elapsed costs
\[
                             0,g,2g,\ldots,rg                     \tag{RC2}
\]
relative to the first vertex, in integer units. Extra splits along the way are allowed. More generally one can prescribe any finite list of consecutive elapsed gaps at least \(g_0\), where the listed vertices need not be consecutive in the full tree.

Indeed an initial sign followed by a sufficiently long run of its opposite forces **all continuations** into the overlap at that starting site, by uniform contraction and strictly positive overlap. In the sign convention fix such a prefix and complete its cost to \(g\) by appending suitable numbers of the two signs, possible for all sufficiently large integers by coprimality. In the comparison convention choose the starting sign to agree with the preceding one, force the opposite run, and continue with any pattern of agreement and change achieving the remaining cost. If necessary reflect the whole block depending on the preceding sign. Thus the blocks concatenate at will, and one last forced prefix ensures the terminal split. A full-support generic code on the fiber realizes each such finite word arbitrarily late. The generic-code conclusion used in C supplies one, and countably many words suffice. Alternatively the same argument works on every nonempty relatively open subpiece by taking the countable family of prefix charts.


### An intrinsic period from residues of nested fragments

For a finite nested chain \(B_0\supsetneq\cdots\supsetneq B_j\), take all limits of
\[
                       (0,L_{B_1}-L_{B_0},\ldots,L_{B_j}-L_{B_0})
\]
along chains with \(L_{B_0}\to\infty\) and bounded spread. Allow every finite \(j\) and every finite spread bound. For \(s>0\) put \(\Omega(s)\) equal to the supremum, over these vectors, of the shortest closed arc length on the unit circle containing all their entries divided by \(s\) modulo one. This is a function of the unmarked metric alone.

Then
\[
                \boxed{\quad\ell=\max\{s>0:\Omega(s)\le1/3\}.\quad} \tag{RC3}
\]
Indeed \(\Omega(\ell)\le\theta\). For \(s>\ell\) write \(r=\ell/s\in(0,1)\). If \(r=p/q\) is rational in lowest terms, choose \(g\ge g_0\) coprime to \(q\) and take (RC2) through \(q-1\) gaps. Pass to a convergent subsequence of the observed finite vectors. The true residues form the equally spaced \(q\)-point grid, whose least covering arc has length \(1-1/q\). The vector of additive errors after division by \(s\) has range at most \(\theta r\) in the limit. Subtracting that interval of errors from a covering arc for the observed residues yields
\[
                    1-\frac1q\le\Omega(s)+\theta r .
\]
But \(r\le(q-1)/q\), and \(1/3+\theta r<1-1/q\) for every \(q\ge2\). In the irrational case any fixed \(g\ge g_0\) gives arbitrarily dense residue lists, so the left side can be replaced by 1, again impossible. This proves (RC3). Using all residues together, rather than testing the distance of each pair to an integer, is what gives the stated constant.

Once \(\ell\) is known, rounding each bounded nested log difference divided by \(\ell\) to the nearest integer gives the true elapsed cost at all sufficiently deep occurrences, for **any** \(\theta<1/2\). In a prescribed finite pattern the relevant log differences are bounded and only finitely many comparisons are needed. Conversely every prescribed elapsed cost can be looked for within the corresponding bounded interval. Elapsed-time frequencies measured up to log scale \(L\) have the same limits as before because the cumulative error is \(o(L)\) and positive costs bound the number of affected end positions. Existence and dimension of all exact frequency levels therefore remain unchanged. C8–C15 and the equal-clock argument apply. This proves the theorem, including on any nonempty clopen piece of a typical fiber: each occupied cylinder has the same full dimension by prefix reduction and its maximal generic frequencies are unchanged after deleting that finite prefix. Upper bounds for a fixed wrong frequency only improve by restriction.

### Comparison with a reference clock

Suppose the same observation admits two descriptions as above, with units \(\ell_1<\ell_2\) and ranges \(\theta_1,\theta_2\). The proof actually gives the necessary condition
\[
 \theta_2+(\ell_1/\ell_2)\theta_1\ge
 \begin{cases}
      1-1/q,&\ell_1/\ell_2=p/q\text{ in lowest terms},\\
      1,&\ell_1/\ell_2\text{ irrational}.
 \end{cases}                                                     \tag{RC4}
\]
Thus if **one candidate has exact increments** (or V13 drift), the other having \(\theta<1/2\) suffices to force the same unit. At this noise level the bounded patterns are then decoded exactly. In particular no different bounded-height commensurate clock can imitate a typical exact equal-step fiber with pairwise log errors below one quarter of its own proposed unit in (RC1). The resulting separation is between full metric records, not merely their dimensions.

### Boundary of the arithmetic argument

The uniform \(1/3\) in (RC3) cannot be raised using only rich chains, the hierarchy and the bounded-range error assumption. Here is a compact binary-tree example, **not** claimed to be a cosine fiber. Along one infinite spine take true integer labels \(n_i\) increasing by successive gaps from a sequence of integers at least 6 containing every finite such gap list arbitrarily late. Attach a new binary subtree at each spine vertex. On such a subtree use, for example, constant gaps of 6. This is a compact perfect ultrametric boundary, with arbitrarily long chains of all the prescribed types. Give the same vertices the second integer labels \(m_i=\lfloor n_i/2\rfloor\) throughout the tree. The labels remain strictly increasing and are rich in the second model too, since any prescribed large gaps there lift to even gaps in the first. Both assignments can be realized by unary subdivisions of a binary tree.

Use units \(1\) and \(2\), with offsets \(0\) and \(1/2\). At a vertex of first label \(n\) use the observed log diameter
\[
              n+\tfrac16\quad(n\ {\rm even}),\qquad
              n-\tfrac16\quad(n\ {\rm odd}).
\]
The deviations from \(n\) have absolute value \(1/6\). The deviations from \(2\lfloor n/2\rfloor+1/2\) have absolute value \(1/3\), again one sixth of the corresponding unit. Each description thus has range exactly one third in its own units. Both are compatible with the same observation. With one exact reference the analogous arithmetic obstruction at range \(1/2\) uses observed log diameters \(n\) and the same second description. This example establishes the precision threshold for the arithmetic extraction argument, with no assertion that the additional stationary statistics cannot improve it for the cosine family.


## RC3. The split law rules out every possible alias except one

The preceding arithmetic test uses no probabilities. A stronger necessary condition uses a probability extracted from elongated chains in the same unmarked metric. Assume each model has local range \(\theta_i<1/2\), in particular (RC1) with pair noise below one quarter of its own unit. Then either the units coincide, or

* the coarser unit is exactly **twice** the finer one, and
* in the common sufficiently weak bounded-height window both clocks are comparison clocks, allowing an equal clock as the degenerate comparison clock. The finer integer agreement cost is twice the coarser one, and the finer change cost is odd.

In particular at these error levels the complete process-and-clock inverse holds against all the stated competitors when a two-speed **sign** clock is present. It holds among equal clocks, and also among comparison clocks with odd agreement costs. Sections RC4–RC5 resolve the exceptional two-to-one case using local onset probabilities.

### The intrinsic stationary process at integer ticks

In a model let \(\eta\) be the equilibrium law of \(\phi-Dc\) as in C7, \(c\) the positive integer cost and \(D=\ell\dim_H E_y\). Make a bi-infinite binary sequence at integer ticks by writing a one at each true split time and zeros everywhere else, inserting \(c-1\) zero positions after each digit tick of cost \(c\). In stationarity use the integer suspension measure, weighting a digit by its cost, then choosing a phase uniformly in that digit. Denote the resulting tick process by \(X\). Its one and two point intensities are the \(B_0,B_s\) of C8.

This process is mixing. In the sign clock the base is the full two-sided Gibbs shift, and the roof depends on one digit. In the comparison clock first factor by simultaneous sign reversal: the comparison symbols \(r_i=z_{i-1}z_i\) determine the signs up to that one reversal. The split indicator descends to these symbols, by the reflection symmetry of the charts and their overlaps. The comparison law is a full-shift Gibbs law of a Hölder potential. Indeed the sign-symmetric representative of \(\phi\) descends to the comparisons, with a fixed one-index shift where necessary; agreement of long comparison words determines the corresponding sign words up to reflection. A comparison cylinder has two lifted sign cylinders with identical Gibbs bounds up to a bounded endpoint term. The comparison cost now depends on one letter. In either case the integer suspension is a finite-state edge shift with states \((i,j)\) where \(0\le j<c(i)\), with deterministic phase advance and both choices at a reset. It is irreducible and aperiodic since the two return lengths are coprime. The suspension measure is Gibbs: put the normalized pressure-zero base potential at phase zero and zero elsewhere. A suspended cylinder fixes the traversed digits, and at either end only one bounded prefix or suffix cost is lost. This gives the Gibbs bounds at pressure zero. Mixing follows by the usual Hölder transfer gap on this mixing shift of finite type. The binary split process is its measurable factor. Passing to comparisons here avoids a possible period-two obstruction in the suspension of the unquotiented signs.

### A common long segment in two proposed descriptions

An individual point generic for the two required maximizing laws is not presumed. Instead there are points \(z_N\) in the supplied space and increasing observed log budgets \(L_N\to\infty\) such that the code prefixes up to those budgets have empirical laws tending to the respective \(\eta\) in **both** descriptions. To verify this, in each model stop the true integer budget at \(L/\ell\), within one digit cost. For each fixed neighborhood of its \(\eta\), prefixes avoiding that neighborhood at stopping have counting rate at most \(\dim_H E_y-\delta\) per unit log budget with \(\delta>0\). This is the strict ratio gap and the upper count used in C §2, applied on the invariant compacta away from the maximizing law. More explicitly, cover those invariant laws by finitely many empirical neighborhoods with upper rates \(h_\rho+\rho(\phi)+\epsilon\) per digit and costs close to \(\rho(c)\), using F §5.5. The allowed depths are \(O(L)\), and the noninvariant complement of these neighborhoods and the good neighborhood contains no empirical limits. Partial variations inside a prefix vanish in the empirical average. All stopped cylinders have measured diameter at most \(\exp(-L+o(L))\). The union of the two bad families cannot cover the supplied space for arbitrarily large \(L\), since this would give a Hausdorff dimension strictly below its actual common dimension. Shrink the neighborhoods successively and take increasing budgets. Truncating at observed rather than true log budget changes only \(o(L)\) digits by uniform sublinearity.

For these segments all fixed-word empirical tick frequencies converge to their stationary ones in each model. Indeed this is the generic-window argument of C §1.2 along empirical limits, applied to finite tick blocks. Positive costs require only boundedly many surrounding digits. Initial phases and endpoint tests produce negligible errors, using the zero-mass discontinuity sets there. The resulting number of splits is asymptotic to \(B_0 L/\ell\), strictly positive in rate. Up to an \(o(L)\) end error the splits are the same observed vertices in the two descriptions.

Now root each pair of segments at a uniformly chosen common split, retaining the two binary tick sequences centered there. Extend the ends by zeros, and pass to a joint weak limit on the compact product of two sequence spaces. Each marginal is its stationary tick law **conditioned on a split at zero**, by the empirical frequencies. In particular almost surely in this joining the individual sequences have ordinary limiting frequencies of every finite pattern in every residue class modulo every fixed positive integer, with each residue equally weighted. This follows by mixing and the ergodic theorem applied to powers of the tick shift, then conditioning on an event of positive measure. No ergodicity of the joining is required.

### Comparing the two residues

Let the fine and coarse sequences of such a pair be \(X,Y\), and write their respective units as \(\ell_1<\ell_2\). By (RC4) their ratio is rational, say \(p/q\) in lowest terms. Pair the one positions \(i\) of \(X\) and \(j\) of \(Y\) by their ordinal displacement from the common root. There are infinitely many in both directions. The integers
\[
                              p i-q j
\]
over **all** such pairs have range at most \(p\theta_1+q\theta_2<(p+q)/2\). Indeed every finite set of matches is witnessed in bounded windows around a root, and the two true elapsed differences there differ only by the difference of the two local errors. A bounded window in either description gives a bounded log window and hence a bounded window in the other. Taking the joint limit and then countably many finite sets of matches gives the assertion. The root is at growing depth in probability.

The range must contain all residue classes modulo \(q\) because \(X\) visits all of them. Thus \(q-1<(p+q)/2\), so \(p=q-1\), and the allowable integers are exactly \(q\) consecutive values. Each \(i\bmod q\) determines exactly one of them and hence one \(j\bmod p\). If \(p>1\) this contradicts uniform residue frequencies: every fine residue occurs in fraction \(1/q\) of the split list, whereas every coarse residue needs fraction \(1/p\). No integer multiple of \(1/q\) equals \(1/p\). Consequently \(p=1,q=2\).

In this last case the matched limits satisfy
\[
                       Y_j=X_{2j}+X_{2j+\varepsilon}
                  \qquad\text{for all }j,\quad \varepsilon=\pm1, \tag{RC5}
\]
since the two integers in the range of \(i-2j\) include zero. The two summands can never both be one. Empirical frequencies along residue classes therefore give
\[
 B^{c}_0=2 B^f_0,\qquad
 B^c_s=B^f_{2s-1}+2B^f_{2s}+B^f_{2s+1}\quad(s\ge1).            \tag{RC6}
\]
These identities are exact and the same for either sign in (RC5). More generally the coarse process law is the image of the fine law by grouping disjoint neighboring pairs and adding. The two phases give the same law by stationarity.

### Comparing the weak-window profiles

Use a contradiction sequence with bounded heights in a shrinking weak window and fix all integer costs by a subsequence. Here \(D_c=2D_f\), so \(K_f=K_c+1\) in C §2.1. Write \(F_c,F_f\) for the corresponding limiting right sides of C9. Summing (RC6) yields
\[
                         F_c(\lambda)=\tfrac12 F_f(2\lambda).
\]
Indeed the end contributions and the \(O(1)\) change of cutoff are \(O((B^f_0)^2)\) per omitted term by the pair estimates of C9, negligible after division by \(K_c(B^c_0)^2\). A two-onset profile would force both fine integer lengths to be double the corresponding coarse lengths, contradicting coprimality. Thus both candidates are single-onset comparison clocks, with agreement costs \(m_f=2m_c\). Coprimality forces \(n_f\) odd. This proves RC3. It is a common-window statement for each fixed height bound. The reduction to the dyadic pairing (RC5) itself did not use a height bound.


## RC4. Ruling out the dyadic pairing when one clock is equal

In fact (RC5) is impossible whenever the coarse comparison agreement cost is \(m_c=1\). This includes **every** comparison of an equal-step clock against a different bounded-height candidate. Thus in the common sufficiently weak window both candidate metrics may have pair errors strictly below one quarter of their own units in (RC1). One need not give either metric exact calibration or vanishing local errors.

We give the details of the onset tests to handle partial acceptance. Work by subsequences exactly as in C10–C12, using \(D_c=2D_f\). Express physical gaps in coarse units, so the respective comparison costs are
\[
                    (1,n),\qquad (1,z),\quad z=t+\tfrac12,
                         \qquad n\ge1,\quad t\ge0
\]
with integer \(n,t\). The fine costs in fine units are \((2,2t+1)\). Use \(J_c,J_f\) and limiting thresholds \(Q_c,Q_f\) as defined by C10–C11 for each experiment, with the star understood. Since the logarithmic reference indices differ by one, the \(J\)'s differ by a fixed integer after extraction. For each threshold its maximum is at most 2 and greater than 1, and its max/min ratio is less than \(1.01\) (one may use \(1.003\) directly from C2). Write
\[
     F_i=\Pr(Q_i>1),\quad G_i=\Pr(Q_i>3/2),\qquad
     R=\frac{\mathbb E Q_c}{\mathbb E Q_f}
          =2^{J_c-J_f}\frac{1+n}{1+z}.                         \tag{RC7}
\]
The last equality uses \(P_0\sim D\bar c\). The preceding-sign series has mean zero. Since \(\max Q_i>1\), we have \(\mathbb E Q_i>1/1.01\), hence \(1/(2\cdot1.01)<R<2\cdot1.01\).

Write \(C_s=B_s/B_0\). Equation (RC6) assigns the entire contribution of each integer physical gap in the fine model to that integer, and half of each half-integer contribution to each neighboring integer. We compare **limiting** coefficients as in C10. For each possible word of length \(J_i+l\) and each entry condition the coefficient in units of \(2^{-J_i}\) is
\[
                    b_v\,2^{-l}\Pr(2^l Q_i>2v+1),
                    \qquad 0.99<b_v<1.01
\]
by C12. The coefficient \(b_v\) may differ between models. Let \(s_0\) be the first integer with positive limiting coefficient. Since every word has at least one change and at most \(2+l\), and all costs are positive, C13 and the half-rounding rule give
\[
              s_0=J_c+n-1
                 =\begin{cases}
                    J_f+t-1,& t\ge1,\\
                    J_f-1,& t=0 .
                   \end{cases}                                 \tag{RC8}
\]
For \(t=0\) increasing \(l\) raises the minimum real cost by \(l/2\). In particular \(l=1\) may also contribute to this first **rounded** entry.

### The half-cost case \(t=0\)

Then \(R=2^{-n}(1+n)/(3/2)\), excluding \(n\ge3\). For \(n=1,2\) one has \(\min Q_f>1.45\) by (RC7). At \(s_0\) the fine model has the zero word with both changes at level \(J_f\), plus half the weight of the other entry there, and at most half the weight of one length-\(J_f+1\) word with three changes. Consequently its coefficient is at most \(1.01(1+1/2+1/4)2^{-n}\) in units of \(2^{-J_c}\). In the coarse model the first coefficient is \(2b_0F_c\) if \(n=1\), and \(b_0 F_c\) if \(n=2\). Thus \(0<F_c<1\) in both cases. In particular the minimum of \(Q_c\) is strictly less than 1 by non-atomicity.

Now count **two successive minimum gaps**, i.e. splits at \(0,s_0,2s_0\) conditional on a split at zero. In the coarse model the probability is \(o(2^{-2J_c})\). Indeed the only leading word for either gap has length \(J_c\) and its initial sign followed by the opposite run, with either entry if \(n=1\). All shorter words have failed limiting thresholds at the first gap, and longer ones cost too much. At the second gap the past directly following that word tends to a constant-sign history, where \(S(p)\) is maximal, thus \(Q_c\) minimal. Even the zero word at that length fails by a fixed margin. For precision, if the first gap has a shorter candidate whose C11 probability tends to zero, the initial threshold strip or impossible bits cost \(o(2^{-J_c})\) before appending the second prescribed run. There are boundedly many possible physical depths \(J_c+O(1)\) and bounded suffix choices in both gaps. Appending the second run costs \(O(2^{-J_c})\), and the last terminal split costs \(O(P_0)\), under the same finite-window fair comparison as C12, so division by the initial split probability gives the stated negligible order.

In the fine model the zero word of length \(J_f\) with both changes can be repeated twice with the prescribed entry each time. Each imposes a true gap exactly \(s_0\) in coarse units. By the uniform lower threshold \(>1.45\), each earlier split is forced by the following one. The conditional probability of this double event is at least \(c\,2^{-2J_f}\), \(c>0\), by the word comparison and the terminal split lower bound at order \(P_0\). Under (RC5) it supplies a fixed positive fraction of that order to the coarse conditional double event. This contradicts the previous estimate.


### The remaining half-integer cases \(t\ge1\)

For the next counts use units \(2^{-J_c}\), and write \(c_j\) for the common limiting coefficient at \(s_0+j\). Put \(R_0=2^{t-n}\), the conversion from fine to coarse coefficient units. Use \(b_0,b_1\) for the factors on the coarse side and primes for those on the fine side. The first two coefficients are
\[
 \begin{array}{c|cc}
 &c_0&c_1\\ \hline
 n=1&2b_0F_c&b_0+b_1G_c\\
 n=2&b_0F_c&c_0+b_0/2\\
 n\ge3&b_0F_c&b_0/2\\ \hline
 \text{fine}&R_0 b'_0 F_f/2&
 c_0+R_0 b'_0/4+{\bf1}_{t=1}R_0 b'_0F_f .
 \end{array}                                                     \tag{RC9}
\]
For the fine row the minimum true gap is \(s_0+1/2\), from the one-change word. Its other entry has true cost \(s_0+t\). One extra digit and still just one change gives the zero suffix at \(s_0+3/2\). No other word reaches either of these first two bins. More generally below offset \(t\) only one-change words contribute on the fine side.

If \(n=1\) then \(R=2^t/(t+3/2)\), excluding \(t\ge4\). For \(t=1\), \(R=0.8\), so \(F_f=1\) and the first coefficient gives \(F_c<0.26\). This forces \(G_c=0\), and the coarse second coefficient is at most \(1.01\), versus at least \(1.75\cdot0.99\) on the fine side. For \(t=2\) one has \(F_c=1\), making the first coefficient too large for the fine side. For \(t=3\) again \(F_c=1\), and the fine second coefficient is at least \(c_0+0.99\), exceeding the coarse bound \(2.02\).

Take \(n\ge2\). Formula (RC7) excludes \(t\le n-2\) and \(t\ge n+2\): for the lower boundary \(t=n-2\ge1\) the ratio is at most \(0.4\); for the upper boundary \(t=n+2\) it is at least \(4(3)/(5.5)>2.02\). The ratio increases with \(t\). There are three cases.

* \(t=n-1\). The mean ratio forces \(F_f=1\). For \(n\ge3\) the fine second coefficient is \(3b'_0/8\), versus \(b_0/2\). For \(n=2\) subtract \(c_0\) from each second coefficient: the fine difference is \(5b'_0/8\), versus \(b_0/2\).
* \(t=n\). If \(n=2\), the differences from \(c_0\) are \(b'_0/4\) and \(b_0/2\). For \(n\ge3\), equality of the two second coefficients forces \(0.239<c_0<0.261\). At offset two the fine coefficient is \(3b'_0/8\), from the two adjacent rounded one-change words. For \(n\ge4\) the coarse coefficient is \(b_0/4\); for \(n=3\) it is \(b_0/4+c_0\). Both contradict equality.
* \(t=n+1\). The ratio \(2(1+n)/(n+5/2)\) gives \(F_c=1\). For \(n\ge3\) the second coefficient on the fine side is already at least \(c_0+0.495\), exceeding the coarse value. It remains to check \(n=2,t=3\). At offset two the fine coefficient is \(3b'_0/4\), while the coarse coefficient is \(3b_0/4+b_1G_c/2\), so \(G_c<0.031\) and \(\max Q_c<1.52\). At offset three the coarse side can contain the zero word with \(l=3\), the zero word with \(l=2\) and the other entry, the \(l=2\) word with a single final switch \(v=1\) and cheaper entry, and the \(l=1\) switched word with the other entry. The \(l=2,v=3\) word is excluded by the threshold. Their total is at most \(1.01(1/8+1/4+1/4+0.031/2)\). The fine side has its other entry at \(l=0\) of weight \(2c_0\), impossible.

This exhausts all the dyadic aliases for \(m_c=1\). In particular an equal clock cannot be the fine candidate by RC3 and cannot be the coarse one here. Together with C, (RC3)–(RC9) prove that a typical equal-length fiber is identified even among all bounded-height commensurate alternatives when both records have arbitrary local pair errors strictly below a quarter of their own unit. The arithmetic tree example in RC2 shows why the dynamics must enter this stronger conclusion.


## RC5. Completing the exclusion for all bounded heights

The same double-gap test resolves the remaining dyadic cases with \(m=m_c\ge2\). Consequently the complete commensurate inverse holds for **both** conventions, including unknown equal lengths, whenever both local error ranges are strictly below half a unit. In (RC1) this means arbitrary pairwise log noise strictly below **one quarter of the respective unit**, in addition to the permitted drift.

As before compare a hypothetical subsequence in a shrinking common weak window with fixed integer pairs. Express costs in the coarse unit, writing \((m,n)\) and \((m,z)\) with \(z=t+1/2,\ t\ge0\) integral in its integer part. Here \(n\ne m\) by coprimality. Write \(h=J_c-J_f\). The thresholds, probabilities and coefficient notation are those of RC4 with
\[
                  R=2^h\frac{m+n}{m+z}.
\]
The first positive limiting index satisfies
\[
 s_0=mJ_c+\begin{cases}n-m&n>m,\\2(n-m)&n<m,\end{cases}
     =mJ_f+\begin{cases}t-m&z>m,\\2(z-m)&z<m.\end{cases}        \tag{RC10}
\]
An offset \(j\) below always means \(s_0+j\); coefficients are in units \(2^{-J_c}\) unless indicated otherwise. The same rounded C12 rule holds.

We record two consequences of the minimal-gap test to address threshold edges. A coarse minimum can only use the zero suffix at length \(J_c\) with its cheaper entry in a positive limiting single contribution. If \(\min Q_c>1\), this word can be repeated with positive conditional probability of order \(2^{-2J_c}\); if \(F_c<1\), the double event is \(o(2^{-2J_c})\). The proof is exactly the constant-past argument in RC4. For \(z<m\) the fine minimum has true integer cost, from that same zero pattern and two changes. When \(\min Q_f>1\) it too can be repeated, contributing positively at order \(2^{-2J_f}\) to the grouped double event. When \(F_f<1\) and \(z>1/2\), the grouped double event is negligible: the first rounded minimum can then use only the zero suffix at \(J_f\), with either entry if \(m-z=1/2\), and the next zero pattern fails on the limiting constant past. In fact \(z\ge3/2\) rules out all longer words in the first bin. A shorter length in the first gap has negligible joint contribution by the initial threshold strip, and in the second gap fails at the limiting past. These estimates have the same finite-window justification as in RC4.

For \(z>m\), the only positive leading contribution to the fine rounded minimum comes from a true cost \(s_0+1/2\), the zero word with one change. **Two** such successive true gaps cannot give grouped minima twice: the sum would be \(2s_0+1\), whereas the fine offsets within the two endpoint groups can change the measured sum by at most \(1/2\). The following check is needed because the second gap sees a forced history. Given that first zero word, the second gap of length below \(J_f\) needs a limiting threshold at least \(2\) at the constant history. This is impossible since \(Q_f\) has a nonconstant distribution and maximum at most 2. At length \(J_f\) only the zero word passes, and the other entry has cost at least \(s_0+1\). Longer words cost too much. Negligible first-gap alternatives have negligible double contribution as before. Thus this fine grouped double event is always negligible.

### A fine change more expensive than an agreement

Take \(z>m\). If \(n<m\), equation (RC10) gives \(mh=t-m+2(m-n)\), hence \(h\ge1\), and
\[
              R=\frac{2^h(m+n)}{mh+2n+1/2} .
\]
This increases with \(h\ge1\) and already exceeds \(1.2\) at 1. Thus \(\min Q_c>1\), contradicting the fine double-gap test.

If \(n>m\), the fine minimum contributes positively also at offset one by the other rounding of its half-integer cost. Since a longer coarse word costs at least \(m\) extra, we must have \(n=m+1\). Equation (RC10) now gives \(t=n+mh\), so \(h\ge0\). At offset \(m\) the coarse coefficient is precisely \(b_0/2\), while at least \(2^h b'_0/4\) comes from the fine one-change word with one additional digit. Thus \(h\le1\).

For \(h=0\), the first coefficient forces \(F_c\le1.01/(2\cdot0.99)\), hence \(G_c=0\). At offset \(m+1\) the coarse coefficient is \(b_0/2\) and the fine coefficient \(b'_0/4\). Indeed the fine other entry with zero extra digits is at offset two, while the two-change words with one extra digit begin at offset \(m+2\). Two extra digits cost at least \(2m\) in either model. This is impossible.

For \(h=1\), \(R=4/3\), hence \(F_c=1\). At offset \(m+1\) the fine coefficient is \(b'_0/2\) and the coarse coefficient \(b_0/2+b_1G_c/2\), so \(G_c<0.021\). At offset \(m+2\) the fine other entry at zero extra digits contributes \(2c_0\). The coarse side has at most \(b_1G_c/2\) plus \(b_0/4\) if \(m=2\), since only then can two extra digits occur. This contradiction excludes \(z>m\).

### A fine change cheaper than an agreement

Take \(z<m\). The coarse minimum coefficient is \(b_0 F_c\). For the fine one the only possible extras are the half weight of the other entry when \(m-z=1/2\), and the half weight of the one-digit maximal-change word when \(z=1/2\). These cases are disjoint for \(m\ge2\). Therefore
\[
                   2^h b'_0F_f\le c_0\le 2^h(1.5)(1.01).       \tag{RC11}
\]

If \(n>m\), put \(h'=-h\). Equation (RC10) gives \(mh'=m+n-2z>0\), and
\[
                      R=2^{-h'}\frac{mh'+2z}{m+z}\le3/4.
\]
The maximum occurs at \(h'=1\) and \(z\le m\). Consequently \(\min Q_f>1\), and \(F_c<1\) by (RC11). This contradicts the double-gap test.

If \(n<m\), then \(mh=2(z-n)\) is odd, nonzero and strictly between \(-2m\) and \(2m\). Thus \(h=\pm1\). For \(h=-1\), \(z=n-m/2\), and
\[
                   R=\frac{m+n}{m+2n}<3/4
\]
since \(n>m/2\). Again \(\min Q_f>1\) and \(F_c<1\), impossible. For \(h=1\), \(z=n+m/2>1/2\), and
\[
                   R=2\frac{m+n}{1.5m+n}>4/3 .
\]
Now \(\min Q_c>1\) and (RC11) gives \(F_f\le1.01/(2\cdot0.99)\). This contradicts the opposite double-gap conclusion. All possibilities have been exhausted.

**Conclusion.** For each finite height bound, in a sufficiently weak common window the intrinsic unit and both costs, the clock convention up to the equal case, and the law are uniquely determined under \(\theta<1/2\). The reconstruction can compare all admissible units and their rounded pattern laws. It need not know either noise amplitude. The simpler maximum rule (RC3) alone applies at the stricter threshold \(1/3\). The metric-record result is an identifiability statement for infinite records. It does not assert stable estimates from finite samples, nor does it assert sharpness of the one-quarter bound for this dynamical family.
