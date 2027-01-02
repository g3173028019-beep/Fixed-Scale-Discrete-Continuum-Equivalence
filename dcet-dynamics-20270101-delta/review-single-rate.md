# Greedy use of one additional time at a single rate

## RS1. Review

I find no blocking issue in [Theorem S and §§1–7](single-rate.md).

* The two measured Taylor coefficients give deterministic inversion on the exclusive part in **both** models, since the conditional variance there vanishes. Atoms propagate to a purely atomic stationary measure in a scalar-update source by forward invariance of the countable update orbit and ergodicity. In the nonatomic case the preimage exceptions of any fixed monotone composition are null by the uniform lower bound on the probability of its finite word.
* For two decreasing branches, a single branch cannot take both endpoints to the opposite ones, because the diameters of its iterated images shrink. Thus each of the two required endpoint choices is exclusive, and their composition is increasing on the compact range. The cutoff \(c\) can be chosen outside all the indicated exceptional preimages, using full support and absence of an endpoint atom.
* The reverse implication in (3) for the unrestricted competitor needs the equality of masses. The candidate tail weight \(b_w\) is known on the event where the path is realized. The integral over all input tails in \(D\) of this same positive weight already equals the entire permitted mass. This forces the path to be realized almost surely on that input set. The argument does not presume an update outside the exclusive region.
* In the two nested inductions in (4)–(5), each occurrence of the unobserved series costs \(k+1\) powers of \(t\). At degree \(i(k+1)+n\), with \(k+1>n\), the only other terms with \(i\) occurrences use a strictly earlier second index. The derivative on the whole half-line detects the remaining signed measure since it vanishes below the support; there is no lost endpoint atom. For opposite monotonicities, generalized inverse thresholds suffice because the integral in the level variable ignores the single height of a given input.
* The entropy bound in §7 is strict. At the equality threshold the positive excursions of the centered Gibbs potential follow by the central limit theorem and invariance of the unbounded-supremum event. A zero-variance coboundary gives the maximizing-entropy measure of the full binary shift and hence the constant fair forecast. Neither case permits a nonzero absolutely continuous component at equality.

The sparse-time conclusion admits a reduction. The new argument below uses the data already acquired while crossing a gap. It need not measure a separate pair for each forecast coordinate.

## RS2. Statement

Use the unmodified binary innovation \(U_i=X_i-Q_{i+1}\), \(S_i(t)=\sum_{j\ge0}t^j U_{i+j}\) and \(R_i(t)=(1-t)S_i(t)\) of S. At each setting give the joint law of values at one fixed finite list of time indices. The settings are an unlabelled sequence of distinct rates tending to one. There is no pairing across settings.

**Theorem GS.** Let \(k\) be the largest dimension of a finite forecast vector having a nonzero absolutely continuous part, as in S §7, allowing zero. For each positive Hölder binary law there is a list of **at most \(k+1\)** time indices giving exact identification of the entire stationary law among all positive Hölder binary models. The same settings themselves are identified. In particular, for \(\operatorname{var}_n Q\le C\rho^n\) it suffices to use at most
\[
                 \left\lceil h_\nu/|\log\rho|\right\rceil
\]
times chosen sparsely. This is an upper bound on the number, not on the largest index. The list can be selected by exact-data tests on successive observation laws, without knowing the model or its value of \(k\) beforehand. These tests need not be decidable with finite precision or terminate as a numerical search when no further time is needed.

If \(k>0\), the list begins at times 0 and 1. Unknown positive gain and offset common to that whole list **at each setting** are harmless, even when they vary with the setting. At \(k=0\) use the calibrated single marginal as in S. Reversing a common orientation interchanges the two symbols.

The same \(k\) is obtained from innovation vectors instead of forecast vectors. On each of finitely many sign patterns, \(U_i=X_i-Q_{i+1}\) is a reflected translate in each coordinate of the corresponding forecast vector. A finite sum of singular measures is singular, in either direction. Stationarity permits the common one-place shift of the indices.

## RS3. Peeling with moving companion readings

The key input is a conditional form of [the singular Taylor argument](review-transfer.md). Let the two probability spaces carry bounded variables \(H,A\), where \(H\) is a finite vector, and bounded-coefficient real vector power series \(B(t),C(t)\) on \(|t|<1\), with \(B\) scalar. Suppose the joint laws
\[
                    (H,\ A+t B(t),\ C(t))
\]
agree separately for a sequence of positive \(t\) tending to zero. If the conditional distribution of \(A\) given \(H\) is singular with respect to length almost surely on the first side, then
\[
                    (H,\ A,\ B(t),\ C(t))
\]
have identical joint laws in both models for each \(0<t<1\).

