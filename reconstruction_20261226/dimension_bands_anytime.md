# Bounded-degree realization at every specified positive heat time

26 December 2026. The [finite-block construction TB](dimension_bands.md) allows any prescribed harmonic cutoff at a chosen sufficiently long step. The following variant removes the lower bound on time. It uses overlapping frequency blocks to keep the conditional third moments close to the ordinary character identities, and a single fixed finite jump radius on the countable graph.

## 1. Statement

**Theorem TA.** Fix **independently** \(R>0,\ \tau>0,\ a>0\) and any integer \(L\ge1\). Set \(S=(L+1)^2-1\) and \(\eta=e^{-\tau/R^2}\). There exists a single countably infinite connected graph of uniformly bounded degree, with elementary length \(a\), and a reversible, positive semidefinite, finite-propagation stochastic transition \(P\), satisfying the following assertions:

1. For each complete heat cutoff \(\Delta\le s/R^2\), \(0\le s\le S\), of the square four-torus of circle radius \(R\), the **entire** corresponding discrete spectral space at multipliers at least \(\eta^s\) is isometrically identified with that cutoff, preserving the unit, real structure and transition.
2. All stationary words at arbitrary strictly positive integer gaps and every insertion count agree exactly, with arguments in the given cutoff. For \(s\ge1\) the continuum band separates points and reaches the whole continuum \(L^2\). For \(s\ge2\) the smooth four-dimensional realization is unique up to isometry under the stated full-band comparison.
3. The microscopic transition has infinite nullity and noncompact hidden spectrum. At each site the discrete low harmonic values can be required to lie arbitrarily close, simultaneously, to a tuple of ordinary continuum character values. Their static fourth moments need not agree. In particular the first harmonic has nonconstant modulus.

The graph size per local cluster and the propagation bound are finite at the given parameters. Uniform bounds as the time or tolerances change are not asserted. For each fixed \(\tau/R^2,L\), the ratio of the retained wavelength to the maximum jump can be specified as large as desired by one finite choice of \(R/a\). The graph has exponential growth in its own metric. It is not a Euclidean lattice. A placement in a product of four hyperbolic planes is available as in [C7](dimension_count_full.md).

We construct a circle transition first. Let \(e_n=e^{inx}\), \(n\in\mathbb Z\), \(K e_n=\eta^{n^2}e_n\). The key identities are
\[
               PU=UK,\qquad
               P M_{Ue_p}U=UK M_{e_p}\quad(|p|\le L)
 \tag{1}
\]
on the full circle \(L^2\), with \(U\) a unital conjugation-preserving isometry. In Sections 2–6 the letters \(P,U\) refer to this circle construction.

## 2. Cluster motion and choice of constants

Use the cluster tree and the averaging groups of [C5, Sections 1–2](dimension_count_tree.md). A recap of their definitions is also in [TB, Section 2](dimension_bands.md). Fix the original values \(d=1/256,\ r=d/(1-d),\ p=2/5\), and \(p_j=(1-d)d^{j-1}\) for the mass of type \(j\ge1\). Each cluster has a word \(h\) and a type \(j\); the mass is \(v_h p_j\). The projection \(E_1\) averages over the assigned groups, in each of which the type-one head has conditional mass exactly \(p_1=1-d\). For \(j\ge1\), the projection \(E_{j+1}\) averages the vertical type pair \(j,j+1\) at a fixed word. These averages use the mass ratios \(p_j:p_{j+1}\).

The elementary cluster graph has at most seven other neighbors per cluster, consisting of the tree edges and the edges within each assigned group. The motion
\[
      D=0.9D_0+0.1E_1
\]
with the C5 biased tree rule \(D_0\) is positive semidefinite and has norm at most \(\theta=0.724375\) off constants. It satisfies the entrywise bounds \(D\ge I/2,\ D\ge E_1/10,\ D\ge E_{j+1}/4\). These statements were proved in C5 before its choice of the number of motion steps.

