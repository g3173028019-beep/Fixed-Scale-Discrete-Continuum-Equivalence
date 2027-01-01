# Reconstructing a map from one scalar response with an auxiliary rotation

One fixed smooth measurement can work **simultaneously for every continuous map** on a given compact manifold if a single zero-entropy auxiliary coordinate is allowed. The phase circle and the class of probes are declared inputs. The rotation angle, discount, embedding, number of channels, gain, origin and orientation of each individual phase circle are unknown. No orbit correspondence is given.

## P1. The response

Take a compact metric space \(X\) with a topological embedding into the open probability simplex
\[
 f=(f_0,\ldots,f_{q-1}),\qquad f_j>0,\qquad \sum f_j=1.
\]
Assume the \(q\) functions have no common shorter cyclic period. One may even require their ranges to be disjoint. On a smooth closed manifold take a smooth embedding. Such embeddings follow by contracting a Euclidean embedding into a small ball around a point with distinct coordinates in the affine hyperplane. Let \(T:X\to X\) be continuous. On \(X\times \mathbb R/(2\pi\mathbb Z)\) take the smooth-in-phase observable
\[
 H(x,u)=2\Re\sum_{m\ge1}e^{-\sqrt m} f_{m\bmod q}(x)e^{imu}.
\]
It is smooth jointly for smooth \(f\). The response is the ordinary discounted sum for one autonomous map
\[
 F(x,u)=\sum_{n\ge0}\lambda^n H(T^nx,u+n\omega),
 \qquad 0<\lambda=e^{-a}<1,\qquad \omega/(2\pi)\notin\mathbb Q.
 \tag{P1}
\]
Even for smooth \(T\), this continuous scalar need not be smooth in the state. It is always smooth in phase. The product with a circle rotation preserves topological entropy, by product covers and projection.

For each \(x\) retain a function on a circle of the form
\[
 B_x(u)=c_x F(x,\pm u+\delta_x)+E_x(u),
 \qquad c_x>0,\quad \widehat E_x(m)=o(e^{-\sqrt m})\quad(m\to+\infty).
 \tag{P2}
\]
Here \(E_x\) is real and continuous and can be any real analytic function, for example. Neither \(x\) nor a matching to any other model accompanies the set of these functions. The independent gains and phase choices can be arbitrary.

**Theorem P.** The unlabelled collection of records (P2) determines \(q,\lambda,\omega\) (angle up to sign), the embedded compact set \(f(X)\) and the continuous self-map \(fTf^{-1}\) on it. With smooth embeddings the smooth conjugacy class follows. The data can even consist of a germ at a single phase on each circle, under the faster-decaying weight specified in P3. The statement includes noninvertible maps.

## P2. Proof by frequency separation

For each record form \(b_m=e^{\sqrt m}\widehat B_x(m)\), \(m\ge1\). For some angles \(v,\alpha\) depending on the individual record, with \(\alpha=\omega\) or \(-\omega\),
\[
 b_m=c_x\sum_{n\ge0}\lambda^n f_{m\bmod q}(T^nx)e^{im(v+n\alpha)}+o(1).
\]
Here the coefficients are real, so reflecting the argument changes only the phases. Expand the periodic functions of \(m\) in their finite Fourier series with coefficients
\[
 d_l(y)=q^{-1}\sum_{j=0}^{q-1} f_j(y)e^{-2\pi ilj/q}.
\]
Thus the mean \(\lim_{N\to\infty}N^{-1}\sum_{m\le N} b_m e^{-im\theta}\) exists at every point of the circle. At \(\theta=v+n\alpha+2\pi l/q\) it is \(c_x\lambda^n d_l(T^nx)\), and it vanishes at every other point. Indeed the series is absolutely summable uniformly in \(m\) and the frequencies are distinct by irrationality.

Group all nonzero means by rational angular difference in turns. Each class represents one \(n\). Inside it the unique largest modulus occurs at \(l=0\) because \(d_0=1/q\) and positivity gives \(|d_l|<1/q\) for every other \(l\). These maxima are \(c_x\lambda^n/q\). Their decreasing order supplies the entire time ordering, their ratio supplies the discount and their successive angular differences give the oriented phase step. Divide all means in each class by its maximum and measure frequencies relative to the maximizing frequency.

The least common denominator of the observed rational differences over the whole collection equals \(q\), since otherwise all initial vectors would have shorter common period by finite Fourier inversion. Pad any missing means by zeros. Invert the normalized coefficients and divide by \(q\) to recover each vector \(f(T^n x)\). Thus each record contains its own source state and its own successor in one inferred coordinate system. The graph of the map and its topology follow, proving the theorem. If common minimality of the period is omitted the same proof recovers the vectors compressed to the minimal common period with the appropriate common renormalization, still injectively. For a singleton one recovers a single fixed point.

## P3. Local phase and regularity