Indeed the joint law of \((H,A)\) agrees by passage to zero. Disintegrate over \(H\) at the countably many observed parameters. Use tests \(f(A+tB(t))P(C(t))\) for a smooth compactly supported \(f\) and any monomial \(P\), including 1. At order \(n\) the finite Taylor expansion gives
\[
       \sum_{j=0}^n\frac{1}{j!}
       \mathbb E\left[f^{(j)}(A)\,[t^{n-j}]
                        B(t)^j P(C(t))\,\middle|\,H\right] .
\]
These coefficients agree by uniform remainders, with a single full-measure set from a countable dense smooth test family. Keep the order **zero** derivative term: positive-order coefficients of the moving companions can make it nonzero. Each difference of coefficient measures in \(A\) is singular by domination by the common conditional law. A vanishing sum of their derivatives forces each measure to vanish separately by integrating the highest number of times on the real line and descending. Thus all conditional mixed moments with a continuous weight of \(A\) agree after summing the analytic series, and compact support gives the conclusion.


## RS4. The greedy construction

The rate calibration for a single marginal is in [M](marginals.md). When two consecutive readings start the list, use the adjacent covariance-to-variance ratio after centering, then the distance between the two support maxima of the resulting scaled innovation as in S §6. It suffices thereafter to work with the joint laws of the \(S_i(t)\) at all sufficiently small \(t>0\). To justify this for **any** fixed finite list, write
\[
       R_i(t)=t^{-i}\left(R_0(t)-(1-t)\sum_{j<i}t^j U_j\right).
\]
A moment near \(t=1\) thus reduces to moments of \(R_0(t)\) with a fixed Hölder test at time zero. The transfer calculation in S §6 has at most one pole per discounted observation and all are canceled by the normalization. Analytic continuation identifies the joint moments throughout \(0<t<1\), and hence the joint laws by boundedness at each fixed \(t\).

Start with the single reading at 0. Throughout the reconstruction keep a finite history vector \(H\) of the innovations already recovered, an index \(i\) for the next unresolved coordinate, and the joint laws of \((H,S_i(t))\) on a fixed positive event \(E\) specified by \(H\). Initially \(E\) is the entire space, \(H\) is empty and \(i=0\). Maintain also a sublist \(H_*\) of chosen coordinates in \(H\) having absolutely continuous joint law on \(E\). The empty list has this property in dimension zero.

At the next coordinate \(i\), passage to zero gives \((H,U_i)\) on \(E\). There are two cases.

* If \((H_*,U_i)\) is singular on this event, then \(U_i\) is conditionally singular given \(H_*\) almost surely there. This follows by slicing a Lebesgue-null carrier and using absolute continuity of \(H_*\). It is still singular given all of \(H\) by using the same sections. Apply RS3 to \(A=U_i\), \(B(t)=S_{i+1}(t)\) using \(S_i(t)=U_i+t S_{i+1}(t)\). Append \(U_i\) to \(H\) for free and advance by one.
* Otherwise add **one time**, namely \(i+1\), to the observation list. Repeating the preceding finite steps with \(S_{i+1}(t)\) as an extra moving companion yields the joint law of
\[
                    (H,S_i(t),S_{i+1}(t))
\]
on \(E\). At earlier paid steps retain the extra coordinate when forming an exact difference, and at free steps use RS3 with all later observed coordinates as \(C(t)\). Earlier events are restrictions on recovered coordinates, independent of \(t\). The exact difference now gives \(U_i=S_i(t)-tS_{i+1}(t)\). Append it to **both** \(H\) and \(H_*\), and restrict to a positive-probability Borel part where the enlarged \(H_*\) law is absolutely continuous, by the Lebesgue decomposition. This is a common event in the two coordinate descriptions. Advance by one.

Every paid step increases \(\dim H_*\) by one. Absolute continuity under a positive restriction witnesses a nonzero absolutely continuous component in the original unrestricted marginal. Thus at most \(k\) payments can occur. If the first step is free, stationarity gives singularity of every \(U_i\) marginal and no payment ever occurs. If a payment occurs at all, the first one uses time 1.

The chosen positive event only shrinks on payment, so after a finite index a single positive event remains. All subsequent finite joint distributions on it are identified without further readings, and \({\bf1}_{U_i>0}=X_i\) recovers the binary history. Almost every restricted sample still has the word frequencies of its original ergodic law. The common restricted history distribution therefore determines that entire law. This proves GS.