Choose an integer \(N\ge2\) with \(\theta^N<\eta^S\), and put
\[
          B=D^N,\qquad C_N=10(1+d)d^{-1} 2^{N-1}.
\]
In particular \(B\ge 2^{1-N}E_1/10,\ B\ge 2^{1-N}E_{j+1}/4,\ B\ge2^{-N}I\) entrywise. For \(t=-\log\eta>0\) define
\[
      c_*=\min\{1,\sqrt{\pi/t}\exp(-\pi^2/(4t))\}.
\]
The circle density \(1+2\sum_{n\ge1}\eta^{n^2}\cos(nu)\), against Haar probability, is at least \(c_*\). Indeed the periodization \(\sqrt{\pi/t}\sum_{j\in\mathbb Z}\exp(-(u+2\pi j)^2/(4t))\) has these Fourier coefficients by Gaussian integration, and some summand has \(|u+2\pi j|\le\pi\).

Choose the following constants in the stated order:
\[
 \begin{array}{ll}
  H\ge2L\text{ an integer},&
      2(1+4C_N)\eta^{(H+1)^2}/(1-\eta)<c_*/4,\\[1mm]
  0<\epsilon\le1/8,&18\epsilon\,\eta/(1-\eta)<c_*/4,\\[1mm]
  c=\dfrac{(1+\epsilon^2)^{3/2}-1}{2\epsilon^2},&
  \displaystyle \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}},\\[2mm]
  T>2L\text{ an integer},&
      \sec(\pi L/(2T))-1\le\kappa/(4L).
 \end{array}
 \tag{2}
\]
All choices are finite. In particular \(3/4\le c<0.8\) by the mean value theorem. The cosine bound just requires one sufficiently large integer \(T\); for example \(\sec u-1\le u^2\) for \(0\le u\le\pi/4\), by the quadratic lower bound on cosine. One may require any further positive upper bound on \(\epsilon\) before choosing \(T\).

## 3. Overlapping frequency supports

Each frequency magnitude \(n\ge1\) will have a unit vector \(w(n)\) with nonnegative entries in the space \(\ell^2\) of the **types**, whose standard basis is \(\delta_j\). Define
\[
      \alpha_j(n)=w_j(n)/\sqrt{p_j},\qquad
      f_*=(0,\sqrt{p_2/d},\sqrt{p_3/d},\ldots),\quad
      \gamma=\arcsin\sqrt d,\quad b=H+L,\quad M=b+T+L .
\]
Use the following explicit unit vectors:

* For \(1\le n\le b\), \(w(n)=(\sqrt{p_j})_{j\ge1}\).
* For \(b<n\le b+T\), let \(\gamma_n=\gamma(1-(n-b)/T)\) and \(w(n)=\cos\gamma_n\,\delta_1+\sin\gamma_n\,f_*\).
* For \(b+T\le n\le M\), let \(w(n)=\delta_1\).
* For \(n\ge M\), write \(n-M=(i-1)T+k,\ i\ge1,\ 0\le k<T\). Put
\[
          w(n)=\cos(\pi k/(2T))\,\delta_i+
                         \sin(\pi k/(2T))\,\delta_{i+1}.
\]

The definitions coincide at overlaps. Consecutive vectors have spherical distance at most \(\pi/(2T)\). Thus, for \(|n-m|\le L\),
\[
  1\le \omega_{nm}:=\frac1{\langle w(n),w(m)\rangle}
        \le \sec(\pi L/(2T))\le1+\frac{\kappa}{4L}.
 \tag{3}
\]
In particular \(\omega_{nm}=1\) for \(n,m\le b\). The interval of length \(L\) at the pure vector \(\delta_1\) ensures that a frequency in the initial rotation and one in a nontrivial later rotation cannot be separated by at most \(L\).

