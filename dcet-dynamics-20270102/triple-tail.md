# Twice the concentration exponent from three branches

**Main result (CS and CA, §§3–4).** At any one fixed positive tick on a flat \(d\)-torus, the minimum placement dimension \(d+1\) for the generating quadrature or scalar G2 experiment also admits the optimal three-arm tail exponent \(2d/3\). A single irreducible commuting directed construction works over any prescribed ray bounded away from zero. For any bounded-degree mixed comparison involving infinitely many times, the same lower exponent holds regardless of placement dimension. This doubles the one-cut information exponent \(d/3\) of [PC](predict.md). For a single clock in larger placement dimensions the present lower proof need not apply.

Sections 1 and 2 give simpler late-ray constructions. The [separate reversible argument](review-triple-tail.md) uses a different arrangement to obtain both optima with detailed balance.

Let \(K_s e_p=e^{-sQ(p)}e_p\) be ordinary heat on a flat \(d\)-torus and let the finite alphabet linearly supply every signed coordinate character and the blank. The stationary site tail count \(N_\pi(\epsilon)\) is the minimum number of sites carrying mass at least \(1-\epsilon\). The three branches are conditionally independent given the common stationary root. Each starts after a positive wait and may have any finite record. The site model may be directed, with no tail or regularity assumption.

**Theorem CT.** Suppose there is a common uniformly bounded number \(D\) of possible successors in the union of the measured transitions. If the heat and site laws agree on three branches at arbitrary schedules in an infinite set of positive times, then
\[
                         N_\pi(e^{-u})\ge c u^{2d/3}
                           \qquad(u\text{ sufficiently large}).  \tag{CT1}
\]
The constant may depend on \(D\). Even a finite set of at least \(D+1\) distinct times suffices. In particular a separated finite-dimensional placement with a fixed jump cap cannot have the single-cut exponent \(d/3\) of [PC](predict.md) in this experiment. No nondegeneracy of the heat spectrum is needed.

**Proof.** Use the strict-future isometry \(J\) and site evaluation rows \(v_x\) of [TJ §1](triple-jumps.md), omitting zero masses. By (TJ1), all \(K_s v_x\) lie in the span of the rows of the successors of \(x\), of dimension at most \(D\). Thus each row occupies at most \(D\) different energies. Indeed \(D+1\) energies against \(D+1\) distinct positive times give a nonsingular exponential matrix by Rolle's theorem as in PF. For any one used time, each \(M_{e_i}K_s v_x\), with \(e_i\) here a coordinate character, also belongs to that neighbor span. Hence this shifted row occupies at most \(D^2\) energies. The tuple
\[
                    Q(p),\ Q(p+e_1),\ldots,Q(p+e_d)
\]
separates all integer frequency vectors \(p\), by differencing and nonsingularity of the polarization of \(Q\). Each row therefore has at most \(D^{2d+1}\) nonzero Fourier coefficients. Denote this uniform bound by \(L\).

Fix one measured tick. Every character \(e_p\) with \(\|p\|_\infty\le2R\) is prepared exactly from the unit by a signed strict-future list of length at most \(2dR\) and absolute coefficient cost at most \(e^{C R^3}\). Indeed follow a coordinate path and undo the product of the nonzero heat multipliers, as in [PC6](predict.md). All hidden probabilities are bounded by one. Thus \(\|J e_p\|_\infty\le e^{C R^3}\). Three-branch equality yields
\[
        \sum_x\pi_x (Je_p)(x)(Je_q)(x)\overline{(Je_{p+q})(x)}=1.
\]
For all \(p,q\) in the radius-\(R\) frequency box a set of site mass \(1-e^{-u}\) must contain a nonzero summand, provided \(3 C R^3<u\). A fixed site supplies at most \(L^2\) of these ordered pairs by its support bound. There are \((2R+1)^{2d}\) pairs. Taking \(R\) a small fixed multiple of \(u^{1/3}\) proves (CT1). \(\square\)

## 1. A matching concentration construction

**Theorem CU.** For any flat \(d\)-torus with a weak strictly interior encoding of the first coordinate quadratures and for all sufficiently late ticks, (CT1) is sharp. One countable reversible commuting positive semidefinite family on a separated \(2d\)-dimensional placement has uniformly bounded jumps and matches the full three-arm laws on a late ray, with
\[
                    N_\pi(e^{-u})\asymp u^{2d/3}.                \tag{CT2}
\]
The model is irreducible and aperiodic. For the circle this placement is the sharp plane of [TP and TL](triple-jumps.md). For \(d>1\) the sharpest placement dimension in [TG](triple-jumps.md) is \(d+1\) and the construction here uses more coordinates. The rate question and the minimum placement question are distinct.

### 1.1. A confinement function for three directions at once

We use the real-mode and channel notation of [TP, TG](triple-jumps.md). Initially take all frequencies of sup norm one as low labels, and measure the desired linear combinations of them. A larger fixed low block works by the same change of scale as in §7 there. Our physical lattice is \(Y=\mathbb Z^d\times\mathbb Z^d\), with coordinate \(y=(a,b)\). In the next few formulas \(|\cdot|\) is the Euclidean norm. We need the costs of motion along the first axis to be controlled by **both** \(|a|^2\) and \(|a+b|^2\), even when one is small; motion along the second axis should cost only \(O(|b|^2)\).

Take a smooth nondecreasing cutoff \(\chi\) zero through \(1/4\) and one from \(1/2\) onward. Define, with value zero at \((0,0)\),
\[
 H(a,b)=|b|^3+
   (|a|^3+|b|^3)
     \chi\left(\frac{|a|}{|a|+|b|}\right)
     \chi\left(\frac{|a+b|}{|a|+|b|}\right).                     \tag{CT3}
\]
This is homogeneous of degree three, \(C^1\), and bounded above and below by positive multiples of \(|y|^3\). Near \(b=0\) away from the origin both cutoff factors are constant one, while near \(a=0\) or \(a+b=0\) the product vanishes. Compactness on the unit sphere and homogeneity thus give
\[
 \begin{split}
 |\partial_a H|&\le C\min(|a|^2,|a+b|^2),&
 |\partial_b H|&\le C |b|^2,\\
 |H-|b|^3|&\le C\min(|a|^3,|a+b|^3),&
 |H-|a|^3|&\le C |b|^3.
 \end{split}                                                      \tag{CT4}
\]
On the incidence cone \(|a+b|\ge |a|\ge |b|\) one has \(H=|a|^3+2|b|^3\).

At each \(y\) put one distinguished cluster of unnormalized mass \(\mu_y=c_0 e^{-\lambda H(y)}\), with a sufficiently small fixed \(\lambda>0\), and let \(p_j=c_1 e^{-\lambda|j|^3}\) on \(\mathbb Z^d\). Both arrays are normalized separately. For each signed orientation \(n\) of a high Fourier label, take \(Q_n=[-4,4]^d\cap\mathbb Z^d\) for sup norm two, and \(Q_n=n+([-1,1]^d\cap\mathbb Z^d)\) otherwise. Use
\[
 \begin{split}
 f_{n,A}(a,b)&=\sqrt{\frac{p_b}{|Q_n|\mu_y}}\,
                                      \mathbf1_{\{a\in Q_n\}},\\
 f_{n,B}(a,b)&=\sqrt{\frac{p_a}{|Q_n|\mu_y}}\,
                                      \mathbf1_{\{b\in Q_n\}},\\
 f_{n,C}(a,b)&=\sqrt{\frac{p_b}{|Q_n|\mu_y}}\,
                                      \mathbf1_{\{a+b\in Q_n\}} .
 \end{split}                                                      \tag{CT5}
\]
The partner coordinate is \(b,a,b\) respectively. Each squared norm on a fixed partner group equals the corresponding \(p\), so each total norm is one. All orientation slots are separate, with only boundedly many active at a cluster. By (CT4) each value is at most \(C\exp(C\lambda|n|^3)\), uniformly even over unbounded partner coordinates. Ratios within a group are at most \(C\exp(C\lambda |n|^2)\). This follows from the derivative bound along the bounded-length segments joining its points, including on channel \(C\) where \(a\) varies at fixed \(b\).