Equivalently the times may be chosen in advance for the given source by the procedure above and compared against any competitor at that one fixed list. For adaptive selection, tests up to the next payment use exactly the previously acquired laws, since the next joint marginal \((H,U_i)\) is obtained before deciding to pay. A \(k\)-dimensional absolutely continuous projection need not have consecutive indices. The proof passes interleaved unknown gaps without assuming that any such consecutive projection exists.


## RS5. An exact observation hierarchy for bounded mixing processes

Here is a genuine nonidentifiability result, with an important scope distinction. It concerns bounded scalar inputs to the same discounted-sum protocol. The inputs have finite-dimensional state randomness at all observed finite times, finite positive dynamical entropy, exponential decay of cumulants at every fixed order, and zero correlations at every positive lag. They are **not asserted to be binary innovations**. This distinguishes limitations of the observation itself from questions about that additional structure.

**Theorem OH.** For every integer \(m\ge1\) there exist two different bounded stationary mixing real processes \(V^\pm\) with the following properties. Put \(Z_i(t)=(1-t)\sum_{j\ge0}t^j V_{i+j}\).

1. For every \(0<t<1\), even with the label supplied, the joint laws of \((Z_{i_1}(t),\ldots,Z_{i_l}(t))\) agree for **every** time tuple of length \(l\le m\), at arbitrary lags. Thus no amount of unpaired sampling at these orders identifies the process.
2. There is a single fixed tuple of \(m+1\) times whose joint laws differ at every \(t\) sufficiently close to one. A moment of order \(m+2\) already separates them.
3. Both processes have finite positive entropy, the same one-time marginal, and vanishing covariance at all nonzero lags. Their fixed-order mixed cumulants decay exponentially in the largest ordered gap. Every finite vector of their input coordinates is carried on countably many smooth images of a manifold of dimension \((m+2)(m+1)/2\).

Thus an arbitrary finite number of observation times can be precisely the last insufficient order, even under substantial stationarity and regularity conditions. The processes are ergodic. The obstruction is not a nonergodic mixture of hidden labels.

### Construction

Set \(d=m+2\ge3\). In the two models choose \(X\) with uniform Haar law on the two components \(\mathcal O_\pm\) of \(O(d)\), distinguished by determinant. At phase \(j=0,\ldots,d-1\), emit the scalar
\[
                              e_{j+1}^{\,t}X e_1 .
\]
The frame stays fixed and the phase advances until the full column is read. With probability \(\epsilon>0\) insert a further phase \(d\) emitting zero. At the next phase zero replace the frame by \(XG\), where \(G\in SO(d)\) is independently chosen from a finite probability distribution. All block decisions and frame increments are independent. This defines a one-step Markov chain on frames and phases. Its stationary law is the product of the selected Haar component and the phase distribution
\[
 \pi_j=1/(d+\epsilon)\quad(j<d),\qquad \pi_d=\epsilon/(d+\epsilon).
\]
Choose \(0<\epsilon<1\) small. For \(G\), start from a signed cyclic permutation \(R\in SO(d)\) sending \(e_i\) to \(e_{i+1}\) for \(1\le i<d\) and \(e_d\) to \((-1)^{d-1}e_1\). Use the random matrix \(R\operatorname{diag}(s_0s_1,\ldots,s_{d-1}s_d)\), with \(s_0=s_d=1\) and \((s_1,\ldots,s_{d-1})\) having probabilities \(2^{1-d}(1+\delta\sum_{i=1}^{d-1}s_i)\) on the sign cube, where \(0<\delta<1/(d-1)\). Add a small mixture of the identity and rotations by an irrational multiple of \(\pi\) in every coordinate plane, each right multiplied by an independent, uniformly chosen determinant-one diagonal sign matrix. In particular the unmodified identity and irrational rotations themselves are in the support. These generate a dense subgroup of \(SO(d)\): powers approximate all plane rotations and successively eliminating matrix entries by plane rotations reduces any special orthogonal matrix to the identity. The final choices of small probabilities are made below.

### Why \(m\) times cannot distinguish orientation

Work conditionally on the initial phase and all future block decisions and rotations, independent of the initial frame. Every complete future column is \(Xw\) for some unit vector \(w\) determined by these choices. The unnormalized reading starting at position \(j\) in its own block is the Frobenius pairing of \(X\) with a matrix of the form
\[
                  v_j(t) w^t+v_0(t) b^t,
\quad
 v_j(t)=(\underbrace{0,\ldots,0}_{j},1,t,\ldots,t^{d-1-j})^t
             \quad(0\le j<d),\qquad v_d=0.
\]
Here \(b\) sums all subsequent block directions weighted by the appropriate discount to their starting times. A zero phase contributes no partial column. All \(l\) readings thus depend on \(X\) only through its projection on the left onto the span of \(v_0,v_{j_1},\ldots,v_{j_l}\). This has dimension at most \(l+1<d\) for \(l\le m\). Reflecting the left coordinates of \(X\) in a hyperplane containing that span leaves all the observed numbers fixed and exchanges the Haar components. This proves equality of the full joint distributions. The common discount is essential in making the complete-column vector \(v_0\) the same for every reading.