Frequency \(n\) is active at a cluster of type \(j\) if \(\alpha_j(n)>0\). Its negative is active there too. At type 1 the active positive magnitudes are \(1,\ldots,M+T-1\). At type \(j\ge2\) they are the union
\[
   [1,b+T-1]\ \cup\
   [M+(j-2)T+1,M+jT-1]
 \tag{4}
\]
in integers. The two intervals have gap greater than \(L\). At most \(K_*=M+2T\) positive magnitudes are active at any cluster.

### Operators on the frequency coefficient spaces

Write \(\alpha(n)\) for the function of the cluster equal to \(\alpha_j(n)\) at type \(j\), and let \(W_n\) be a matrix acting on the clusters where \(n\) is active, extended by zero elsewhere. The following choices are positive semidefinite contractions for the cluster measure:

* For \(n\le H\), \(W_n=B\).
* For \(H<n<b+T\), \(W_n=M_{\alpha(n)} E_1 M_{\alpha(n)}\).
* At a pure \(w(n)=\delta_i\), \(W_n\) is identity on type \(i\) and zero elsewhere.
* In a nontrivial vertical rotation on \(i,i+1\), \(W_n=(p_i+p_{i+1})M_{\alpha(n)} E_{i+1} M_{\alpha(n)}\).

Except in the first case, the matrices are orthogonal projections. In each assigned group the first two groups of types have total masses \(1-d,d\) conditionally, so \(E_1(\alpha(n)^2)=1\) for the initial profiles. On a vertical pair the conditional square norm is \(1/(p_i+p_{i+1})\). These computations prove the projection property. Always \(W_n\alpha(n)=\alpha(n)\). For \(n>H\) each entry is nonnegative and
\[
                           W_n\le C_N B
 \tag{5}
\]
entrywise. In the initial case both \(\alpha\) factors are bounded by \(1/\sqrt d\). In the vertical case their product times \(p_i+p_{i+1}\) is at most \((1+d)/d\). Use the displayed lower comparisons for \(B\) also in the pure case.

The essential projection identity is
\[
       W_m\alpha(n)=\langle w(m),w(n)\rangle\,\alpha(m)
                            \quad(n,m\ge1,\ |n-m|\le L).
 \tag{6}
\]
For \(m\le H\), the input is the constant 1 since \(n\le H+L\). For a pure output, evaluate on its single active type. For a vertical output the weighted pair average is exactly the dot product over the two active types. For an initial rotating output, the other profile is either an initial profile or pure \(\delta_1\) by the interval of length \(L\) just described. Both are constant after division by \(\sqrt{p_j}\) on all nonhead types. Thus averaging the product with the two aggregate masses \(1-d,d\) gives the full dot product. The same argument covers \(H<m\le b\).

## 4. A conditional law near ordinary phase values

At each cluster the following finite conditional probability model gives orthonormal labels \(A_n\) for all active frequencies and \(A_0=1\). Write \(\mathcal I\) for its active positive magnitudes. Our goals are
\[
 \begin{split}
  & A_{-n}=\overline{A_n},\qquad |A_n|\le2,\qquad
      |A_n-z^n|\le3\epsilon\ \ (1\le n\le H),\\
  &\mathbb E\!\left(\overline{A_m} A_p A_n\right)=
     \mathbf1_{\{m=n+p\}}\ \omega_{|n|,|m|}
       \qquad(n,m\ne0,\quad 0<|p|\le L),
 \end{split}
 \tag{7}
\]
where \(z\) is a conditional random unit phase. If \(n\) or \(m\) is zero, the formula is interpreted with weight one. Only entries among active labels are asserted. Notice that when a signed shift crosses zero, both magnitudes are at most \(L\) and the necessary weight is automatically one.

### 4.1. Avoiding wrapped frequencies on every cluster

Use a single finite cyclic phase \(z\), uniform on the roots of order \(Q=2K_*+2L+1\). At type 1 assign the ordinary exponent \(\ell(n)=n\). At type \(j\ge2\) use \(\ell(n)=n\) in the first interval of (4) and \(\ell(n)=n-(j-2)T\) in the second. Extend by oddness to negative frequencies and put \(\ell(0)=0\).