Replace \(e^{-\sqrt m}\) in (P1) and (P2) by \(w_m=\exp(-m/\log(e+m))\). Now a nonempty open subarc of each phase record suffices, even with a different phase placement for every record. Each record is uniquely determined on the circle by its restriction, since
\[
 \|B_x^{(j)}\|_\infty\le C_x C^{j+1}j!\log(e+j)^j .
\]
Indeed sum \(w_m^{1/2}\) and maximize \(m^j w_m^{1/2}\) by differentiation. At a maximizing \(m\) one has \(m/\log(e+m)\le C(j+1)\), whence \(m=O((j+1)\log(e+j))\). Apply the [Denjoy--Carleman quasianalyticity criterion](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr15.pdf#page=122), or use the log-convex majorant \(M_j=1+\sum_{m\ge1}m^j w_m\), whose \(j\)-th inverse roots have divergent sum. P2 applies unchanged with \(w_m^{-1}\) in the means. This argument proves uniqueness only. It gives no numerical continuation guarantee.

The frequency profile is part of the measurement design. This conclusion is different from [the intrinsic event invariant](common.md) and from [local inversion for a heat distribution](arc.md). No temporal information was hidden in the phase amplitudes of the probe, which depend only on the current state. Ordering comes from iterating the same map with a rigid rotation, and the frequencies recover that ordering even without an external phase reference.

In fact for a dense forward orbit a **single** phase record suffices if it is known that the model is the orbit closure. By continuity the consecutive pairs from that record have closure precisely equal to the graph of \(fTf^{-1}\). This includes a single phase germ in P3. Without density the procedure still gives the orbit closure and the restricted map. Many larger systems can contain that same orbit closure.

## P4. Positive entropy as the size of the family

Now impose the condition \(\operatorname{dist}(j\omega,2\pi\mathbb Z)\ge c/|j|\) for nonzero integers \(j\), for example a quadratic irrational rotation in turns. Reserve the first coordinate \(f_0\) as a positive constant, an option in the construction above. Suppose \(f\) is bi-Lipschitz in the background metric \(\rho\). For either profile consider the exact response family \(x\mapsto F_x=F(x,\cdot)\) in real \(C(S^1)\) with its uniform norm. No additive error is allowed in this metric statement. Then for every \(\epsilon\in(0,1)\),
\[
 C_\epsilon^{-1}D_a(x,y)^{1+\epsilon}
 \le \|F_x-F_y\|_\infty\le C_\epsilon D_a(x,y)^{1-\epsilon}.
 \tag{P3}
\]
Both inequalities persist if one first normalizes each response by its uniform norm and uses **minimum distance up to rotation and reflection**. Hence the set of unmarked normalized phase records has precisely the Hausdorff and upper and lower box dimensions of the [discounted orbit metric](readings.md). For smooth \(T\) positive entropy is equivalent to this family having Hausdorff dimension above \(d\) for some positive discount rate. This is a deterministic response, simultaneous for all smooth maps and all discounts. All functions in this fractal family are smooth in their one variable.

For the upper bound sum \(\min(C D_a,C e^{-an})\), which gives \(O(D_a\log(e/D_a))\) on normalizing the diameter. Norms of responses are bounded away from zero by P2 and compactness, so normalization preserves the upper bound.

To see why the quotient costs only constants, at multiples of \(q\) one has the nonzero fixed coefficient
\[
 \widehat F_x(qj)=w_{qj} f_0/(1-\lambda e^{iqj\omega}).
\]
Equality up to normalization and a phase change between two records implies \(x=y\) by P2. Moreover the only symmetry of a single record is the identity. Indeed the class of largest maximum has maximizing phase zero, forcing zero translation. The next maximum forces equal orientations. Thus by compactness all sufficiently close normalized records modulo phase have minimizing phase transformations close to the identity. Comparing the fixed coefficient at \(q\) controls both the difference of inverse norms and the small phase offset by a constant times the quotient distance. The first derivative in phase is uniformly bounded. Undoing the gain and translation therefore controls the exact distance by that same distance times a constant. For pairs outside this neighborhood use compactness again.

For the exact lower bound take \(D=D_a(x,y)\) small and \(N=\lceil 2a^{-1}\log(1/D)\rceil+1\). In each residue class \(m\bmod q=j\), divide the Fourier coefficient difference by \(w_m\) and truncate at time \(N\). The error is \(O(D^2)\). The resulting sum as a function of the consecutive index \(s\) in \(m=m_j+qs\), \(1\le m_j\le q\), is
\[
 \sum_{n=0}^N b_{j,n}e^{isqn\omega},
 \quad b_{j,n}=\lambda^n e^{im_jn\omega}\big(f_j(T^nx)-f_j(T^ny)\big).
\]
Some \(|b_{j,n}|\ge c D\) since \(f\) is bi-Lipschitz. The angles are separated by \(c'/N\). With \(L=\lceil C_0 N\rceil\), average the squared modulus on \(s=0,\ldots,2L-2\) with weights given by the convolution of two uniform probabilities on \(0,\ldots,L-1\). The Gram matrix has unit diagonal. Absolute off-diagonal row sums are at most
\[
 C \sum_{l\ge1}(N/(Ll))^2\le 1/2
\]
for sufficiently large \(C_0\), by the squared geometric-sum estimate and separation. Thus one of these \(O(N)\) divided differences has modulus at least \(c'D\), even after restoring the tail. On this range \(w_m\ge e^{-o(N)}\) for both profiles. The uniform norm dominates each Fourier coefficient, giving (P3). Passing to both dimensions uses the Hölder estimates for every exponent below one in both directions.

## P5. What the construction assumes

The inverse in P2 requires no lower bound on irrational approximation and works with vanishing Fourier-tail errors at the declared scale. The metric assertion in P4 uses a Diophantine bound and unperturbed measurements, and reserves a constant channel. Phase records retain their circle distances, with freedom of origin and orientation. The auxiliary rotation supplies no entropy, though it supplies a clock. The profile supplies smooth high-frequency structure, and is essential to the proof. Thus even a smoothly chosen probe can recover all of the dynamics. The positive-dimensional excess in the family is forced precisely by the dynamics, under these design assumptions.