### The first distinguishing order

For any real \(d\times d\) matrix \(A\),
\[
 \mathbb E_+\langle A,X\rangle^d-\mathbb E_-\langle A,X\rangle^d
                          = 2\det A .                           \tag{RS1}
\]
Indeed the left side as a polynomial in \(A\) changes sign under a row or column sign flip or interchange. Degree \(d\) forces each surviving monomial to use exactly one entry in each row and column, and alternation makes the polynomial a constant times the determinant. For the coefficient of the diagonal product, the alternating expectation of the product of the diagonal entries equals \(2/d!\): expand \(\det X\) and apply column alternation to its \(d!\) terms. The multinomial factor gives (RS1).

First set the extra-phase probability and all perturbing rotation probabilities equal to zero for the computation alone. Start with the stationary uniform phase on \(0,\ldots,d-1\), and take the \(d-1=m+1\) reading times
\[
                    i_j=(j-1)d+j,\qquad 1\le j<d .
\]
For every starting phase other than zero, one of these positions has phase zero and hence the determinant in (RS1) vanishes for **every** linear combination of their readings. Given starting phase zero, their partial directions are \(w_{j-1}=G_1\cdots G_{j-1}e_1=\pm e_j\), at distinct phases \(j\) in successive blocks. The matrix of the unnormalized linear combination with variables \(c_j\) is
\[
         A=\sum_{j=1}^{d-1} c_j v_j w_{j-1}^t
                    + v_0\left(\sum_{j=1}^{d-1} c_j b_j\right)^t .
\]
In \(\det A\) the coefficient of \(c_1\cdots c_{d-2}c_{d-1}^2\) is
\[
           \det[v_1,\ldots,v_{d-1},v_0]\,\det[w_0,\ldots,w_{d-2},b_{d-1}] .
\]
The first determinant is \(\pm1\) by triangularity. The final reading begins at the last entry of its block. The next block has direction \(w_{d-1}\), so \(b_{d-1}=t w_{d-1}+O(t^{d+1})\). In \(\det[w_0,\ldots,w_{d-1}]\), the signs from the \(j\)-th transition occur exactly through the product of the first \(d-j\) diagonal entries, namely its \(s_{d-j}\). Independence of transitions and \(\mathbb E s_i=\delta\) for \(1\le i<d\) give expectation \(\delta^{d-1}\). Thus the selected coefficient is nonzero for some fixed small positive \(t\), including after multiplying by \(2(1-t)^d/d\) for orientation, normalization and the phase weight. Equivalently a joint moment with the last coordinate squared differs.

At this fixed \(t\), the moment depends continuously on the block probabilities, by truncation with uniformly bounded geometric tails and continuity of the initial phase distribution. Choose the prescribed positive probabilities sufficiently small to keep it nonzero. For these fixed models the moment is a rational function of \(t\). Indeed on each finite space of polynomials of degree at most \(d\) in frame entries with arbitrary phase coefficients, the one-step expectation operator acts by a finite matrix. In the ordered-time expansion of a moment, multiplication by the emission increases degree by one and each summed gap contributes a matrix geometric series. To allow different fixed reading times, express \(Z_i(t)\) as a shifted \(Z_0(t)\) minus a finite prefix, as in RS4. The extra fixed-time insertions split the ordered sums into finitely many bounded gaps and unbounded gaps after the last fixed insertion. Thus only rational entries occur. A nonzero rational function has just finitely many zeros in \((0,1)\), proving the last assertion about settings.



### Dynamics and regularity of the example

Write \(P\) for the one-step expectation operator on functions of the frame and phase. On every finite-dimensional space of polynomials of bounded degree with phase coefficients it has a simple constant eigenvalue one and no other eigenvalue of modulus one. Indeed for \(P f=\lambda f\), \(|\lambda|=1\), equality of the stationary \(L^2\) norms forces zero conditional variance, so the next value is always \(\lambda\) times the present value. Continuity and full support make this true at every frame and every allowed transition. The two block lengths \(d,d+1\) with identity transition force \(\lambda=1\) for a nonzero eigenfunction. Then the phase-zero function is invariant under the dense generating rotations, hence constant on the chosen component. Bounded powers rule out a Jordan block at one. The argument gives exponential convergence to the constant projection on every fixed-degree space, with rate allowed to depend on degree.