The assigned exponents are distinct and bounded in absolute value by \(K_*\). For every pair of active labels and \(|p|\le L\),
\[
        \ell(m)=\ell(n)+p\bmod Q
                         \quad\Longleftrightarrow\quad m=n+p .
 \tag{8}
\]
Indeed the choice of \(Q\) precludes wrapping. Before and after translation of the outer intervals, their distance from the central interval exceeds \(L\). Within any one interval assigned exponent differences are the true differences. The same proof works across the signs near zero. This allows all types to use the same finite order \(Q\), even for arbitrarily large active frequencies.

### 4.2. A centered perturbation realizing all required cubic coefficients

Besides \(z\), use three independent uniform cyclic phases \(Z,\xi,\sigma\) of orders \(4,4L+2,4K_*+2\), all independent of \(z\). Put \(\xi_p=\xi^{2p-1}\) for \(1\le p\le L\). Enumerate the positive high labels \(n\in\mathcal I,\ n>L\) increasingly with ranks \(i(n)\) starting at 1 and put \(\sigma_n=\sigma^{2i(n)-1}\). In each of these two lists of odd powers, the variables are centered with identity covariance and all nonconjugated second moments zero. Every mixed third moment, including with conjugation, vanishes by odd parity. These follow by summing characters of the specified finite cyclic groups. Within one list joint independence is unnecessary. Let \(V_p=\xi_p\) for \(p\le L\). On the remaining positive active labels define a Hermitian matrix \(F\), depending on the \(\xi_p\), by putting
\[
     F_{n,n+p}=\frac{\omega_{n,n+p}-1}{\kappa}\,\overline{\xi_p}
      \quad (1\le p\le L,\ n>L,\ n,n+p\in\mathcal I)
\]
and the conjugates in the reverse positions, with every other entry zero. Its absolute row sums are at most \(2L/(4L)=1/2\) by (3). Set
\[
           (V_n)_{n>L}=(I+F)^{1/2}(\sigma_n)_{n>L}.
\]
The positive square root has row-sum norm at most 2. For example use the convergent binomial series at row-sum norm \(\le1/2\), whose absolute coefficients are bounded by 1. Hence \(|V_n|\le2\). Conditional on the \(\xi_p\), the high variables are centered with covariance \(I+F\) and with \(\mathbb E(V_n V_m\mid\xi)=0\). Their conditional cubic moments vanish by the simultaneous sign symmetry of the \(\sigma_n\). Unconditionally,
\[
      \mathbb E V_n=0,\qquad
      \mathbb E V_n V_m=0,\qquad
      \mathbb E V_n\overline{V_m}=\delta_{nm}.
 \tag{9}
\]
In particular the conditional covariance gives
\[
       \mathbb E V_p V_n\overline{V_{n+p}}
                      =(\omega_{n,n+p}-1)/\kappa
\]
when \(p\le L<n\) and the labels are active. For \(p,n\le L\) the left side vanishes, whether \(n+p\) is low or high, and the right side vanishes too since \(n+p\le2L\le H\).

Put
\[
      Z_n=\sqrt c\,Z+\sqrt{1-c}\,V_n,\qquad
      R_n=\frac{1+\epsilon Z_n}{\sqrt{1+\epsilon^2}},\qquad
      A_n=z^{\ell(n)}R_n\quad(n\in\mathcal I).
 \tag{10}
\]
Use conjugate labels at negative frequencies. By (9), \(\mathbb E|Z_n|^2=1\) and \(\mathbb E Z_n Z_m=0\) also when \(n=m\). For distinct positive labels \(\mathbb E Z_n\overline{Z_m}=c\). Thus \(\mathbb E |R_n|^2=1\). The uniform cyclic variable yields orthonormality including the two signs by (8). The estimate \(|Z_n|\le\sqrt c+2\sqrt{1-c}\le\sqrt5\) gives \(|R_n-1|\le3\epsilon\) and \(|A_n|<2\).

