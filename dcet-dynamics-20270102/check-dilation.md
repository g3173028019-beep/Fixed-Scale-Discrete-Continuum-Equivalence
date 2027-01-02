# Quantitative audit of the dilation obstruction

Use the generating quadratures, the convex body \(K\) and the inner and outer frequency windows of [DL](dilation.md). In lattice coordinates let \(\Phi_K(u)=|K|^{-1}\int_K e^{2\pi i x\cdot u}\,dx\). The implication from an exponentially accurate nearly square commuting probability dilation to spectrality holds. A different averaging argument below gives an explicit loss from any finite nearly orthogonal packing obstruction, without finding a single seed polynomial that works over the entire window.

## 1. Checks on DL

* For a compression \(B_j=V^*T_jV\) within \(\epsilon\) of a truncated unit shift, \(B_j^*B_j-S_j^*S_j\) has norm at most \((2+\epsilon)\epsilon\). The omitted two corners of the projection \(P=VV^*\) cost at most \(2r\) ranks in \(T_j^*T_j-I\), in addition to the defect of the shift itself and the intermediate \(I-P\) term. This indeed gives at most \(b_j+3r\) bad diagonal entries per direction. The argument requires no a priori bound by one on the lifted character values.
* On a support on which the signed shift fits, \(S_j\) preserves the norm, including for the adjoint direction with its own allowed support. The orthogonal complement estimate therefore gives the square-root error of (DL6). A segment starting with its bad components zero accumulates at most \(C_1^{l+1}\sqrt\epsilon\) after \(l\) steps. For fixed positive exponential rate one may subdivide into a bounded number of segments, depending on the rate. The extra origin and nearby lattice vertices of the net in DL §3 lie within the enlarged domain by the fixed buffer. The constraints at those restarts have the indicated codimension bound.
* In (DL9) the normalizing factor is \(n_R/|C_R|\). The trace equals \(n_R\dim\mathcal H_R/|C_R|\), since the seed itself vanishes on bad rows. The clamped isometry is bounded by averaging the pointwise squares of the seed polynomials over a partial orthonormal basis. There is no need to infer pointwise behavior of the original site rows from an averaged approximate operator.
* The uniform translation of each periodic array gives its intensity exactly. The separation constant allows convergence against compactly supported test functions, and finite differences between distinct limiting points retain the required orthogonality by local uniform convergence of the Riemann sums. Empty sets were allowed, but the Bessel equality at rational frequencies excludes them almost surely. Completeness follows by density on compact \(K\). For the last equivalence one uses the convex-body result cited by DL. In the lattice construction, rounding errors are uniform because only bounded integer vectors can enter the difference body. The extra fixed mark shifts must be included as in (DL12).

The shape hypothesis in DL matters. The conclusion controls an inner convex window of asymptotically full size with no arbitrary internal deletions. It applies to an ordinary state-emitting reversible model at high precision because the strict-half tests and a **single** inserted real mark give the isometry and compression estimates on this full inner window; §3 below gives the normalization explicitly.

## 2. A global translation average

Take coordinate shifts in a lattice basis supplied by the likelihoods. Write \(N=|D_R|\), \(r=m-N\), and assume along a subsequence \(r/N\to\delta<\infty\). Let \(h\) count the union of the bad rows of DL §2. Thus
\[
                          h\le 3d r+o(N).
\]
Use the diagonal phases of the good rows there. Take \(F=(R-a_R-C_*)K\cap\mathbb Z^d\), \(N'=|F|\), choosing the constant \(C_*\) large enough that lattice paths within distance three of the smaller body are in \(D_R\). Then \(N'=N-o(N)\) and
\[
                     |F-F|/N'\le \Delta+o(1),\qquad
                              \Delta=|K-K|/|K|.
\]

For a shift \(w\in F-F\) let \(E_w=\{z\in F:z+w\in F\}\). Choose **one path of displacements** from zero to \(w\) that follows the straight segment within sup distance two, using the signed coordinate shifts, with length bounded by \(C_K R\). Its translate from any \(z\in E_w\) stays in the allowed window by convexity. Let \(J\) be a fixed integer so that the propagation estimate of (DL6) tends to zero on segments of length at most \(1+C_K R/J\). This is possible for any fixed rate \(e^{-cR}\). In the exact case, or for an error \(e^{-\omega(R)}\) with \(\omega(R)/R\to\infty\), one can take \(J=1\).