This proves mixing of the frame process: cylinder polynomials on the two sides of a long gap are separated by an expectation power on one such finite-dimensional space. Approximation on the compact finite-window spaces and density of cylinder functions suffice for ordinary mixing. The same argument factors mixed moments at the largest ordered gap with exponentially small error for any fixed number of emissions, since all multiplication and expectation operations stay within bounded degree and the other expectation powers are bounded. The cumulant estimate follows by substituting these factorizations in the polynomial formula for a joint cumulant, which vanishes for independent sides.

For zero correlations, the phase-zero emission vector is \(X e_1\), whose coordinates have mean zero and covariance \(I/d\) by rotational invariance. More generally for unit \(u,v\),
\(\mathbb E[(Xu)_i(Xv)_j]={\bf1}_{i=j}\langle u,v\rangle/d\), by the same invariance and \(d\ge3\). Distinct within-block coordinates are thus uncorrelated. After \(k\ge1\) block advances any possible correlation is proportional to \(e_1^t(\mathbb E G)^k e_1\), conditioning on the block lengths. The extra rotations have mean matrix zero by their sign randomization. In the main component the mean matrix sends \(e_1\) to \(\delta e_2\) and \(e_2\) to zero because \(\mathbb E s_1s_2=0\). Hence the correlation vanishes as claimed.

A finite window requires only the initial phase, the initial frame and finitely many choices among the finite labels, giving the finite-dimensional image assertion. The entropy rate is finite because transitions act isometrically on the frame. Here is a direct bound. Generate the chain with one finite iid instruction per time step specifying a potential length choice and a potential rotation. Initial phase and future instructions determine the visited phases and the right multipliers, so approximating the initial frame by a fixed fine net keeps every later frame uniformly close. For any fixed finite quantization of the emitted values by intervals with boundary of zero marginal mass, the entropy of the \(n\) labels is bounded by the entropy of the initial net point and phase, plus \(n\) times the finite instruction entropy, plus
\(n(H_{\rm bin}(e)+e\log b)\), where \(b\) is the number of quantization cells and \(e\) bounds the mass of the boundary collar at net precision. This last term follows by coding each prediction error and its corrected label. Let the precision tend to zero, then refine these quantizations through a generating sequence to bound the entropy of the scalar process. The zero phases are exactly visible almost surely, since ordinary column coordinates have continuous laws. Their indicators have positive entropy: even given the entire earlier chain up to the preceding phase, the probability of the next extra phase at the last ordinary phase is \(\epsilon\), contributing at least \(\pi_{d-1}H_{\rm bin}(\epsilon)>0\) to the entropy rate by conditioning. This completes OH.

### Scope

The binary hypothesis enters GS through the finite-dimensional absolute-continuity obstruction and the sign decoder. The orthogonal-frame example establishes that equal-rate joint projections by themselves have a strict hierarchy for bounded mixing inputs, including inputs with the variance identity and meromorphic moment continuation used in the binary case. It does **not** establish a \(k+1\) lower bound for binary innovations. In particular the unrestricted binary one-marginal problem stays open.


### Separating orientation and two-band support

The hierarchy persists even with an asymmetry that fixes the sign convention. Independently add the same biased iid signal to each model, taking
\[
             \widetilde V_i=B_i-p+\delta_0 V_i,
     \qquad \Pr(B_i=1)=p\ne1/2,
     \qquad 0<\delta_0<\min(p,1-p).
\]
The two sign supports are disjoint and translates by exactly one, the mean is zero, and each positive lag covariance remains zero. The iid signs can be decoded from the sign of the scalar, giving a direct entropy lower bound. The product construction preserves mixing, finite entropy, finite-dimensional marginal carriers and the cumulant condition. Projected laws through the indistinguishable order remain equal by convolution. At a distinguishing tuple the new joint laws still differ: the characteristic function of the added vector is nonzero near the origin and the original characteristic functions are entire by compact support, so equality after convolution would imply equality before. The marginal skewness is nonzero by the independent centered Bernoulli component and symmetry of the original one-time marginal. Hence no global affine recalibration interchanges the processes: matching mean and variance forces zero translation and unit absolute gain, while the skewness excludes negative gain. The precise binary-condition failure is visible here. The decoded signs are iid, so their forecast is constant, whereas the offset read from the scalar is variable.