For positive \(p,n\) with \(p\le L\), the index \(n+p\) is different from each input even when the two inputs coincide. Expanding (10) therefore gives
\[
 \begin{aligned}
  \mathbb E R_p R_n\overline{R_{n+p}}
   &=\frac{1+2c\epsilon^2}{(1+\epsilon^2)^{3/2}}
               +\kappa\mathbb E V_p V_n\overline{V_{n+p}}\\
   &=1+(\omega_{n,n+p}-1)=\omega_{n,n+p}.
 \end{aligned}
 \tag{11}
\]
The first term is exactly one by (2). The use of complex variables with zero second **nonconjugated** moments handles the square \(p=n\), with no exceptional coefficient. For labels of mixed signs the three nonzero frequencies in a resonant triple take the form \(a,b,-(a+b)\) with positive \(a,b\), or its negative. If the designated visible label is one of the positive summands, use (11). If it is the sum, the three magnitudes are at most \(L\), and the weight is one. The same follows by conjugation in the other orientation. With (8) this proves every case of (7).

The four independent phases give exactly
\[
                   N_*=4Q(4L+2)(4K_*+2)
 \tag{12}
\]
equally weighted conditional outcomes per cluster. This explicit count is polynomial in the auxiliary block widths. It exceeds the number of active labels, so unused directions are present in every conditional space.

## 5. A positive matrix at the prescribed time

Give the sites their cluster masses times conditional masses. If \(G\) is a function on the countable set write \(G_n=\mathbb E(\overline{A_n}G\mid\text{cluster})\), on the active support for each label. Define
\[
           PG=B G_0+\sum_{n\ne0}\eta^{n^2} A_n W_{|n|} G_n ,
 \tag{13}
\]
where only active outputs enter. This is the orthogonal sum of \(B\), the operators \(\eta^{n^2} W_{|n|}\) on the respective coefficient spaces, and zero on the remaining orthogonal space. Thus it is positive semidefinite, self-adjoint, real by conjugation, and fixes 1.

For an entry from a conditional outcome in cluster \(x\) to one in \(y\), divide by the destination conditional probability. When \(B(x,y)=0\) every term is zero by (5). Otherwise divide also by \(B(x,y)\). The quotient contributed by the constant and the first \(H\) positive magnitudes with their conjugates is
\[
              1+2\operatorname{Re}\sum_{n=1}^H
                         \eta^{n^2} A_n(x)\overline{A_n(y)} ,
\]
where the two selected outcomes are implicit. The equality uses \(W_n=B\) for all these channels. The difference of one product here from \((z_x\bar z_y)^n\) has modulus at most \(9\epsilon\) by (7). Summed over the two signs and all \(n\le H\), the total error is at most \(18\epsilon\,\eta/(1-\eta)<c_*/4\). The omitted terms of the ordinary circle heat series have total modulus at most \(2\eta^{(H+1)^2}/(1-\eta)\). The actual contributions of higher labels in (13) are bounded by \(8C_N\eta^{(H+1)^2}/(1-\eta)\) using (5). The sum of these last two estimates is below \(c_*/4\) by (2). Hence the quotient is greater than \(c_*/2>0\).

All entries of (13) on the allowed cluster pairs are therefore positive and all other entries are zero. This proves stochasticity, with the same support as the cluster motion. Positivity is the only purpose of the estimates against the ordinary heat density. No error in the observed harmonic action is allowed.

## 6. Intertwining on the entire reached space

Define
\[
            U e_0=1,\qquad U e_n=\alpha(|n|) A_n \quad(n\ne0).
\]
Since \(\sum_j p_j\alpha_j(n)^2=\|w(n)\|^2=1\), this is an isometry by conditional orthogonality. It respects conjugation. The profile identity \(W_n\alpha(n)=\alpha(n)\) gives \(PU=UK\). In particular \(Ue_p=A_p\) for every nonzero observed frequency \(|p|\le L\).