Project onto a profile separately on each partner group. Exactly as in TG, adjacent high labels coupled by a low mode have a unique matching of orientations. The reciprocal-overlap correction in a matched channel is \(\sqrt{|Q_n||Q_{n'}|}/|Q_n\cap Q_{n'}|\), uniformly bounded and exact for both projections. These groups have uniformly bounded diameters. Use actual amplitudes \(\gamma f_{n,r}\) for the six slots of a high real mode, with \(\gamma>0\) sufficiently small.

### 1.2. Avoiding a heavy tail from the auxiliary channel

As in (TJ6), prescribe total auxiliary mass at each lattice point
\[
        m_y=\frac{1-\gamma^2\sum_{n=\pm i,\, r=A,B,C} f_{n,r}(y)^2}
                        {D_0^2-1}\,\mu_y ,
           \qquad \|i\|_\infty=2,\qquad D_0=2.                  \tag{CT6}
\]
This is independent of the size-two label and between fixed positive multiples of \(\mu_y\). The analogue of (TJ7) uses \(6\gamma^2\). To put the fourth, auxiliary, channel on these weights, one cannot move an ordinary dyadic cell a bounded distance **outward** for free. Even a one-step mass ratio may be arbitrarily large. We use a different seed in the anchored placement theorem.

The auxiliary types are the high labels \(i\) of sup norm at least four, with height \(h=\|i\|_\infty-3\). Use the same signed quotient label graph and aligned dyadic cells as in [TG §6.1](triple-jumps.md), now in ambient dimension \(2d\). Denote by \(z(i,C)\) the interpolated center of [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md), moving from cell center to parent center over each height annulus. This seed is Lipschitz in the cluster graph and \(|z-y|\le C_d h\) for \(y\in C\). Replace it by the radial inward shift
\[
                   f(i,C)=\left(1-\frac{A h}{|z|}\right)_+ z
                                                                    \tag{CT7}
\]
with value zero at the origin and large fixed \(A\). This is Lipschitz, since for fixed cutoff radius the radial soft threshold is nonexpanding, and its dependence on that radius is 1-Lipschitz. It remains within \(O_A(h)\) of the cell.

Use [anchored placement PA1 and PA3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/placement_anchored.md) with power exponent \(d<2d\). The graph-ball condition is that of S, since changing the seed leaves the graph unchanged. The height-annulus condition remains true: in a cube of side \(R\), seeds at heights \(R\) through \(2R\) involve \(O(R^d)\) types, and for each type only \(O_A(1)\) cells by the displacement bound. This gives the full condition by dyadic summation. Fix \(1/2<\eta<2/3\). The resulting integer positions \(F\) have bounded occupancy, bounded adjacent distances and
\[
              |F-f|\le C_d' h,\qquad |F-f|\le C_A h^\eta .
\]
The first constant is independent of \(A\) by the uniform anchor bound; this order of choices is important.

These positions have the crucial property
\[
                        H(F)\le H(y)+C h^{3\eta}
                                           \quad(y\in C).         \tag{CT8}
\]
Indeed if \(|z|\le Ah\), use the second correction bound and cubic growth. Otherwise homogeneity and the lower bound on \(H\) give
\(H(z)-H(f)\ge cAh|z|^2\).
The errors \(H(y)-H(z)\) and \(H(F)-H(f)\) in absolute value are at most \(C h|z|^2\) by the gradient bound and the first correction estimate, with \(C\) independent of large \(A\). Choose \(A\) to dominate them. This proves (CT8).

Give each moving cluster of height \(h\) the mass
\[
                          w_h m(C),\qquad w_h=e^{-A_0 h^2}.
\]
At each actual position \(y\) put the rest of \(m_y\) on a head there. By (CT8) the mass of a moving cluster at \(y\), as a fraction of \(m_y\), is bounded by
\[
                    C(1+h)^{2d} e^{-A_0 h^2+C\lambda h^{3\eta}} .
\]
Since \(3\eta<2\) and occupancy is bounded, one can take \(A_0\) large enough that the head fraction is at least \(1/2\) everywhere.

Use the auxiliary profiles and groups from (TJ8)–(TJ9), now with the label sets of TG §6.4. Explicitly, at size two use \(D_0\) on all auxiliary clusters with averaging within each location. At size three the sole type is the head \(o\), and for each size at least four take all moving types within label distance one, including the head additionally for size four. Let \(u_i\) be the normalized indicator vector of this type set. Use profile \(D_0 u_i(j)/\sqrt{w_{h_j}}\) at type \(j\), and \(D_0 u_i(o)\sqrt{m_y/h_y}\) at a head of mass \(h_y\). Each profile has squared mass \(D_0^2\sum_y m_y\). The groups over a coarsest original cell, and the same reciprocal-overlap corrections between neighboring labels, give the exact projection identities by additivity of \(m(C)\). The size-two to size-three correction at a head is \(\sqrt{m_y/h_y}\). None of these identities needs a uniform nearest-neighbor ratio for the spatial weights. Sizes in a common group differ by a bounded number of levels, so ratios of nonzero profile values in a group are at most \(C e^{C A_0 |i|}\). Group diameters remain bounded by (CT7) and anchored Lipschitz placement.

### 1.3. Completing the cubic cubature and jumps

Normalize the combined mass by \(Z=1+\sum_y m_y\). Each low slot has profile one. Use one auxiliary slot and six distinguished slots per high real mode, with the channels above. Their combined squared mass is one by (CT6). Specify the centered orthonormal conditional variables as in [TP §§2.4–2.5](triple-jumps.md), using the following precise conventions.

* Prescribe the target trigonometric tensor for three low slots. For two low slots and one high slot of size two use the target times that high slot's actual profile. For one low and two high slots use the target times the reciprocal-overlap correction on matched slots. These coefficients are uniformly bounded. The summed squared profiles at size two equal one after averaging over each location by (CT6).
* For every nonzero high-only target triple choose signs and an ordering \(a,b,a+b\) with \(|a+b|\ge|a|\ge|b|\), breaking ties once for each unordered triple of actual real mode indices. Such a choice follows from the signed frequency relation. At the distinguished cluster \(y=(a,b)\) use the corresponding orientation slots \(A,B,C\), respectively. Give their conditional third tensor the target divided by the normalized cluster mass, the product of the three actual profiles and the factorial multiplicity for repeated real indices, exactly as in (TJ18). The key denominator before the constant normalization factors is
\[
      \mu_y f_{a,A}(y) f_{b,B}(y) f_{a+b,C}(y)
         =\frac{1}{\sqrt{|Q_a||Q_b||Q_{a+b}|}}
                                      \sqrt{\frac{p_a p_b^2}{\mu_y}} .
\]
On the incidence cone the ratio under the square root is constant by (CT3). Consequently **all conditional third moments are uniformly bounded** despite the cubic exponent in the site masses. Take all unspecified moments zero.

The finite independent-cube polarization of TP now uses a uniformly bounded number of atoms and uniformly bounded real variables on each cluster. Integration against the combined profiles gives precisely all three global moments by the same matched-channel and factorial count. Take the site letters from the two quadratures per measured direction with sufficiently small fixed amplitude.

Set each measured channel projection to location averaging \(E_*\). For all other projections the row sums are bounded by the largest profile ratio on a group. By the preceding estimates each projection associated to frequency \(i\) has row sums at most
\[
                    C\exp(C_1\lambda |i|^2+C_2 A_0 |i|).
\]
Only boundedly many channels meet each row. In the scalar stochastic channel construction of TP §2.5 multiply the projections by a small common constant **times** \(\exp(-C_1\lambda |i|^2-C_2 A_0 |i|)\) before filling the diagonal deficit. All projections have nonnegative entries. The resulting scalar channel dominates each individual projection up to the reciprocal weight and a fixed constant. The location Metropolis walk only needs the positive location masses, not a lower bound on the neighbor transition probabilities. With the true energy \(Q(i)\), the relative correction in (TJ12) is bounded by
\[
                      C\sum_{i\ne0}
                         \exp(-s Q(i)+C_1\lambda |i|^2+C_2A_0|i|).
\]
It tends to zero as \(s\to\infty\). The stochastic, irreducible, commutation, positivity and three-branch conclusions now follow from (TJ3) and §2.5 there. The fixed bounded occupancy and the uniform finite number of atoms give the separated placement after a single rescaling. The total probability at each location is comparable to \(\mu_y\), so outside a box of radius \(C u^{1/3}\) it is less than \(e^{-u}\) for large \(C\). This proves the upper bound in (CT2), completing CU. \(\square\)

## 2. Both optima simultaneously for directed steps

**Theorem CD.** For every \(d\ge2\) one can attain (CT2) in the **minimum placement dimension \(d+1\)**, with an irreducible stationary directed family realizing the three-arm comparison on a whole sufficiently late ray for a weak strictly positive coordinate encoding. The dimension is minimal even for two branches at a single tick, by [TT](triple-jumps.md). This construction does not impose detailed balance. For \(d=1\), CU already gives the simultaneous optima with detailed balance.

The issue in reducing the dimension is to use only one additional spatial coordinate for the second frequency vector. We will index the layers by that vector in any radial enumeration. Each of the three signed frequencies changes freely by a bounded jump within a fixed layer. The normalized weights of a frequency in different layers may now change as it is shifted. Directed transitions allow this by reading an auxiliary centered variable at the destination.

### 2.1. Three invertible coordinate systems

Choose an integral \(d\times d\) matrix \(T\) such that \(T\) and \(I+T\) are both unimodular. For dimensions two and three take companion matrices of \(x^2+x+1\) and \(x^3-x+1\) respectively. Their constant terms and values at \(-1\) have absolute value one. Take direct sums for all \(d\ge2\).

Use spatial sites \(y=(v,m)\in\mathbb Z^d\times\mathbb Z\). Choose a bijection \(m\mapsto l_m\in\mathbb Z^d\) by ordering both sets by radius with any tie rule, with \(l_0=0\). Put \(R_m=|m|^{1/d}\); then \(|l_m|\asymp R_m\) by lattice counting. Use Euclidean norms unless sup norm is specified. The three frequencies at \(y\) are
\[
             a=v,\qquad b=T v+l_m,\qquad c=(I+T)v+l_m=a+b .
                                                                    \tag{CT9}
\]
Within a fixed layer each frequency is a bijective affine lattice coordinate. A unit change of any one costs bounded spatial displacement. Conversely every ordered signed pair \(a,b\) is realized somewhere with \(c=a+b\).

Put \(L(y)=\min(|a|,|b|,|c|)\). For constants \(A,B\) sufficiently large depending only on the chosen enumeration and matrix, let
\[
             H(y)=R_m^3+(\,|v|-A R_m\,)_+^3,\qquad
             \mu_y=C_\lambda e^{-\lambda H(y)} .                  \tag{CT10}
\]
This is a probability comparable in log scale to cubic decay in \(|v|+R_m\). Take \(A\) large enough that \((|v|-A R_m)_+\le C |n|\) whenever \(n\) is any one of \(a,b,c\), by invertibility in (CT9). Take \(B\) large enough that \(R_m\le B |b|\) whenever \(|a|\le|b|\le|c|\), since \(l_m=b-Ta\). Then \(R_m\le B |c|\) there as well.

At the primary cluster of \(y\), for each nonzero frequency \(n\) among the three, give each of its two real quadratures a slot in the corresponding channel. The real index uses the usual representative of \(\{n,-n\}\), but each slot retains its signed orientation. Its profile is
\[
       \alpha_{n,r}(y)
          =\frac{\gamma}{\sqrt{\mu_y}}\,
               \exp\left[-\tfrac{\lambda}{2}(R_m^3-B^3|n|^3)_+
                                 -\delta L(y)^3\right] .          \tag{CT11}
\]
The primary cluster has unnormalized mass \(\mu_y\). Use fixed \(\lambda>0\), then sufficiently small \(\delta>0\), then sufficiently small \(\gamma>0\).

The profiles have three properties.

1. The total squared mass of the primary slots of any one real index is at most \(C\gamma^2\), uniformly. Indeed, fixing the channel, signed \(n\) and layer fixes \(v\). The other two frequencies are invertible affine functions of \(l_m\) with uniformly fixed invertible linear parts. For \(a=n\) these parts are both identity. For \(b=n\) or \(c=n\) this follows from \(c=a+b\) and solving for \(a\) with \(T^{-1}\) or \((I+T)^{-1}\). Thus the contributions from the two other frequencies in the bound
\[
           e^{-2\delta L(y)^3}\le
                  e^{-2\delta|a|^3}+e^{-2\delta|b|^3}
                                                +e^{-2\delta|c|^3}
\]
have uniformly bounded sum over layers. For the term from \(n\), the first exponential in (CT11) after squaring has layer sum \(O((1+|n|)^d)\), by splitting at \(R_m=2B|n|\). This is absorbed by \(e^{-2\delta |n|^3}\).
2. For a fixed channel and neighboring signed frequencies \(n,n'\) in a common layer, both the profile ratio and mass ratio in either direction are at most \(e^{C(1+|n|)^2}\), where neighbors may differ by any fixed bounded amount. Indeed the spatial displacement is bounded, the term \((|v|-A R_m)_+\) and \(L(y)\) are Lipschitz in \(v\) and bounded by \(C|n|\) there, and the truncated cubic in \(n\) has this same variation bound. Also \(\alpha_{n,r}(y)\le C e^{C |n|^3}\) at every occurrence by cancellation of the two \(R_m^3\) terms.
3. On \(|a|\le|b|\le|c|\) with all three nonzero, the product of the profiles times the primary mass is bounded below uniformly. Indeed it is
\[
     C_\lambda^{-1/2}\gamma^3
      \exp\left[\tfrac{\lambda}{2}\left(
                \min(R_m^3,B^3|a|^3)+(|a|-A R_m)_+^3\right)
                                    -3\delta |a|^3\right].
\]
The parenthesis is bounded below by \(c_A |a|^3\) by the two cases \(A R_m\ge |a|/2\) and its complement. Choose \(3\delta<c_A\lambda/2\).

### 2.2. The auxiliary copy at anisotropic cubic weights

Use the same quotient label graph as in [TG](triple-jumps.md). A low label now means sup norm one. For every higher label \(n\) take moving types of height \(h=\|n\|_\infty-1\), with aligned dyadic cells of side \(2^{\lfloor\log_2 h\rfloor}\). Use the interpolated centers of S §3 on \(\mathbb Z^{d+1}\). For a center \(z=(v,m)\), replace the old seed by
\[
 f(z,h)=\left(\left(1-\frac{D h}{|v|}\right)_+v,\
                           \operatorname{sgn}(m)(|m|-D h)_+\right), \tag{CT12}
\]
with zero first part for \(v=0\). This is Lipschitz, stays within \(O_D(h)\) of each cell point, and satisfies the same anchored placement hypotheses as in §1.2, with graph exponent \(d<d+1\). Let \(F\) be the integer placement. Its displacement from this seed is at most \(C_d h\) independently of the large constant \(D\). Consequently for every cell point \(y=(v_y,m_y)\),
\[
                               H(F)\le H(y)+C_D h^3 .            \tag{CT13}
\]
In detail, \(|m_F|\le |m_y|\) unless \(|m_F|\le C_d' h\), with \(C_d'\) independent of \(D\). Thus \(R_{m_F}^3\le R_{m_y}^3+C h^{3/d}\). Moreover
\(
 |R_{m_F}-R_{m_y}|\le((D+C_d')h)^{1/d}.
\)
Either \(|v_F|\le C_d' h\), or \(|v_F|\le |v_y|-(D-C_d')h\). In the latter case take \(D-C_d'\ge A(D+C_d')^{1/d}\), possible since \(d\ge2\). This makes the positive part in (CT10) no larger at \(F\). In the former case its cube is \(O(h^3)\). This proves (CT13).

Give cluster \((n,C)\) unnormalized mass
\[
                 w_h\mu(C),\qquad w_h=\exp(-D_0 h^3).
\]
Take \(D_0\) so large that at any actual location \(y\) all the moving clusters together have mass at most \(\mu_y/2\), by (CT13), bounded occupancy and polynomial cell sizes. Fill the remainder to \(\mu_y\) by an auxiliary head at \(y\). The primary cluster remains separate with mass \(\mu_y\), so total location probability after normalization is exactly \(\mu_y\), and total unnormalized mass is two. Write \(m_z\) for the unnormalized mass of a cluster \(z\).

Let \(P_i\) denote the unnormalized squared mass of the primary slots of a real index \(i\), at most \(1/2\) by choosing \(\gamma\) small. For a low index put one additional slot at **every cluster** with constant amplitude
\[
                         d_i=\sqrt{1-P_i/2}.
\]
For a high index put an auxiliary slot on its own moving type, with amplitude \(\sqrt{(2-P_i)/w_h}\), constant across cells of that type. Thus each index has total normalized squared mass one. The ratios of auxiliary amplitudes on adjacent high labels are bounded by \(e^{C(1+|n|)^2}\), since consecutive cubic exponents differ quadratically.

We record a routing fact. From each slot of real index \(i\), for every positive-frequency index \(j\) with \(T_{pji}\ne0\) for some measured mode \(p\), choose a probability distribution on nearby destination slots of index \(j\). With \(\alpha,\alpha'\) denoting the current and destination amplitudes, \(z,z'\) the corresponding clusters, and \(r_{zz'}\) the chosen probability, we have
\[
    r_{zz'}\frac{\alpha}{\alpha'}\max(1,m_z/m_{z'})
                              \le e^{C(1+|n_i|)^2}.              \tag{CT14}
\]
The destinations have uniformly bounded distances, hence bounded incoming and outgoing incidences.

* From a primary slot use its own channel on the same layer, choosing the orientation of \(j\) with bounded difference from the current signed orientation. Property 2 proves (CT14).
* From an auxiliary high slot to another high index, choose each intersecting original cell \(C'\) of the target type with probability \(\mu(C\cap C')/\mu(C)\). Multiplication by \(m_z/m_{z'}\) costs at most \(w_h/w_{h'}\). The bound follows as above, and the distance bound is precisely the adjacency property of the anchored placement.
* From an auxiliary high slot to a low index take its low slot in the same cluster. Here the high label must have sup norm two. From a low slot of constant amplitude to a low index use the same cluster. From that low slot to a high index take the type of sup norm two with original singleton cell at the current actual location \(y\). It has mass \(w_1\mu_y\), while the current mass is at most \(\mu_y\). Its position is a bounded distance away by the height-one displacement bound.

In the first item, primary refers to a slot of (CT11), including those of low frequency. A constant low slot is always treated by the last item, even at a primary cluster.

### 2.3. Conditional variables and directed transmission

At each cluster \(z\) take a centered orthonormal real vector with coordinates as follows.

* \(X_l\) for each active slot \(l\), with index \(i(l)\) and amplitude \(\alpha_l\).
* \(H_p\) for each low mode \(p\).
* \(R_{p,l}\) for each low mode and each active slot.

Write \(l_p\) for the constant-amplitude low slot of \(p\), and define
\[
                  U1=1,\qquad U\phi_i=\sum_{l:i(l)=i}\alpha_l X_l,
                    \qquad Y_p=X_{l_p}/d_p+H_p .                \tag{CT15}
\]
Thus \(U\) is isometric by the profile normalizations. The actual site readouts will be weak probability combinations of \(Y_p\), **not** the propagated functions \(U\phi_p\). These play different roles at a positive initial wait.

Prescribe the conditional symmetric third tensor of the coordinates as follows.

1. Each nonzero triple of real mode indices has a signed frequency relation \(a+b=c\), ordered with \(|a|\le |b|\le |c|\). Fix one orientation and ordering including tie rules. Use the primary cluster of its unique location (CT9). Only on the three corresponding slots assign the desired torus triple divided by
\[
               (m_z/2)\,\alpha_a\alpha_b\alpha_c\,b_{ijk},
\]
where \(b_{ijk}\) is the product of factorials of equal real-index multiplicities. The \(\alpha\)'s here refer to the actual three selected slots. This is uniformly bounded by property 3. As in (TJ18) the expansion gives the exact global triple. No third moment involving a constant-amplitude low slot is prescribed in this rule.
2. Set \(\mathbb E[R_{p,l}H_q X_{l'}]=\mathbf1_{\{p=q,\ l=l'\}}\). Take every other unspecified third entry zero, up to permutation of indices.

All coefficients and slot counts are uniformly bounded. The polarization construction of [TP §2.4](triple-jumps.md) gives a uniform bound on both the coordinate values and the number of conditional atoms. For any positive index \(j\), the conditional coefficients of \(Y_p U\phi_j\) against \(1,X_l,H_q,R_{q,l}\) are respectively
\[
             \mathbf1_{\{p=j\}},\qquad
             0,\qquad 0,\qquad
                 \mathbf1_{\{p=q,\ i(l)=j\}}\alpha_l .            \tag{CT16}
\]
This uses the constant low slot in (CT15) for the mean and rule 2 for the last identity.

For an arbitrary site input \(G\) let \(\bar G\) denote the conditional mean, and write \(G_{X_l},G_{H_p},G_{R_{p,l}}\) for the corresponding conditional coefficients. For each current slot \(l\) of index \(i\), define a linear functional on these coefficients by
\[
\begin{split}
 \mathcal L_l G={}&G_{X_l}(z)
       +\sum_{p:i=p}\left(\alpha_l-\frac{\mathbf1_{\{l=l_p\}}}{d_p}\right)
                                                    G_{H_p}(z)\\
       &+\sum_{p,\ j\ne0}T_{pji}
                 \sum_{l'} r(l,j;l')\frac{\alpha_l}{\alpha_{l'}}
                                   G_{R_{p,l'}}(z(l')) ,
\end{split}                                                       \tag{CT17}
\]
where \(p\) runs over the low modes, terms with zero torus coefficient are omitted, and the inner sum is the routing probability of §2.2 to slots \(l'\) of index \(j\). The number of terms is uniformly bounded. The sum over \(p:i=p\) is empty unless the current label is low. Put
\[
             (P_s G)(z,\cdot)=(B_0\bar G)(z)
                        +\sum_l e^{-sQ(i(l))} X_l\,\mathcal L_l G. \tag{CT18}
\]
Here \(Q(i)\) is the true mode energy and \(B_0\) will be a scalar Markov transition on the clusters.

For \(G=U\phi_j\) the last two terms of (CT17) vanish, giving the exact heat action. For \(G=Y_p\), the first two give \(\alpha_l\mathbf1_{\{i=p\}}\) and the third vanishes. For \(G=Y_p U\phi_j,\ j\ne0\), the first two vanish and (CT16) gives \(\alpha_l T_{pji}\) from the last term. The mean channel supplies the constant term. Thus
\[
             P_s U=UK_s,\qquad P_s M_{Y_p} U=U K_s M_{\phi_p} .
\]
All three-arm comparisons follow. Moreover the \(P_s\) commute: applying one step leaves only the scalar and the \(X\) coordinates. On the latter (CT17) then takes only the individual \(X_l\)-coefficient. Composition gives \(B_0^2\) in the scalar channel and the common factor \(e^{-(s+t)Q(i(l))}\) multiplying each original \(\mathcal L_l G\) in the other channels.

Take the cluster graph of all routing edges in either orientation plus all pairs at equal and nearest-neighbor locations. It has bounded degree and bounded jumps. On each nonloop edge use scalar transition
\[
                         \eta\min(1,m_{z'}/m_z)
\]
with fixed \(\eta>0\) small enough for the diagonal remainder to be at least \(1/2\). This \(B_0\) is irreducible and reversible in cluster masses. The actual transition on the split sites has the destination conditional mass as a common factor. After its removal the absolute correction divided by the scalar entry on every used edge is at most
\[
                       C\sum_{n\ne0} e^{-sQ(n)+C(1+|n|)^2}.
\]
Indeed (CT14) pays for the small scalar probability in the forward direction, the low amplitudes in (CT17) are uniformly bounded, and the conditional variables are uniformly bounded. The sum tends to zero on a sufficiently late ray. All transitions are then nonnegative, preserving every scalar edge. Row stochasticity follows from the conditional centering. Stationarity follows by taking the destination-independent mean over the current conditional variables in (CT18), since the nonconstant terms have zero such mean. Take the weak probability encoding so the actual site letters are strictly positive.

Finally there are uniformly boundedly many atoms at each lattice location. The total probability there is \(\mu_y\) of (CT10), with
\[
                    H(y)\asymp |v|^3+|m|^{3/d}.
\]
Outside \(|v|\le C u^{1/3}\), \(|m|\le C u^{d/3}\), the mass is less than \(e^{-u}\) for large \(C\), by summing the product exponential bound. This box contains \(O(u^{2d/3})\) lattice locations. Rescale after bounded splitting for any prescribed positive separation. The lower bound CT proves equality of exponents. This proves CD. \(\square\)

## 3. Sharp count at a single clock in optimal placement dimension

**Theorem CS.** At any one positive heat tick, a stationary directed **two-arm** realization of the generating quadratures in placement dimension at most \(d+1\) has uniformly bounded Fourier support on every site evaluation row. In fact if those sizes are unbounded, the uniform jump balls have at least order \(R^{d+2}\) growth. Thus for three arms the sharp bound (CT1) already holds in dimension \(d+1\) at one tick. Together with CU and CD it is attained there at every sufficiently late individual tick. The same lower bound applies to the single-scalar backgrounds of [G2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md).

In the circle case the support claim is short. On the rows, the diagonal operators \(K^a\) and the closed walks of [TT](triple-jumps.md) give the scalar functions
\[
                    \exp(-a t Q(j)+2t B(j,v)),\qquad
                    0\le a<m,\quad |v|\le m^2,                   \tag{CT19}
\]
up to a common nonvanishing diagonal factor, at cost \(O(m)\) jumps. Here \(B\) polarizes \(Q\). There are order \(m^3\) such functions, with distinct quadratic-linear exponent pairs. The elementary Rolle argument of TL bounds the number of zeros of a nonzero linear combination on the line, in terms of \(m\) alone. An arbitrary large row support would force growth of order at least \(m^3\).

In higher dimension one cannot simply select radial sublists from arbitrarily large finite supports. Many frequencies may lie on the **same** ellipsoid. The next two steps handle such degeneracies. They use only finitely many labels in each rank test.

### 3.1. Two independent exponential coordinates must survive

We first give a uniform one-variable zero bound. Write \(C>0\) for a positive definite real symmetric \(d\times d\) matrix. In the positive real domain consider the graph
\[
    z_0=\exp[-(\log z)^\top C(\log z)],\qquad z=(z_1,\ldots,z_d).
                                                                    \tag{CT20}
\]
Fix a degree bound \(D\). For every \(j=0,2,\ldots,d\) impose one nonzero real polynomial relation \(P_j(z_1,z_j)=0\) of degree at most \(D\). The number of **distinct values of \(z_1\)** on the resulting real graph is bounded by a constant depending only on \(D,d\).

**Proof.** Put \(t=z_1\). Purely \(t\)-dependent constraints are immediate. Otherwise discard the zeros of the contents and leading coefficients, and take square-free parts as polynomials over \(\mathbb R(t)\). Discard also zeros and poles of the resulting coefficients and discriminants, and zeros of the constant terms after removing factors \(z_j\), using only nonzero polynomials for these exclusions. All these excluded values are uniformly bounded in number. For example the Euclidean algorithm for the square-free part takes a bounded number of rational arithmetic operations on coefficients of bounded degrees. On the remaining intervals the positive real roots are simple analytic branches, with uniformly boundedly many simultaneous choices.

On a choice of branches \(z_j(t)\), including \(z_1=t\), consider
\[
                F(t)=\log z_0(t)+\sum_{i,j=1}^d C_{ij}
                                     \log z_i(t)\log z_j(t).
\]
The derivative is linear in the logarithms with algebraic coefficients. Those coefficients, and all others below, are rational expressions in \(t\) and the roots of bounded complexity, since each derivative of a root is given by implicit differentiation. Every nonzero such algebraic function has uniformly boundedly many zeros away from its poles. To verify this, clear denominators and use the finite-dimensional algebra over \(\mathbb R(t)\) obtained by adjoining the separate root variables modulo their monic equations. Its dimension is bounded by the product of their degrees. The multiplication matrix of a polynomial expression in these variables has rational entries of bounded degrees by monic reduction. Its characteristic polynomial annihilates the expression on every branch. Remove the largest common power of its characteristic variable; on a branch where the function is not identically zero, the reduced equation still holds by analytic continuation. Its nonzero constant coefficient bounds the possible zeros after clearing poles. This argument works also when the algebra is not a field.

To bound zeros of a nonzero expression linear in the logarithms, choose a nonzero logarithmic coefficient, divide by it away from its boundedly many zeros and poles, and differentiate. This removes that logarithm since its derivative is algebraic. Repeat at most \(d\) times and apply Rolle's theorem on each resulting interval. If a derivative vanishes identically then the preceding quotient is constant there, and one handles the zero or nonzero constant directly at the previous step. This proves a uniform bound on the zeros of \(F\) unless it is identically zero on an interval.

An identity is impossible. Analytically continue the algebraic root germs along a complex loop based at a regular positive point, winding once about \(t=0\) and avoiding all finitely many singularities, zeros and poles of the branches. A positive power of the loop returns all roots to their starting germs by finiteness of monodromy. The logarithms have changed by \(2\pi i m_j\) with integer \(m_j\), and \(m_1\ne0\) since \(z_1=t\). Repeating the powered loop \(k\) times would preserve the zero identity. But its value at the base point is now a polynomial in \(k\) of quadratic coefficient \(-4\pi^2 m^\top C m\ne0\), where \(m=(m_1,\ldots,m_d)\). This contradiction proves the zero bound. \(\square\)

### 3.2. An orbit count by a valuation

Assume some site rows have arbitrarily large Fourier supports. Select finite subsets \(S_j\) of individual row supports with sizes tending to infinity. Write
\[
          X_i(p)=\exp(2t B(p,e_i)),\qquad Z(p)=\exp(-tQ(p)).
\]
The map \(X\) is injective. After selecting a subsequence and thinning each set, we may suppose the first coordinate \(X_1(p)\) alone takes distinct values on \(S_j\), since at least one coordinate has unboundedly many values. It is understood that the coordinates have been reordered. If \(G\) is the matrix of \(Q\) then these coordinates satisfy (CT20) with \(C=G^{-1}/(4t)\).

For clarity, form a field of real-valued functions of \((j,p)\), \(p\in S_j\), modulo an ultrafilter containing the complements of all sets with a uniformly bounded number of points per \(j\). Such complements have the finite intersection property. The quotient is a field since functions nonzero on an ultrafilter set can be inverted there. Let \(K\) be its coefficient subfield consisting of classes depending only on \(j\). In this paragraph \(K\) denotes a field, not a heat operator. The classes \(X_1,\ldots,X_d,Z\) have transcendence degree at least two over \(K\). Indeed \(X_1\) is transcendental by the distinct-value selection. If all the other classes were algebraic over \(K(X_1)\), clear the finitely many denominators and choose real representatives of their coefficients. On a common ultrafilter set this gives the relations in §3.1 with a fixed degree bound, with each specialized polynomial nonzero after restricting to an ultrafilter set of rows. The uniform zero bound contradicts the choice of ultrafilter.

Choose a maximal algebraically independent subset of the \(X_i\), of size \(k\ge1\), and reorder it first. If \(k=1\), also use \(Z\), which is then algebraically independent of \(X_1\). For \(k\ge2\) we will use only the \(X_i\). On the rational function field of the selected variables use the monomial valuation with independent lexicographic unit values, trivial on \(K\). Extend it to the field obtained by adjoining the remaining \(X_i\). Their values are rational combinations of the independent values of \(X_1,\ldots,X_k\), since each is algebraic over that subfield and a vanishing polynomial has at least two terms of equal least value.

Here is a short justification of the extension step. A local valuation ring in a subfield is dominated by a maximal local subring of the larger field, by taking unions of chains of dominating local rings. Write \(A\) for that maximal ring and \(\mathfrak m\) for its maximal ideal. If \(x\notin A\) then \(\mathfrak m A[x]=A[x]\), since otherwise localization at a maximal ideal over it gives a strictly larger dominating ring. An equation \(1=\sum_{j=0}^r a_j x^j,\ a_j\in\mathfrak m\), gives a monic equation for \(x^{-1}\) after dividing by \(x^r(1-a_0)\). Thus \(x^{-1}\) is integral over \(A\); the finite module \(A[x^{-1}]\) has proper \(\mathfrak m\)-extension by Nakayama's lemma, so maximality puts \(x^{-1}\) in \(A\). This proves the valuation property. Domination makes the restriction to the initial field the original valuation ring.

Put
\[
              \mathcal L=\{v\in\mathbb Z^d:
                                      \operatorname{val}(X^v)=0\}.
\]
Its rank is \(d-k\) by the preceding independence and rationality. Fix an integral basis and let \(D_m\subset\mathcal L\) be its coefficient box \(0,\ldots,m-1\) in each coordinate. In particular \(\|v\|\le C m\) on \(D_m\), with the constant now fixed independently of \(m\). Consider the following monomials:
\[
      Z^a X^{b+v},\qquad
       b\in\{0,\ldots,m^2-1\}^k\times\{0\}^{d-k},\
       v\in D_m,\quad
       \begin{cases}0\le a<m & k=1,\\ a=0 & k\ge2.\end{cases}    \tag{CT21}
\]
There are \(m^{d+k}\) of them when \(k\ge2\) and \(m^{d+2}\) when \(k=1\).

For each fixed \(m\), these monomials restricted to the translated frequency sets \(S_j+D_m\) must be linearly independent for at least one \(j\). Otherwise choose a nontrivial relation on each such set. Its real coefficients as functions of \(j\) give a nontrivial relation over \(K\), since some one of the finitely many entries is nonzero on an ultrafilter set of rows. For every \(u\in D_m\), translation \(p\mapsto p+u\) changes \(X^v\) by the factor \(e^{2t B(u,v)}\), and \(Z\) by \(e^{-t Q(u)}X^{-u}\). The latter multiplier has valuation zero by the definition of \(\mathcal L\). Thus the pair \((a,b)\) giving the least valuation among the nonzero coefficient groups is unique and the same for all \(u\). Divide each translated relation by its common factor for that pair and pass to the residue field. For every \(u\in D_m\) this gives
\[
             \sum_{v\in D_m} c_{a,b,v}\,
                           \operatorname{res}(X^v)e^{2tB(u,v)}=0.
\]
The matrix indexed by \(u,v\) is invertible by the Gaussian Gram argument of TT, also over the residue field since the coefficient field embeds there. The residues \( \operatorname{res}(X^v)\) are nonzero. This contradicts the selection of the pair.

For this row apply a generic real linear combination of open shift paths to make the input nonzero at every point of \(S_j+D_m\). Indeed each tested value is nonzero for at least one path translating a corresponding input coefficient; avoid finitely many proper linear subspaces. This takes \(O(m)\) jumps. Next apply the closed paths of (CT19) in \(d\) dimensions with increment sums from (CT21), and the additional blank powers. They take \(O(m)\) jumps by [TT (TJ14)](triple-jumps.md). The common heat factor does not affect independence. The resulting ball span has dimension at least \(m^{d+2}\). This proves the growth assertion and the support bound in dimension \(d+1\). No passage to an ultrafilter is needed in the resulting individual rank tests. The field argument merely finds a lattice of translations of fixed rank and fixed constants.

With uniformly finite support, the triad count in CT now applies at the single tick. For the scalar G2 case use the half-heat-smoothed rows and the fixed-length weighted shifts as in [TT §5](triple-jumps.md). The smoothed rows have exactly the same Fourier supports. Pure characters of radius \(R\) cost at most \(e^{C R^3}\) in sup norm on sites: each weighted shift has a fixed finite list expansion, and undoing the path and terminal half-heat factors costs \(e^{C R^3}\). Thus the same counting proof applies to the scalar case. \(\square\)

## 4. All positive rays and fixed strictly positive letters

**Theorem CA.** The simultaneous directed upper bound CD holds for any prescribed \(t_0>0\) and every strictly positive finite trigonometric probability alphabet, with a single irreducible commuting stationary family on the ray \(s\ge t_0\). Thus for generating quadratures and the scalar G2 experiments the joint optimal exponents in dimension \(d+1\) at every fixed ordinary tick are
\[
             n_{\min}=d+1,\qquad
                    N_\pi(e^{-u})\asymp u^{2d/3}
                      \quad\text{at this minimum dimension}.      \tag{CT22}
\]
Here the lower count at a single time uses CS in the minimum placement dimension. At an infinite set of times CT has no such dimension qualification.

The purpose of the modification is to keep essentially the entire positive heat kernel in a finite low block, while treating the other frequencies by bounded jumps. We use the graded sign construction of [TU §9.2](triple-jumps.md) for conditional triples. We detail the coupling modifications because the moments of the received slot and the variables used for transmission have different roles.

### 4.1. Coordinates, weights and slots

For dimension one use (CT9) with \(T=1\) and \(l_m=m\). The third coordinate is \(2v+m\). To avoid its parity obstruction in a layer, for **all** \(d\) we can instead use the following simpler version of (CT9), dispensing with unimodularity. Take \(T=I\), so the frequencies in the three channels are
\[
                            v,\quad v+l_m,\quad 2v+l_m .
\]
In the third channel include a slot for each shift by \(r\in\{0,1\}^d\) of \(2v+l_m\). A prescribed signed label occurs at a unique \(v,r\) there. For any two nearby signed labels in that same layer their spatial positions are a bounded distance apart. Only the unshifted triple will be used for the assigned high tensor. In (CT11) continue to use \(L(y)\) from the unshifted three labels. For the additional slots it differs by at most \(\sqrt d\) from the corresponding shifted minimum. All upper and variation bounds in §2.1 persist with constants. For a fixed shifted third label and each shift, solving for \(a,b\) as functions of \(l_m\) gives affine linear parts \(-I/2,I/2\), so the same summability estimate holds on the admissible parity classes. We use this modified choice also for \(d\ge2\).

For \(d=1\) the seed proof (CT12) needs one adjustment. Replace \(D\) in the \(v\) component of (CT12) by an independently larger \(D'\). First choose \(D\) to force inward motion in \(m\), and then choose \(D'\) with \(D'-C_d'\ge A(D+C_d')^{1/d}\). The anchor and initial center displacement constants are independent of both choices. This supplies (CT13) also in dimension one.

Let \(k\) be a large integer to be fixed last. Block number is \(J(i)=\lceil\|i\|_\infty/k\rceil\). Take all block-one real modes as low slots, writing \(p\) for a low mode. Choose \(k\) so the prescribed letters involve only frequencies of actual sup norm at most \(k/2\). A smaller fixed \(t_0\) may require larger \(k\). Use (CT10) with \(\lambda=c/k\), then \(\delta=c'/k\), where \(c>0\) is sufficiently small depending on \(t_0\), and \(c'>0\) is sufficiently small relative to \(c\) for property 3 of §2.1. These constants are fixed independently of \(k\).

At each location use primary mass \(\rho_0\mu_y\) with a small constant \(\rho_0>0\), and total location mass \(\mu_y\). Use primary slots only for modes in blocks two and above. Use (CT11) with \(\sqrt{\rho_0\mu_y}\) in place of \(\sqrt{\mu_y}\), and \(\gamma=k^{-C_d}\) with a sufficiently large fixed exponent. Then the total squared mass \(P_i\) of these slots for any high real mode \(i\) tends to zero uniformly as \(k\to\infty\). For detail, the translated lattice cubic sums in property 1 of §2.1 are \(O(1+k^{d/3})\), including the half-lattice variants. For the term from the fixed label, the sum before multiplying by \(e^{-2\delta|i|^3}\) is \(O((1+|i|)^d+k^{d/3})\) by splitting at \(2B|i|\). Thus a sufficiently large fixed negative power of \(k\) suffices.

For every nonzero all-high triple place its conditional tensor exclusively on the selected primary slots as in §2.3, now using the actual normalized primary mass. Its magnitude is at most polynomial in \(k\), uniformly in all high frequencies, by property 3 of §2.1 and the polynomial normalization losses. The latter follow from \(C_\lambda^{-1}=O(1+k^{2d/3})\) by (CT10). No low slot is involved in this prescription.

### 4.2. The common low block and the additional auxiliary slots

Low modes have a single slot of amplitude one at every cluster. For each higher real index \(i\) write \(D_i=\sqrt{1-P_i}\). Its auxiliary profile will be \(D_i g_i\), where the following \(g_i\)'s have squared norm one.

Use the block graph of TU §9 with core all labels through block three, so a moving type \(j\) has height \(h=J(j)-3\). Use the seed (CT12) and (CT13) with this height. This change of height convention does not affect their constants. The number of types at height \(h\) is \(O_d(k^d(1+h)^{d-1})\). Give each moving cluster of type \(j\) mass
\[
                      w_h\mu(C),\qquad
             w_h=\kappa_0 k^{-d}\exp(-D_0 h^3) .
\]
At a fixed actual location and a fixed type only boundedly many cells occur, by displacement relative to their sides. Equation (CT13) and the polynomial type count show that the ratio of total moving mass to location mass is uniformly as small as desired by taking \(D_0\) large and then \(\kappa_0\) small, independently of \(k\). Fill the rest to \(\mu_y\), after accounting for primary and moving clusters, by one head at \(y\). Its mass \(h_y\) can thus be made a fraction as close to one as desired of the location mass.

For block two use \(g_i=1\) on **all** clusters, including primary clusters. For block three use the heads with profile \(\sqrt{\mu_y/h_y}\). At block \(J\ge4\) use the type vector
\[
       w_i^{\rm type}=\cos\beta_i\,e_o+\sin\beta_i\,\xi_i,\qquad
                  \beta_i=\tfrac\pi2\min(1,(J-3)/L_0),
\]
where \(e_o\) is the head indicator and \(\xi_i\) is the unit normalized indicator of the moving labels within block distance \(L_0\) of \(i\). At a head multiply its type coordinate by \(\sqrt{\mu_y/h_y}\), at a moving type of height \(h\) multiply its type coordinate by \(1/\sqrt{w_h}\). This gives \(g_i\). By summation of the cell weights these vectors have norm one. Two such auxiliary profiles at neighboring labels have overlap arbitrarily close to one for large fixed \(L_0\), uniformly in \(k\), by the annulus count in TU §9.1. This includes the block-three to four transition. For blocks two and three it follows by the head mass choice. At any cluster there are \(O_{d,L_0}(k^d)\) active slots.

For the conditional orthonormal variables \(X_l\) prescribe the all-high tensor already specified, and the following entries involving low slots.

* For three low slots use the exact target triple.
* For two low slots and a block-two mode \(i\), use the target divided by \(D_i\) on the auxiliary slot, and zero on primary slots.
* For a low mode \(p\) and two high indices \(i,j\) with nonzero triple, use the target divided by \(D_iD_j\langle g_i,g_j\rangle\) on their auxiliary slots when both are active. On primary or unmatched slots use zero.

All other entries are zero, with symmetry understood. These choices reproduce the global triples exactly. In particular for low output \(i\) and input \(j\) of block two, the sum of profile-weighted conditional tensor entries with \(p\) is the constant \(T_{pji}\) at **every** cluster. All nonzero corrections to coefficients involving low slots differ from the desired factors one by arbitrarily little, uniformly for large \(k\).

Use the proof of (TJ20), with ordinary common cubature coordinates for low and auxiliary slots. For primary slots use independent fair signs in the preliminary moment model, independent also of the common cubature. They have zero mixed moments with a low slot and the other slots, as required. Thus the residual entries with any small slot of size at most \(k/2\) have the same small row-sum bound as in TU §9.2. On the larger slots the desired entries have at most polynomial growth in \(k\). The rare-sign conditional covariance and polarization construction there gives a uniform polynomial bound in \(k\) for all variables and
\[
          |X_p-\phi_p(x)|\le C_d\varepsilon(1+\|p\|_\infty)^{d+2}
                       \quad(\|p\|_\infty\le k/2) .              \tag{CT23}
\]
Here \(\varepsilon>0\) can be fixed first, then the overlap tolerance, head fraction and \(L_0\), and finally \(k\). The preliminary signs for the primary slots need only preserve orthonormality and the stated mixed moments. Their other third moments are supplied by the independent correction. All clusters still admit a uniformly bounded finite number of atoms for each fixed \(k\).

### 4.3. Routing estimates with a prescribed lower heat time

We need (CT14) only for a current high slot \(l\) of real index \(i\), and only those positive indices \(j\) having a nonzero torus triple with \(i\) and some low \(p\). In particular the labels can be oriented to differ by at most \(k\) in sup norm. For any prescribed \(\sigma>0\), by taking the constant \(c\) in \(\lambda=c/k\) sufficiently small and then \(k\) sufficiently large we may require
\[
              r(l,j;l')\frac{\alpha_l}{\alpha_{l'}}
                   \max(1,m_z/m_{z(l')})\le e^{\sigma |i|^2}.     \tag{CT24}
\]
In this section \(m_z\) denotes the actual cluster probability. The verification is as follows.

* For primary to primary keep the layer and use the same channel, with the matching orientation and appropriate parity slot for channel three. The variation of \(H\) in (CT10), of \(L^3\), and of the truncated cubic in (CT11) over this move is at most \(C k |i|^2\) since \(|i|>k\) and the displacement is \(O(k)\). Thus the log ratios cost \(O(c|i|^2)\). For primary to low use the same cluster. In this case \(|i|\le 2\sqrt d\,k\), and cancellation of the leading layer cubic in (CT11) bounds the log amplitude above by \(C c |i|^2+O(\log k)\). These constants in front of \(c\) depend on the coordinate maps and dimension, not on the auxiliary profile parameters.
* For auxiliary to low or block two use a local slot in the same cluster. The outgoing high block then has bounded block number and bounded-height amplitudes at most polynomial in \(k\). For an incoming block two to block three use the head at the current location. More generally when the desired target profile includes the head use the local head. Its type weight is bounded below at fixed \(L_0\) whenever present, and all involved block numbers are bounded.
* If the target has no head, its own moving type is active. From a moving cluster of current type \(u\) choose the target's cells by the intersection probabilities in §2.2. The heights differ by at most \(L_0+1\), so the logarithms of the mass ratio after routing and of the amplitude ratio are bounded above by
\[
                         C_{L_0}\big(1+J(i)^2+\log k\big).
\]
This uses the ratio of consecutive cubic weight factors over bounded height differences and the lower bound \(c_{L_0} k^{-d/2}\) on positive moving type coordinates. The spatial distances are bounded along the label path through \(i\) as in TU. If the starting slot is at a head, the target height is bounded and use its cell containing the **original** point of that head. Its mass is at least the target type weight times the location mass. This also gives the displayed bound. Since \(J(i)\le 1+|i|/k\), all these costs are absorbed in (CT24).

Apart from self transitions and routes to the head at the same actual location, the number of routed edges incident to any cluster is at most polynomial in \(k\) with the fixed profile parameters. For moving types the groups have boundedly many original cells per nearby type and polynomially many types, also in the reverse count by the bounded range of block numbers and the label-distance restriction. A move out of a head to another location concerns only bounded heights. At a primary cluster the additional layer moves have \(O(k)\) displacement within a fixed layer. The excluded local routes to heads are handled by conditional averaging, so this argument does not need a polynomial bound on the total occupancy in the anchored placement.

### 4.4. The stochastic step

Enlarge each cluster by independent fair signs \(H_p\), one per low mode. Use for the site modes
\[
                             Y_p=X_p+\eta H_p
\]
where \(\eta>0\) is a small fixed number. Actual site likelihoods are the constant and these low modes combined with the true letter coefficients. The prescribed finite letters remain strictly positive by choosing \(\eta,\varepsilon\) sufficiently small in terms of their minimum and the fixed frequencies, using (CT23). Their sum is one. The variables
\[
                              R_{p,l}=H_p X_l
\]
are orthonormal, orthogonal to the constant, all \(X\)'s and all \(H\)'s, and satisfy
\[
            \mathbb E[R_{p,l}Y_{p'}X_{l'}]
                         =\eta\,\mathbf1_{\{p=p',\,l=l'\}}.
\]
For clarity let \(G_{R_{p,l}}\) be the corresponding conditional coefficient of an input. For a high output slot \(l\) of mode \(i\), use
\[
\begin{split}
 \mathcal L_l G={}&G_{X_l}(z)
            -\eta^{-1}\sum_{p,h}
                   \mathbb E_z[X_l X_p X_h]\,G_{R_{p,h}}(z)\\
        &+\eta^{-1}\sum_{p,\ j\ne0} T_{pji}
               \sum_{l'}r(l,j;l')\frac{\alpha_l}{\alpha_{l'}}
                                            G_{R_{p,l'}}(z(l')) .
\end{split}                                                       \tag{CT25}
\]
The first sum uses every active local slot \(h\) and every low \(p\). The second uses the routes of §4.3 and omits zero torus coefficients. On \(G=Y_p U\phi_j,\ j\ne0\), the subtracted term cancels the entire local coefficient in the first term. The last term then gives exactly \(\alpha_l T_{pji}\). On \(U\phi_j\) and on \(Y_p\) the sender terms vanish. In (CT18) replace the scalar and **all low** terms by
\[
                   B_0\bar G+\sum_{i\ {\rm low}}e^{-sQ(i)}
                                                    X_i B_0G_{X_i},
\]
and use (CT25) for the remaining slots. The local coefficients of \(Y_p U\phi_j\) against the low slots and unit are the desired constants by §4.2. Thus both transfer identities and all global triples hold. Commutation follows by the same direct composition as (CT18), now with \(B_0^2\) also on the low slots.

Choose \(B_0\) to be the average of four reversible cluster kernels. Use identity, conditional averaging within each location, the conditional lift of a lazy nearest-neighbor Metropolis motion on locations with masses \(\mu\), and a lazy Metropolis motion on the remaining routed cluster edges of §4.3, using a common inverse-polynomial prefactor. The last motion fits by the two-sided incidence bound. Thus self transitions have a uniform lower bound, transitions to local heads have a uniform lower bound by their mass fraction, and the remaining routes have scalar entry at least \(k^{-C}\min(1,m_{z'}/m_z)\) with a fixed constant factor. All jumps are bounded for the chosen \(k\). The lifted motion ensures irreducibility.

Divide a site entry with positive scalar transition by that transition and the destination conditional mass. Its scalar and low terms now give exactly
\[
                         1+\sum_{i\ {\rm low}} e^{-sQ(i)} X_i X_i'
\]
at the two atoms. By (CT23) these differ from the true positive torus heat kernel at their two cubature points by at most
\[
      C_d\varepsilon\sum_{i\ne0}(1+|i|)^{2d+4} e^{-t_0 Q(i)}
                       + C k^C e^{-c_{t_0} k^2}.
\]
The last term uses the polynomial bounds for slots above cutoff \(k/2\) and the true heat tail. The additional high-output part in (CT25) costs at most
\[
                     C k^C\sum_{\|i\|_\infty>k}
                                       e^{-t_0 Q(i)+\sigma |i|^2}
\]
by (CT24) and the polynomial incidence, variable and tensor bounds. Both tails vanish on choosing \(\sigma\) below half the smallest eigenvalue of the quadratic form \(t_0 Q\). At the outset take \(\varepsilon\) small enough also for the first cost to be less than a quarter of the positive lower bound of the heat kernel on the ray. Then take the fixed profile tolerances, choose \(c,c'\) as above and finally take \(k\) sufficiently large. This proves stochastic positivity. Stationarity follows by conditional centering as before. The finite splitting, total location law (CT10), growth count and CT or CS lower bounds give (CT22), proving CA. \(\square\)