Split the path into at most \(J\) such segments. In the span of the Fourier coordinates \(E_w\), require each of the actual translated inputs at segment starts to have zero bad-row image. This costs at most \(Jh\) dimensions, with no dependence on \(|E_w|\). On this subspace the difference between the good-row images at the two ends, after removing the phase shift \(e_w(\theta_y)\), has operator norm \(o(1)\) uniformly in \(w\). This follows by (DL6), restarting from the **actual** translated vector and summing segment errors. On the orthogonal complement the difference has norm at most two since each end is a contraction. Hence
\[
      \sum_{y\ {\rm good}}\sum_{z\in E_w}
               |V_{y,z+w}-e_w(\theta_y)V_{y,z}|^2
                            \le4Jh+o(N).                         \tag{CD1}
\]
In contrast with a single global seed construction, the subspace can be different on each displacement.

For a good row put \(b_y=(\overline{e_z(\theta_y)})_{z\in F}/\sqrt{N'}\), let \(v_y\) be the conjugate of its row of \(V\) restricted to \(F\), and put \(\lambda_y=|\langle v_y,b_y\rangle|^2\). On bad rows put \(\lambda_y=0\). Summing (CD1) over the displacements and using the variance identity on the \(N'\) phase-adjusted row entries gives
\[
        \sum_{y\ {\rm good}}(\|v_y\|^2-\lambda_y)
                              \le 2J h\Delta+o(N).
\]
The bad rows cost at most \(h\) of the identity trace. Consequently, with \(B=3d(1+2J\Delta)\),
\[
                 \sum_y(1-\lambda_y)
                            \le (1+B)r+o(N).                    \tag{CD2}
\]
For any \(0<t<1\), keep \(\lambda_y\ge1-t\). There are at least \(m-(1+B)r/t-o(N)\) such rows. The Gram of the \(v_y\) is a projection, so for two different retained rows
\[
             |\langle v_y,v_{y'}\rangle|
                 \le\sqrt{(1-\|v_y\|^2)(1-\|v_{y'}\|^2)}\le t .
\]
Resolving each of the two vectors along its own \(b\)-direction, with error norm at most \(\sqrt t\), gives
\[
                   |\langle b_y,b_{y'}\rangle|
                       \le \frac{t+2\sqrt t}{1-t}.              \tag{CD3}
\]

**Theorem CD.** Let \(P_K(\epsilon,L)\) be the largest cardinality of a subset of \([0,L]^d\) with \(|\Phi_K(x-y)|\le\epsilon\) for distinct points. Fix \((t+2\sqrt t)/(1-t)<\epsilon<1\). For every \(L>0\),
\[
         \liminf_{R\to\infty}\frac{m}{N}
              \ge 1+
               \frac{t}{1+B-t}
                  \left(1-\frac{P_K(\epsilon,L)}{|K| L^d}\right)_+ .
                                                                    \tag{CD4}
\]
Indeed periodically extend the phases scaled by \(R\), as in DL §4. Inside every fixed-size translated box, (CD3) and local uniform Riemann convergence ensure the required \(\epsilon\)-bound for large \(R\). Two copies of the same row do not occur together there. Averaging over the placement of the box bounds the intensity of retained phases by \(P_K(\epsilon,L)/L^d\). Compare with (CD2) and rearrange. If \(m/N\) has unbounded subsequences use a subsequence approaching the lower limit, unless that limit is infinite. This proves CD.

For every nonspectral convex \(K\), some finite \(L,\epsilon>0\) make (CD4) strictly larger than one. Otherwise take larger and larger cubes with \(\epsilon\downarrow0\) and at least critical density. Trim to that density and periodize the cubes with intervening gaps of size tending to infinity but \(o(L)\). They have a uniform separation by continuity at zero, and every local limit of translated sets is orthogonal. The intensity and Plancherel argument of DL §4 would give a spectrum. In particular (CD4) is a family of finite geometric certificates for the proportional loss. Any other upper bound on the local limiting intensity can be substituted for \(P_K(\epsilon,L)/L^d\).

**Variable accuracy.** For \(D_R=RK\cap\mathbb Z^d\) and errors \(e^{-w}\) with \(w\ge C\log(2+R)\), take \(J=O(1+R/w)\). In (CD1) keep \(h\le 3dr+O(R^{d-1})\) before multiplying by \(J\). The segment errors still tend uniformly to zero for sufficiently large fixed \(C\). For any fixed packing certificate with \(P_K(\epsilon,L)<|K|L^d\), (CD2)–(CD4) then give \(r+O(R^{d-1})\gtrsim R^d/J\). This independently recovers the order of the lower bound (DO1) of [DL §7](dilation.md), by an average over all displacements.

## 3. Application to reversible finite models and retained sites

Use the trigonometric experiment of [PC](predict.md), at a fixed positive tick \(\tau\) with a finite present probability alphabet. Assume the support characters can all be supplied by fixed signed complex linear combinations of the letters, and the available shifts include a lattice basis. The latter condition can be replaced by a fixed generating family, with the adjustment below. Let \(A\) be the cubic path cost (PC1) and set
\[
        K=\{p:A(p)\le1\},\qquad
        R=(u/(2\tau))^{1/3},\qquad c_{\rm cut}=|K|(2\tau)^{-d/3}.
\]
This is a centrally symmetric convex body. Wait at zero to equalize the durations of any two admissible paths and combine the positions pointwise. The velocity constraint is convex and the quadratic cost strictly convex, so \(A\) is convex. In fact the triangle inequality for \(A^{1/3}\), together with positive homogeneity, follows by its unit ball. The argument for strict convexity is given in §4.

Consider a stationary ordinary state-emitting reversible model matching the prescribed word law on lengths sufficient for the preparation tests below, with error at most \(e^{-u}\) in total variation. It may vary with \(u\). It can be finite with \(m\) sites, or countable with a chosen set of \(m\) sites carrying mass at least \(1-e^{-u}\). For the exact law the latter applies with \(m=N_\pi(e^{-u})\). All estimates are uniform over these models. Select the symmetric inner window
\[
                         D_R=(R-C)K\cap\mathbb Z^d
\]
for a sufficiently large fixed \(C\). The bounded-discrepancy rounding in [HC §4.1](tail-constant.md) gives a strict-future test \(g_p\) for each \(p\in D_R\) of length \(O(R)\) and sup norm at most \(\exp(\tau A(p)+C_1(1+|p|)^2)\). Its conditional expectation at the present continuum state is \(e_p\). To recall the uniform estimate, a path within one of the optimal cost has prefix costs within one of their own optimum by replacement. The duration beyond the last visit to the unit ball costs \(O(R)\) by summing the bounds on dyadic shells, and the initial piece may be replaced by a bounded straight segment. Rounding the convex increments over unit times by choosing a largest cumulative deficit keeps each cumulative error bounded. This leaves a bounded lattice correction and changes the integrated quadratic cost by \(O(R^2)\). The signed alphabet cost is only exponential in the length. Thus \(C\) can be chosen to ensure
\[
                       \max_{p\in D_R}\|g_p\|_\infty
                                  \le e^{u/2-cR^2}
\]
for some \(c>0\). The tests use only a fixed multiple of \(R\) observations in each strict half and one possible middle reading. For sequences of allowed block lengths \(L(u)/u^{1/3}\to\infty\) this always fits. Using (PC6) alone also suffices by allowing a slowly growing \(a_R=o(R)\) and a slowly growing length factor.

For each retained site take the hidden conditional expectation of \(g_p\) on its future, multiplied by the square root of its stationary mass. Stack the resulting rows into a matrix \(W\) with columns indexed by \(p\). Reversibility of the hidden model identifies the same conditional values on the reversed strict past. The two halves are independent given the site, and the central emission is conditionally independent of both. Pairing the past test with the future test first with no middle letter, and then with letter \(i\), gives
\[
                 \|W^*W-I\|+\max_i\|W^*L_i W-A_i\|
                                                   \le e^{-c'R^2}.
\]
Here \(L_i\) is the actual diagonal of the hidden letter on the retained sites. The bound uses only the product of the two sup norms, the two error budgets for total variation and omitted mass, and the polynomial window size. It does not assume any transfer identity on an approximate model. In particular \(W^*W\) is invertible. The exact isometry \(V=W(W^*W)^{-1/2}\) changes these estimates by at most a constant factor, since the positive \(L_i\) have norm at most one. This places the comparison in (CD1)–(CD4) with \(J=1\).

If the available shifts generate the lattice but do not contain a lattice basis, first choose fixed signed step words representing a basis and its negatives. DL §2's bad-row bound now uses all the originally available generators, replacing \(d\) in \(B\) by their number. The good diagonal phases for these generators satisfy the products for basis words by definition of the new phases. Follow a digital path using those fixed words, enlarging the bounded buffer in §2. The final phase product then agrees with the character of the chosen basis displacement. The proof uses no other relations between the original phases. This gives the same strict conclusion. The actual cost body throughout uses the increments with the signed one-letter preparations. If only a proper subset of the support characters can be prepared in one reading, the stronger body using every support character is not justified by this argument alone.

The lower bound therefore applies simultaneously to the least reversible state count in the finite-precision problem and to every retained set in an exact reversible chain. The matching upper coefficient when \(K\) tiles follows from [HA §6](tail-constant.md), for finite-precision models varying with \(u\), under \(\log L(u)=o(u)\) and the preceding lower-test length requirement. For a fixed exact chain even a tile need not yield equality, as the rank-one obstruction HR there illustrates.

## 4. Every cubic action body is strictly convex

There is no need to restrict the qualitative nontiling assertion to special aspect ratios or to Euclidean balls. Let \(D\) bound the Euclidean speeds of all admissible paths in (PC1) and write \(Q(x)\ge c|x|^2\). For two different endpoints \(x,y\), take nearly optimal paths and wait at zero to equalize their durations. The common duration is at least \(|x-y|/(2D)\). During its final interval of length \(|x-y|/(4D)\) the positions stay at distance at least \(|x-y|/2\), by the speed bound. The exact quadratic convexity identity integrated over that interval gives
\[
 A(t x+(1-t)y)
       \le t A(x)+(1-t)A(y)
                      -\frac{c}{16D}\,t(1-t)|x-y|^3
                            \qquad(0<t<1).
\]
Indeed the initial near-optimality errors can be made arbitrarily small. Thus \(K\) is strictly convex. In every dimension \(d\ge2\) it cannot tile by translation, by the polytope necessity in the [convex tiling theorem used by DL](https://math.bme.hu/~matolcsi/55_ACTA_megjelent#page=2). Therefore the finite reversible state count in §3 has a **strict proportional excess** over the free leading coefficient for every such experiment in visible dimension at least two, even without a degree bound. The same holds for retained mass in every exact reversible chain. Together with the separate one-dimensional result [HR](tail-constant.md) this distinguishes the two meanings of approximation. An interval tiles, so the free coefficient at visible rank one is attained by finite reversible models changing with precision. It is not attained by a single exact reversible chain.

For arbitrary \(K\) an explicit variational upper coefficient is \(\Delta_{\rm pack}(2\tau)^{-d/3}\), from [HA](tail-constant.md), with \(\Delta_{\rm pack}\) the infimum of covolumes of lattices packing \(K\). The lower certificate (CD4) uses near-orthogonality of *frequencies* instead. There is no assertion that these two geometric optimizations agree.

## 5. A uniform numerical separation for planar rectangular tori

Consider the coordinate quadratures with \(Q(x,y)=a x^2+b y^2,\ 0<a\le b\), and the one-step displacement set consisting of the signed coordinate vectors and the blank. The word precision and length assumptions are those of §3.

**Theorem CR.** For every such rectangular aspect ratio, the reversible lower coefficient in §3 is at least
\[
                            (1+2\cdot 10^{-10})\,c_{\rm cut}.      \tag{CD5}
\]
The constant is deliberately conservative. The bound applies to the finite approximation problem and to the retained-atom problem. It follows from the two-dimensional packing argument below and a rational-arithmetic certificate of the Fourier inequalities in §6. No numerical assertion about the optimum is needed to distinguish the reversible and directed coefficients.

### 5.1. Shape and normalization

For \(x,y\ge0,\ a x\ge b y\) the action in [PC8](predict.md) is
\[
              3A(x,y)=a x^3+3 b x y^2+b(a-b)y^3/a .
\]
Indeed decrease \(x\) first to \(by/a\) with \(y\) fixed, then decrease both at fixed ratio \(a x=b y\). In the other sector exchange \(a,x\) with \(b,y\). Take absolute values in other quadrants. In the variables \(U=a^{1/3}|x|,\ V=b^{1/3}|y|\) and \(p=(a/b)^{1/3}\), define
\[
 F_p(U,V)=
   \begin{cases}
      U^3+V^3+3pU^2 V-p^3 U^3,& V\ge p^2 U,\\
      U^3+V^3+3UV^2/p-V^3/p^3,& V\le p^2 U .
   \end{cases}
\]
Thus \(3A=F_p\); at \(p=0\) use the continuous limit \(U^3+V^3\). Write \(Q_p\) for the first-quadrant region \(F_p\le1\). It lies in \([0,1]^2\). The body \(K\) of §3 is a linear image of the four reflected quadrants of \(Q_p\). In particular
\[
             |K|=\frac{4\cdot3^{2/3}}{(ab)^{1/3}}\,
                                \operatorname{area}(Q_p).
\]
Use the further positive coordinate scalings \(c(p),e(p)\) in §6, and let \(B_p\) be the four-quadrant body with scaled coordinates. Changes of body by an invertible linear map \(T\) change the phase point set by \(T^{-\mathsf T}\). Its intensity and body volume are then multiplied by the same factor \(|\det T|\), and the normalized Fourier correlations at the corresponding differences agree. Thus the density ratio used in (CD4) is invariant under these normalizations.

### 5.2. How three forbidden distance ranges bound density

The numerical inequalities we need are
\[
\begin{split}
           |B_p|&\ge 3.50,\\
           |\Phi_{B_p}(z)|&>1/1000
         \quad\text{if }\ |z|\in
         [0,.553]\ \cup\ [.605,.950]\ \cup\ [1.090,1.210] .
\end{split}                                                       \tag{CD6}
\]
All distances here are ordinary Euclidean distances. The proof uses the second positive region of the Fourier transform as well as the first zero.

In a configuration avoiding these three ranges there are at most **four** other points at distances below \(.950\) from any one point. Each such distance is in \((.553,.605)\). Two neighboring radial directions have angular gap greater than \(54^\circ\): at angles at most \(54^\circ\), the largest chord with both endpoints in this radial interval is below \(.553\). This follows by checking the endpoints of the radii in the squared cosine law. With at least five neighbors every cyclic gap would then be below \(144^\circ\). For a pair of consecutive neighbors their chord is either below \(.605\), in which case the angular gap is below \(66.5^\circ\), or above \(.950\), in which case it is above \(103^\circ\). The first implication uses \(2(.553)\sin(33.25^\circ)>.605\); the second again uses the maximal squared chord at the endpoints, with \(2(.605)\sin(51.5^\circ)<.950\).

Two large gaps would force a total greater than \(2(103^\circ)+3(54^\circ)>360^\circ\). Thus there would be three consecutive small gaps. Their combined angle is between \(162^\circ\) and \(199.5^\circ\). The distance between the two outer neighbors is then at least \(2(.553)\cos(9.75^\circ)>1.090\) and at most \(2(.605)=1.210\), forbidden by the third range. This proves the four-neighbor assertion. The elementary trigonometric bounds may for example be checked by alternating sine and cosine series on \([0,1]\) through degree ten and \(3.1415926<\pi<3.1415927\).

Put \(a_0=.553\). In the Voronoi region of each point intersect the disk of radius \(a_0/\sqrt2\) about that point. Only the at most four neighbors within \(\sqrt2 a_0<.950\) can cut into the disk. Each removed circular cap has area at most
\[
                \frac{a_0^2}{2}\big(\pi/4-1/2\big)
\]
since its bisector is at distance at least \(a_0/2\). The remaining area is therefore at least \(a_0^2\). The interiors are disjoint, so the intensity is at most \(1/a_0^2\). This argument applies to the rescaled periodic arrays in §2 directly, since only bounded distances occur and hence local uniform convergence of the Fourier sums suffices.

For (CD4) use \(t=2\cdot10^{-7}\), so the right side of (CD3) is below \(1/1000\). In this precision regime \(J=1\), and \(\Delta=4\) by symmetry. The constant called \(B\) in (CD2) is \(54\). Substitution gives the relative excess at least
\[
            \frac{2\cdot10^{-7}}{55-2\cdot10^{-7}}
                        \left(1-\frac{1}{3.50(.553)^2}\right)
                         >2\cdot10^{-10},
\]
as asserted, subject to (CD6).

## 6. Reproducible certificate for (CD6)

Use the positive coordinate scales \(c(p),e(p)\) obtained by linear interpolation of the integer pairs in the program below, divided by \(10^6\) at \(p=j/20\). They lie between \(1\) and \(1.14\), with one-sided derivatives bounded in magnitude by \(0.37\). Use the angle parameter
\[
                \beta(t)=((1-t^2)/(1+t^2),2t/(1+t^2)),
                                  \quad 0\le t\le1 .
\]
Reflections cover the other quadrants. With \(r\) the radial variable, the unnormalized quantity tested is
\[
   I(p,r,t)=\int_{Q_p}
           \cos(2\pi r\beta_1(t)c(p)U)
           \cos(2\pi r\beta_2(t)e(p)V)\,dU\,dV .
\]
Then \(\Phi_{B_p}(r\beta(t))=I(p,r,t)/|Q_p|\) and \(|Q_p|\le1\). The scaled area is \(4c(p)e(p) I(p,0,t)\).

### 6.1. Quadrature and interpolation errors

Split the quadrant into the two sectors \((U,V)=(\rho,s\rho)\) and \((s\rho,\rho)\) with \(0\le s\le1\). Their upper radial bounds are \(R=F^{-1/3}\) with \(F=F_p(1,s)\) and \(F=F_p(s,1)\) respectively. The integral in each sector is
\[
               \int_0^1 \int_0^{R(p,s)} J(\rho,s)\,d\rho\,ds
\]
where \(J\) is \(\rho\) times the cosine product. The parameter \(p\) also occurs in the scalings of \(J\).

* In \(s\), \(F\ge1\), \(0\le F_s\le7\), \(F\) is convex with continuous first derivative, and \(\int_0^1 F_{ss}\le7\). For instance on \(s<p^2\) in the first sector, \(F_{ss}=6s+6/p-6s/p^3\ge0\). Hence \(|R_s|\le7/3\) and \(\int_0^1|R_{ss}|\le25\). At all the frequencies tested, \(|J_\rho|\le14,\ |J_s|\le9\rho^2,\ |J_{ss}|\le81\rho^3\), by \(r\le1.21\). Twice differentiating the inner integral gives an integrated absolute second derivative summed over both sectors of at most
\[
                  2(81/4+2\cdot9\cdot7/3+14(7/3)^2+25)<330 .
\]
The midpoint rule in \(s\) with \(N=512\) therefore costs at most \(330/(8N^2)<0.000158\). The bound uses the supremum \(1/(8N^2)\) of the midpoint error kernel, so an integrated second derivative suffices.
* In \(p\), the two formulas give \(|F_p'|\le3,\ |F_p''|\le6\) where primes here mean differentiation in the parameter, including the one-sided bounds at \(s=p^2\). On \(s<p^2\) put \(s=p^2 v\) **after** differentiating: the second derivative becomes \(6p v^2(1-2v)\). The first derivatives agree at the switch. Thus \(|R_p'|\le1,\ |R_p''|\le6\). Within a scaling interpolation interval the derivative bounds for \(J\) in \(p\) are \(4.1\rho^2\) and \(17\rho^3\), by the slope bound and the cosine product formula. The resulting bound on \(|I_{pp}|\) is \(2(17/4+2\cdot4.1+14+6)<70\). At \(r=0\) the same estimate with \(J=\rho\) gives \(|I_p|\le2,\ |I_{pp}|\le14\), and hence \(|(4ceI)_{pp}|\le90\) for the area.
* For \(r,t\) differentiate under the integral. View the cosine product as a sign average of a cosine of the sum. The mean squared linear argument before the \(2\pi r\) factor integrates over the quadrant to at most \(1.14^2/3\) for a unit direction, by comparison to \([0,1]^2\) and cancellation of cross terms. With \(|\beta'|\le2,\ |\beta''|\le6\) we get \(|I_{rr}|\le18,\ |I_{tt}|\le140\).

Piecewise linear interpolation in the three parameters, using the grid steps \(1/200,\ 1/100,\ 1/128\) respectively, costs at most
\[
            \tfrac18\left(70/200^2+18/100^2+140/128^2\right)<0.00152 .
\]
All scale knots are grid points. The bound follows by telescoping the three interpolation operators, each a sup-norm contraction, and also holds at the piecewise \(C^2\) switches because first derivatives are continuous there.

### 6.2. Integer evaluation

The program integrates the cosine Taylor expansion through **total** degree 42 in the linear argument, after averaging the two possible signs. The coefficient of the monomial of degrees \(2a,2b\) uses \(1/((2a)!(2b)!)\). The radial moment in either sector at the midpoint is \(R^{2a+2b+2}s^{2b}/(2a+2b+2)\) or its swapped version. Use \(710/113\) in place of \(2\pi\). This costs \(<0.000002\) by the Lipschitz bound on cosine, and the Taylor error is at most \(12.5^{44}/44!<0.000001\), since the argument modulus is bounded by \(2\pi\cdot1.21\cdot1.14\sqrt2<12.5\).

All the remaining operations below are integer or rational. At each midpoint the variable denoted by `r` in the moment routine is \(\lfloor D R\rfloor\), where \(D=10^{20}\). The bounded factors for the two squared coordinates are rounded down with error at most \(4/D\). Raising one of them to power \(j\) with the indicated roundings costs at most \(5j/D\), by telescoping on \([0,1]\). Thus the absolute error of each averaged moment is less than \(250/D\). After multiplication by the Taylor coefficients the sum of these errors is at most \((250/D)e^{12.5}\). Final coefficient rounding costs at most \(253(1.21)^{42}/10^{15}<10^{-8}\). The total error including quadrature and interpolation is therefore below \(0.00169\).

Running the following program gave lower bounds \(0.003875290429021\), \(0.003663574766225\), \(0.003085574804974\) on the signed unnormalized grid values on the three ranges respectively. The signs are \(+,-,+\). The minimum sampled area proxy was \(3.532550080154715\). Subtracting the preceding error leaves more than \(1/1000\) on all three ranges. For the area the error is less than \(4(1.14)^2(0.000162)+90/(8\cdot200^2)<0.002\). This verifies (CD6).

```python
from math import factorial
from fractions import Fraction as Q
P=[(1000000,1000000),(1018288,1009216),(1035535,1017851),
   (1051609,1025999),(1066380,1033746),(1079736,1041168),
   (1091588,1048329),(1101874,1055276),(1110569,1062039),
   (1117684,1068629),(1123270,1075042),(1127414,1081258),
   (1130231,1087243),(1131860,1092958),(1132452,1098362),
   (1132162,1103413),(1131144,1108077),(1129542,1112326),
   (1127488,1116144),(1125095,1119522),(1122462,1122462)]
def root(n):
    a=1<<((n.bit_length()+2)//3)
    while True:
        b=(2*a+n//(a*a))//3
        if b>=a:return a
        a=b
N=512
M=200
T=128
K=21
D=10**20
B=10**15
def pw(x):
    a=[D]
    for _ in range(K):a.append(a[-1]*x//D)
    return a
def moment(u):
    p=Q(u,M)
    A=[[0]*(K+1) for _ in range(K+1)]
    for e in range(1,2*N,2):
        z=Q(e,2*N)
        f=1+z**3+3*p*z-p**3 if z>=p*p else 1+z**3+3*z*z/p-z**3/p**3
        g=1+z**3+3*p*z*z-p**3*z**3
        for swap,F in enumerate((f,g)):
            r=root(D**3*F.denominator//F.numerator)
            X=r*r//D
            Y=X*e**2//(2*N)**2
            U,V=(pw(X),pw(Y)) if not swap else (pw(Y),pw(X))
            for a in range(K+1):
                Z=X*U[a]
                for b in range(K+1-a):
                    A[a][b]+=Z*V[b]
    return A
ranges=[(0,553,1),(605,950,-1),(1090,1210,1)]
L=[list(range(a,b,10))+[b] for a,b,sgn in ranges]
margins=[B]*3
area=10**17
for u in range(M+1):
    i,j=min(u//10,19),u-10*min(u//10,19)
    c,e=[Q((10-j)*P[i][r]+j*P[i+1][r],10**7) for r in (0,1)]
    A=moment(u)
    for a in range(K+1):
        for b in range(K+1-a):
            k=a+b
            z=Q(A[a][b],N*D**3*(2*k+2))*Q(710,113)**(2*k)
            z*=(-1)**k*c**(2*a)*e**(2*b)/(factorial(2*a)*factorial(2*b))
            A[a][b]=B*z.numerator//z.denominator
    area=min(area,int(4*A[0][0]*c*e))
    for k in range(T+1):
        x=T*T-k*k
        y=2*T*k
        h=1000*(T*T+k*k)
        W=[h**(2*K-2*j)*sum(A[a][j-a]*x**(2*a)*y**(2*(j-a))
            for a in range(j+1)) for j in range(K+1)]
        for l,(_,_,sgn) in enumerate(ranges):
            for v in L[l]:
                Z=0
                for w in reversed(W):Z=Z*v*v+w
                margins[l]=min(margins[l],sgn*Z//h**(2*K))
    if u%20==0:print(u,margins,area,flush=True)
print(margins,area)
```

## 7. An upper bracket for the planar reversible constant

In the notation of §5, the finite-model quantity of [HA](tail-constant.md) satisfies
\[
  1+2\cdot10^{-10}\ \le\
    \liminf_{u\to\infty}\frac{m_{\rm rev}(u)}{c_{\rm cut}u^{2/3}}
      \ \le\ \limsup_{u\to\infty}\frac{m_{\rm rev}(u)}{c_{\rm cut}u^{2/3}}
      \ \le\ 1.09 .                                              \tag{CD7}
\]
The upper estimate here uses \(\log L(u)=o(u)\) and applies to approximation with a model allowed to vary with \(u\). For the unit aspect ratio the upper constant \(1.09\) can be replaced by \(1.08\). The bounds do not assume that the exact limiting ratio exists.

To see the general upper bound, work before the final coordinate scaling with the symmetric body \(F_p(|x|,|y|)\le1\). Use the translation lattice generated by \((0,2),(h,1)\) for \(h>1\) and \(F_p(h,1)\ge8\). A lattice vector with first coordinate of magnitude at least \(2h\) lies outside the interior of twice the body. At first coordinate zero any nonzero vector has second coordinate of magnitude at least two; at first coordinate \(\pm h\) it has second coordinate of magnitude at least one. This proves the packing since \(F_p\) is increasing in each nonnegative coordinate, also immediate from the clipped cost formula. Its ratio of covolume to body area is \(2h c(p)e(p)/|B_p|\).

The certificate in §6 actually gives \(|B_p|>3.53\). On each of one thousand equal parameter intervals take the separate upper endpoint maxima \(x,y\) of the two piecewise linear scalings and set \(h=1.09\cdot3.53/(2xy)\). The following exact checks passed, appending this code to the definitions of \(P\) and the rational class above. For fixed \(h\), \(F_p(h,1)\) increases until \(p^2h=1\) and then decreases by differentiation in the two formulas. Thus the two endpoint tests cover the entire interval. This proves the general upper bound by HA.

```python
def scale(j,l):
    i=min(j//50,19)
    x=j-50*i
    return Q((50-x)*P[i][l]+x*P[i+1][l],50000000)
def Hval(p,h):
    return (1+h**3+3*p*h**2-p**3*h**3 if p*p*h<=1
            else 1+h**3+3*h/p-1/p**3)
for j in range(1000):
    x,y=[max(scale(j,l),scale(j+1,l)) for l in (0,1)]
    h=Q(109*353,20000)/(x*y)
    assert h>1 and min(Hval(Q(v,1000),h) for v in (j,j+1))>8
```

For \(a=b\) the identity \(6A=a(|x+y|^3+|x-y|^3)\) reduces the body by a linear transformation to the unit \(\ell^3\) disk. Put \(v=2^{2/3}\) and let \(s>v\) solve \(s^3+3v^2s=32\). The vectors
\[
                         (v,v),\quad ((s+v)/2,(v-s)/2)
\]
generate a packing lattice. The first vector has \(\ell^3\) norm two. For coefficient one on the second vector the two shortest choices of the first coefficient are zero and minus one by convexity and symmetry, and both give norm two. For second coefficient of magnitude at least two, the coordinate difference has magnitude at least \(2s>2v\), excluding the interior by Hölder's inequality. The covolume is \(vs\). The bounds \(1.58740<v<1.58741,\ s<2.4014\), checked by cubing and substitution, give \(vs/3.53<1.08\). This yields the improved upper bound for the square.