Now multiply \(Ue_n\) by \(Ue_p\). When \(0<|p|\le L,\ n\ne0,\ m=n+p\ne0\), the only possible surviving channel in (13) is \(m\). Its coefficient before applying \(W_{|m|}\) is the restriction of \(\alpha(|n|)\omega_{|n|,|m|}\) to the output support, by (7). Equation (6) cancels the factor \(\omega\) exactly. This leaves \(\alpha(|m|)\), with the multiplier \(\eta^{m^2}\) supplied by (13). When \(m=0\), \(n=-p\) is visible and the conditional mean is one. The cases \(n=0\) or \(p=0\) follow from the ordinary intertwining. This proves (1) on each Fourier basis vector and hence everywhere by boundedness.

Off its constant the mean space has norm at most \(\theta^N<\eta^S\). For \(1\le n\le H\), off the one designated vector in each signed channel the operator has norm at most \(\eta^{n^2}\theta^N<\eta^S\). Every higher channel has norm at most \(\eta^{(H+1)^2}<\eta^S\). Since \(H\ge2L\), the unused designated frequencies \(L+1,\ldots,H\) have multipliers at most \(\eta^{(L+1)^2}<\eta^S\). This proves that the entire complement of the \(2L+1\) observed circle modes has norm strictly below \(\eta^S\). Infinite rank of the projection at any pure type in the high channels gives an infinite-multiplicity positive eigenvalue, so the operator is noncompact. The unused conditional directions at every cluster give infinite nullity.

At every cluster \(A_1=zR_1\) has a nonconstant modulus: the events \(Z=\xi_1=1\) and \(Z=\xi_1=-1\) give different squared moduli in (10). Its second moment is one, so \(\mathbb E|A_1|^4>1\). The first harmonic on the continuum has modulus one pointwise. Thus the instantaneous discrepancy persists no matter how small a positive tolerance is imposed in (7).

## 7. Four dimensions, finite radius and scope

Take the Cartesian product of the four elementary graphs and the tensor product of the four circle transitions and isometries. The spectral and tensor arguments in [TB, Section 6](dimension_bands.md) apply verbatim by (1) and the complementary norm bound. They also prove the dimension and smooth uniqueness statements at \(s\ge2\). The elementary degree is at most \(4(8N_*-1)\), and a transition moves at most \(4Na\) in the elementary graph metric. The support is connected because \(B\) contains all elementary moves and holding. Positive entries occur only between finitely many clusters in this uniform radius.

For any observed four-tuple of signed coordinate frequencies with all magnitudes at most \(L\), the discrete label at a site is a product of at most four factors approximating the corresponding powers of the four \(z\)'s in (7). The telescoping product inequality bounds the error by \(4\cdot2^3\cdot3\epsilon\). This proves simultaneous arbitrary closeness at fixed cutoff, by taking \(\epsilon\) accordingly before choosing \(T\). Neither site separation in the recovered continuum angles nor an isometry of the elementary graph metric with the continuum is asserted. The finite amplitudes, the cluster motion and its eigenvalue rates are chosen explicitly for the realization problem. No labelling of microscopic sites as continuum points is part of the comparison, and their actual evaluations violate the unit-phase identity. \(\square\)

For the error caused by coincident insertions, including a bound independent of the total record length, and a lower bound on the number of destinations in any near-isometric multiplication scheme, see [TS and TD](dimension_bands_stability.md).

## 8. Several prescribed times and their mixed words

**Corollary TW.** Fix any \(0<\tau_0\le\tau_1<\infty\). One graph, one probability, one isometry and one set of observed functions suffice for all times \(\tau\in[\tau_0,\tau_1]\), with a commuting family of reversible stochastic matrices \(P_\tau\). Each has the specified complete spectral cutoffs. The propagation bounds are uniform on the interval. Every word with any sequence of gaps taken from this interval, also allowing positive integer powers of each indicated matrix, agrees with its smooth counterpart.

**Proof.** Use \(\eta_{\min}=\exp(-\tau_1/R^2)\) to choose \(N\) with \(\theta^N<\eta_{\min}^S\). Replace the density lower bound by the common positive bound
\[
       \min\left\{1,\sqrt{\pi R^2/\tau_1}
                           \exp[-\pi^2 R^2/(4\tau_0)]\right\}.
\]
Use \(\eta_{\max}=\exp(-\tau_0/R^2)\) in (2), which bounds every tail and every perturbation from above. Every ingredient other than the factors \(\eta^{n^2}\) in (13) is now independent of the time parameter. In particular all these matrices have the same orthogonal decomposition and commute, as in a given channel they differ by a scalar. The identities (1) at each of the required times prove the mixed-word assertion directly. \(\square\)

Using the interval \([\tau_0,2\tau_0]\), any longer wait \(s\ge\tau_0\) can be represented by \(k=\lfloor s/\tau_0\rfloor\) steps of duration \(s/k\) in that interval. This gives the same observed heat action and the same positive-gap tensors on all such words. The propagation bound for this longer wait is at most \(4kNa\), and spectral completeness at its scaled threshold follows by taking powers of a positive semidefinite operator.

These are exact comparisons of specified observation protocols. They do not define a continuous-time Markov semigroup on the hidden space. For instance in the mean channel each single prescribed step has the same \(B=D^N\), while two successive steps give \(B^2\). They differ since \(B\) has positive norm strictly less than one off constants. At one chosen base step the powers of the very same transition do satisfy the integer semigroup law on the entire microscopic space.

## 9. Why one cannot include arbitrarily short waits on the same bounded atomic model

One fixed atomic law with fixed bounded probes cannot supply these comparisons for a sequence of single steps tending to zero. This obstruction holds even without locality or compactness. Let \(f\) be a nonconstant real continuum eigenfunction of energy \(\lambda>0\), with a non-atomic component of its law, and \(g\) its fixed bounded discrete representative. The two-point data give
\[
     \mathbb E|g(X_j)-g(X_0)|^2
          =2\|f\|_2^2(1-e^{-j\tau\lambda})
\]
for the stationary chain of any proposed step. For \(r\) insertions at consecutive such times, telescoping the product shows that its difference from \(\mathbb E g(X_0)^r\) is at most
\[
      (r-1)\|g\|_\infty^{r-1}
        \sqrt{2\|f\|_2^2(1-e^{-(r-1)\tau\lambda})}.
\]
The same bound holds on the smooth side with \(f\). Exact equality of all positive-gap words at arbitrarily small positive steps would therefore imply equality of every instantaneous moment. Boundedness and polynomial approximation would identify the laws, impossible for an atomic \(g\). The same contradiction holds even if the representatives vary with the step but have a common uniform bound and the atomic masses are fixed: take a pointwise convergent subsequence by countability and apply dominated convergence. This is an exclusion of one joint family, not a limit used to realize a continuum. Theorem TA is exact at each specified positive step.

## 10. Example and verification

One finite choice uses \(L=2,\ S=8,\ \eta=1/32,\ N=90,\ H=5,\ \epsilon=1/8,\ T=1024\). The complete shell dimensions for \(s=1,\ldots,8\) are
\[
               9,\ 33,\ 65,\ 89,\ 137,\ 233,\ 297,\ 321 .
\]
Here \(3<\log32<4\) gives \(c_*>0.3\), sufficient for (2). The propagation bound on the product graph is \(360a\). The explicit local state counts are large and were chosen for a uniform existence proof.

The [companion script](dimension_bands_checks.py) uses rational inequalities for the choices above, including the gap and positivity estimates, enumerates the shell counts and tests the integer exponent rule at five cluster types. It also checks the profile boundaries numerically through three vertical rotations and the complex moment formula on a representative conditional covariance block, including a repeated low harmonic and nonzero corrections. The latter test uses a principal covariance block with its own square root. It checks the required low moments, not the full joint law of the large matrix. The infinite operator, spectral and mixed-word conclusions follow from the analytic proof. No finite tree truncation is used.
