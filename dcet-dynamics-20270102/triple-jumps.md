# Local jumps and common-root tests without stationary concentration

**Main conclusion.** For a flat torus of dimension \(d\), the sharp minimum is \(d+1\) for both two and three independent branches from a common root, already at any one ordinary positive tick, for the generating quadrature and scalar G2 experiments below. Four branches are impossible on a countable space. The lower bound allows arbitrary directed transitions and arbitrary stationary tails. The upper bound uses one irreducible reversible commuting family of positive semidefinite steps over an entire prescribed ray \(s\ge t_0>0\). It works for every strictly positive finite trigonometric likelihood alphabet, with sharpness asserted in the stated generating cases.

Read §1 for the unrestricted-tail growth bound, §§3–5 for the single-tick lower bound, §§6–7 for the general construction, and §9 for the upgrade to arbitrary positive ticks. The circle in §2 gives the simpler late-time construction with exponential localization. Section 8 identifies the obstruction to interpreting these exact steps as a continuously subdivisible Markov heat process.

A branch starts **after a strictly positive wait**. The hidden model is countable and stationary, with site probabilities \(\pi_x>0\) after deleting zero-mass sites. Its transitions can be directed. Branches are independent given the sampled common root, using the same transition and observation rules. No assumption on stationary tails is made below.

## 1. Two branches already supply localized test vectors

The ordinary stationary words and all pairs of common-root branch probabilities define an isometric embedding \(J:\mathcal H\to\ell^2(\pi)\) of the reached continuum space. Indeed the strict future columns, formed by applying products of \(K_s M_i\) to \(1\) including blanks \(M_i=I\), have Gram matrix precisely the pair table on both sides. The ordinary heat operators are \(K_s\), and \(M_i\) denote continuum likelihood multiplication. Including the constant gives
\[
             J1=1,\qquad P_s D_i J=J K_s M_i,\qquad
             P_s J=J K_s,                                        \tag{TJ1}
\]
with \(P_s,D_i\) the hidden step and likelihoods. This is true without detailed balance. The closed strict future space equals the usual reached space by the injective heat spectrum and invariance under the positive heat tick and the prefixed column maps. Ordinary stationary words alone supply this Gram argument for reversible hidden steps, but not in general for directed ones.

For each positive-mass site \(x\), let \(v_x=J^* e_x\), where \(e_x\) is the normalized singleton indicator. These vectors span densely. For any infinite collection of measured times with a locally finite union of successors, the two identities (TJ1) imply the propagation theorem [PF](place-dual.md) verbatim, with the usual row normalization replaced by \(v_x/\sqrt{\pi_x}\). Thus each measured mark has finite spectral support, and the all-start reached ranks have the ball bounds of PF, without any tail assumption. In particular a nonconstant basic sensor on the duals of [PD](place-dual.md) already fails the two-branch test at any infinite clock set on every locally finite directed realization.

The rest of the note begins with just **one** positive tick. Write \(K\) for its continuum heat operator. On \(\mathcal H\) let \(\mathcal U_L\) be the real span of the nonempty products of length at most \(L\) of \(K^{1/2}M_i K^{1/2}\), including \(K\). These are Hilbert–Schmidt operators, and the span is closed under adjoints. Let \(V(L)\) bound the number of sites reachable in at most \(L\) forward jumps from any site, counting the initial site. A fixed finite jump cap in a separated finite-dimensional placement gives \(V(L)=O((1+L)^n)\).

**Theorem TJ.** Under the two-branch comparison (TJ1), any Hilbert–Schmidt orthonormal family \(W_i\) in \(\mathcal U_L\) satisfies
\[
        \left\|\sum_i W_i\otimes W_i\right\|\le V(L).
\]
In particular for finite-rank orthogonal projections \(E,F\),
\[
           \sum_i\|E W_i F\|_{\rm HS}^2
                        \le V(L)\sqrt{\operatorname{rank}E
                                             \operatorname{rank}F}. \tag{TJ2}
\]
The rectangular estimate also holds for complex orthonormal families in the complexified span. This is the one-clock cyclic Hilbert–Schmidt bound of [RH](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-heat-infinite.md) with no concentration hypothesis.

**Proof.** First take a real orthonormal basis of the whole span, so \(T=\sum_i W_i\otimes W_i\) is self-adjoint by adjoint invariance. Put \(A=JK^{1/2}\). For each basis operator there is a signed hidden list \(C_i\) of length at most \(L\) with
\[
                        A W_i=C_i A.
\]
On a word this follows by telescoping the half-heat factors and using (TJ1), and then by linearity. No hidden square root is required. The vectors \(r_x=A^*e_x\) span densely by injectivity of \(A\).

For a fixed \(x\) form the matrix
\[
 Q^x_{\mathbf i,\mathbf j}=
   \left\langle r_x,
       W_{i_1} W_{j_1}\cdots W_{i_k}W_{j_k} r_x\right\rangle .
\]
Its operator norm is at most \(\|r_x\|^2\). Indeed each unit linear combination of tensors \(W_{i_1}\otimes\cdots\otimes W_{i_k}\) is a unit Hilbert–Schmidt tensor. The bilinear pairing giving this matrix contracts the tensor for the \(i\)'s against the tensor for the \(j\)'s by matching consecutive Hilbert legs. The initial and final unmatched legs are contracted against \(r_x\) separately. This is a permutation of the remaining legs followed by Cauchy–Schwarz, giving the bound. Finite-dimensional truncations justify the same contraction in the Hilbert completion.

On the hidden side the very same entry is
\[
             \left\langle e_x,C_{i_1} C_{j_1}\cdots
                               C_{i_k} C_{j_k} A r_x\right\rangle .
\]
Cut at every seam between the \(2k\) blocks. The initial site is **fixed**. Each next seam has at most \(V(L)\) choices. At a specified seam tuple the product separates into a row factor and a column factor, with the terminal vector absorbed in the last block. This gives exact rank at most \(V(L)^{2k-1}\). Therefore
\[
                     \|Q^x\|_{\rm HS}^2
                           \le V(L)^{2k-1}\|r_x\|^4 .
\]
For any \(x,y\) the quantity
\(\langle r_x\otimes r_y,T^{2k}(r_x\otimes r_y)\rangle\)
is the entrywise pairing of \(Q^x,Q^y\). By Cauchy–Schwarz its \(2k\)-th root has limsup at most \(V(L)\). The spectral theorem for the self-adjoint \(T\) and density of these simple tensors give \(\|T\|\le V(L)\).

On Hilbert–Schmidt operators \(T\) identifies with \(\Phi(H)=\sum_i W_i H W_i^*\). For any subfamily the norm of the corresponding map is no larger. Explicitly in a bilinear test \(\langle G,\Phi(H)\rangle_{\rm HS}\) write singular value expansions of \(G,H\) and apply Cauchy–Schwarz across the two singular indices and the family index. The two factors are square roots of positive tests with inputs \(|H|,|H^*|\) and outputs paired against \(|G|,|G^*|\) in the corresponding order. Each positive test is bounded by that for the entire orthonormal basis. In particular pairing directly against \(E,F\) gives (TJ2). Complexification preserves this full-basis map under any unitary basis change, so the rectangular estimate applies also there. \(\square\)

**Consequence.** All the one-clock estimates of [PE, PB, PC and the all-clock product](place-dual.md) now require no stationary concentration for a common-root comparison with at least two branches. For instance the five-dimensional cyclic chaotic binary duals admit no directed bounded-jump separated realization of the two-branch laws at any of their good clocks. This includes any prescribed countable choice of clocks after the stated calibration. Their four-letter product gives the same exclusion at every positive clock. This argument strengthens the placement obstruction even though the two-branch data still do not distinguish the two smooth geometries. A mere one-chain equality for arbitrary directed hidden models is a different condition.

## 2. Exact three-arm realization on a plane

**Theorem TP.** Take ordinary heat on the circle of length \(2\pi\) with normalized arclength. Use the four strictly positive letters \((1\pm\xi\phi_{1,c})/4,\ (1\pm\xi\phi_{1,s})/4\), where \(\phi_{n,c}=\sqrt2\cos(nx),\ \phi_{n,s}=\sqrt2\sin(nx)\) and \(\xi>0\) is sufficiently small. The source is cyclic. There is an irreducible, reversible, positive semidefinite countable Markov family on a separated **two-dimensional** placement with uniformly bounded jumps, strictly positive site letters and a common exponentially localized probability, matching every joint test of at most three branches for all schedules in a late ray \(s\ge s_0\). Its steps commute. The same two-dimensional placement works at every prescribed positive spacing after scaling. On any infinite subset of this ray the minimum dimension is exactly two, even against directed placements with arbitrary stationary tails.

The construction uses three local copies of each high frequency to support the additive triples \((a,b,a+b)\). An auxiliary copy supplies constant local variance where the other three copies do not reach the low modes. This last copy is placed by the dyadic construction in [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). No decomposition into separate closed communicating classes is needed.

### 2.1. The required channel identities

Use the index \(i=(n,\sigma)\) for a real circle mode, with \(\sigma=c,s\), and index \(0\) for the unit. Write \(T_{ijk}=\int\phi_i\phi_j\phi_k\). For positive frequencies a triple can be nonzero only if the largest frequency equals the sum of the other two. If one index has frequency one and the other two have frequencies at least two, those two must be consecutive. The two frequency-one indices are called the measured modes.

We will construct an isometry \(U\) into the site space with \(U1=1\), and use \(U\phi_p\) for each measured site mode. For all indices and all \(s\ge s_0\) the requirements are
\[
 \begin{split}
          P_s U\phi_i &= e^{-sn_i^2}U\phi_i,\\
          P_s\big((U\phi_p)(U\phi_i)\big)
                         &=U K_s(\phi_p\phi_i)
                                 \quad(p\text{ measured}),\\
          \int (U\phi_i)(U\phi_j)(U\phi_k)\,d\pi &= T_{ijk}.
 \end{split}                                                       \tag{TJ3}
\]
Here \(n_0=0\). The first two equations implement every strict future word by induction. Every individual word has finite Fourier support, so the last equation proves equality for all three-arm laws. The site functions \(U\phi_i\) need only be bounded separately for each \(i\). Only the measured ones enter the actual likelihoods.

### 2.2. Three channels on the same lattice

At each lattice location \(y=(a,b)\in\mathbb Z^2\) put one distinguished cluster of unnormalized mass \(\mu_y=p_a p_b\), with \(p_a=C_\beta\beta^{|a|}\), \(\sum_a p_a=1\), say \(\beta=1/32\). Let \(c_b=C'\beta^{|b|}\) with \(\sum_b c_b^2=1\). For every integer frequency \(n\ge2\) define
\[
 \begin{split}
   f_{n,A}(a,b)&=\frac{\mathbf1_{\{a=n,n+1\}}}{\sqrt{2p_a}},\\
   f_{n,B}(a,b)&=\frac{\mathbf1_{\{b=n,n+1\}}}{\sqrt{2p_b}},\\
   f_{n,C}(a,b)&=\frac{c_b\,\mathbf1_{\{a+b=n,n+1\}}}
                                   {\sqrt{2p_ap_b}}.
 \end{split}                                                       \tag{TJ4}
\]
Each has unit norm in \(\ell^2(\mu)\). Their maxima are bounded by \(C\beta^{-n/2}\), using \(|a|-|b|\le|a+b|\) in the third case. At each location at most two frequencies per channel are active. A channel slot means one real mode in one active channel.

The channel projection \(W_{n,r}\), \(r=A,B,C\), is the orthogonal projection onto the profile \(f_{n,r}\) separately on each pair of its support with the partner coordinate fixed. For \(A,C\) fix \(b\), for \(B\) fix \(a\). Thus the pairs are nearest neighbors, even in channel \(C\). Extend by zero off its support. On each pair the two sites supply equal fractions of the squared norm, and an adjacent frequency has one common site with identical profile value there. Consequently
\[
         W_{n,r} f_{n,r}=f_{n,r},\qquad
         W_{n,r} f_{n\pm1,r}=f_{n,r}/2
                            \quad(n\pm1\ge2).                    \tag{TJ5}
\]
The actual profile on each of these channels will be \(\gamma f_{n,r}\) with a fixed small positive \(\gamma\). Set \(D=2\) and reserve additional clusters at each location of combined mass
\[
               m_y=\frac{1-\gamma^2\sum_r f_{2,r}(y)^2}{D^2-1}
                                                       \,\mu_y .  \tag{TJ6}
\]
Choose \(\gamma\) so small that the numerator is between \(1/2\) and \(1\). Thus \(m_y\) is uniformly comparable to \(\mu_y\). In these auxiliary clusters the frequency-two profile will be \(D\), so at **each location** its total squared weight together with the three other copies is precisely \(\mu_y+m_y\). The identity
\[
               3\gamma^2+D^2\sum_y m_y=1+\sum_y m_y=:Z          \tag{TJ7}
\]
follows by summing (TJ6).

### 2.3. The fourth channel and the local head

Here are the dyadic placement facts used from S §3. For integer types \(j\ge4\) of heights \(h_j=j-3\), partition \(\mathbb Z^2\) into aligned dyadic cells of side \(2^{\lfloor\log_2 h_j\rfloor}\) at that type. A cluster \((j,C)\) for each such cell can be placed at a lattice location with uniformly bounded occupancy, within \(C_0 h_j\) of every point of its original cell. Locations of clusters of consecutive types with intersecting cells lie within a common bounded distance. This is S §3 for a half-line of types, whose ball growth is \(O(1+R)\), in dimension two. In particular each type-four cell is a singleton and lies at bounded distance from its original point.

Give these clusters mass \(\delta^j m(C)\), \(m(C)=\sum_{y\in C}m_y\), with \(\delta>0\) sufficiently small. Put a head cluster at each location \(y\) carrying the remaining auxiliary mass \(h_y\), so that
\[
                             m_y/2\le h_y\le m_y .
\]
Indeed the mass of a type-\(j\) cell placed there is at most \(C\delta^j(1+j)^2\beta^{-2C_0j}m_y\) by displacement, hence the sum can be made at most \(m_y/2\). Write \(\pi\) for the combined cluster probability obtained by dividing all masses by \(Z\). Later the clusters will be split into finitely many actual sites.

On the auxiliary clusters use one profile \(g_n\) per frequency \(n\ge2\). Share the same profile between the two real modes while giving them separate slots.
\[
\begin{array}{c|l}
 n &\text{nonzero values of }g_n\\ \hline
 2 & D\text{ on every auxiliary cluster}\\
 3 & D\sqrt{m_y/h_y}\text{ at each head }y\\
 4 & D\sqrt{m_y/(2h_y)}\text{ at each head }y,\quad
                         D/\sqrt{2\delta^4}\text{ on type }4\\
 n\ge5 & D/\sqrt{2\delta^j}\text{ on types }j=n-1,n .
\end{array}                                                       \tag{TJ8}
\]
Each has unnormalized squared mass \(D^2\sum_y m_y\). Each cluster supports a bounded number of slots, regardless of its type. Define orthogonal projections \(W_{n,R}\) on the auxiliary channel, extended by zero off their groups, as follows.

* At \(n=2\), average over all auxiliary clusters at each location. At \(n=3\) take identity on the heads.
* At \(n=4\), project onto \(g_4\) separately on each pair comprising the head at \(y\) and the type-four cluster of the singleton cell originally based at \(y\).
* For \(n\ge5\) take the partition into the larger cells of the two relevant types. Over each such cell, group the two types' clusters whose original cells lie therein. Project onto \(g_n\) separately in each group. The cells are nested and comparable by a factor at most two, so the groups have bounded size and bounded spatial diameter.

For each unordered pair of consecutive high frequencies \(n,n+1\) define a correction \(\omega_{n,n+1}\) on their common auxiliary support. Use \(\sqrt{m_y/h_y}\) on heads at \(n=2\), \(\sqrt2\) on heads at \(n=3\), and \(2\) for \(n\ge4\). With either order of \(n,j\) in a consecutive pair,
\[
               W_{n,R}g_n=g_n,\qquad
               W_{n,R}(\omega_{n,j}g_j)=g_n ,                   \tag{TJ9}
\]
where the second input is zero outside the common support. For \(2,3\) this follows by averaging over the auxiliary mass \(m_y\) or restricting to the head. For \(3,4\) the head supplies half the squared-profile weight of the pair for \(g_4\), while \(g_3=\sqrt2 g_4\) there. For \(4,5\) the common type-four entries are identical and supply half the mass for either projection. For larger indices the common type supplies exactly half in each group, by additivity of the underlying cell masses, even when partitions change.

### 2.4. Required conditional third moments

At every cluster put two measured slots with profile one. At the distinguished clusters the other profiles are \(\gamma f_{n,r}\), at the auxiliary clusters they are \(g_n\). Call the nonzero slot profiles \(\alpha_{i,r}\) including the real mode index. Put a conditional real variable \(A_{i,r}\) on each active slot and \(A_p\) on each measured slot. Require the variables to be centered orthonormal at each cluster. Define \(U\phi_i=\sum_r\alpha_{i,r}A_{i,r}\), with just \(A_p\) for the measured modes. By (TJ7)–(TJ8), the images are globally orthonormal, also orthogonal to the unit.

Prescribe the following symmetric third tensor of the conditional variables, taking all unspecified entries zero.

1. For measured slots \(p,q\) and a high slot \(i,r\) of frequency two use \(\alpha_{i,r}T_{pqi}\).
2. For one measured \(p\) and consecutive high frequencies \(i,j\), require the same channel on both high slots. On the three distinguished channels use \(2T_{pij}\). On the auxiliary channel use \(\omega_{n_i,n_j}T_{pij}\).
3. For three high frequencies write them in descending-summand form \(a,b,a+b\), with \(a\ge b\ge2\). Use only the distinguished cluster at \((a,b)\), and only the respective slots \(A,B,C\). For the real modes \(i,j,k\) in that order the tensor value is
\[
       \frac{Z T_{ijk}}
        {(1+\mathbf1_{\{a=b\}})p_a p_b \gamma^3
                  f_{a,A}(a,b)f_{b,B}(a,b)f_{a+b,C}(a,b)} .      \tag{TJ10}
\]
When \(a=b\), apply this rule to each assignment of the two real labels to the two slots. It is consistent by symmetry and the factor two handles the expansion even when the two labels coincide.

Conditional integration gives the desired global triples. With two measured modes, the relevant sum of squared profiles is one, in fact one conditionally on each location by (TJ6). With one measured mode, (TJ5) and (TJ9) show that the corrected overlap is the squared norm on each whole channel, and these norms sum to one. With no measured mode (TJ10) gives exactly the target. The triples of three measured modes vanish as on the circle. Triples involving the unit follow from orthonormality.

For completeness, every prescribed conditional tensor is realizable with a uniformly bounded number of atoms and
\[
                    |A_p|\le C,\qquad |A_{i,r}|\le C\beta^{-n_i}
                                      \quad(n_i\ge2).             \tag{TJ11}
\]
Indeed (TJ10) has absolute value bounded by \(C/c_b\le C'\beta^{-b}\) because the product of the three profiles there is \(c_b/(2^{3/2}p_ap_b)\). Thus only slots whose frequency is at least \(b\) take part in that large coefficient. All other prescriptions have bounded coefficients. In any bounded dimension, decompose each symmetric coordinate tensor by polarization into finitely many cubes \(v_l^{\otimes3}\) with vectors of uniformly bounded size **supported only on the involved coordinates**. For instance use the signed sum of cubes of \(\pm e_i\pm e_j\pm e_k\), also when indices repeat. Write the full tensor as \(\sum_l a_l v_l^{\otimes3}\). Take a common small \(\eta>0\) so that \(\eta^2\sum_l v_lv_l^\top\le I/2\). Form independent centered variance-one variables \(Z_l\) with third moments \(a_l/\eta^3\). For prescribed third moment \(u\) use a two-point variable supported on the two roots of \(z^2-uz-1=0\) with mean zero. Its absolute value is at most \(1+|u|\) and the other moments follow by the quadratic identity. Add to \(\eta\sum_l v_l Z_l\) an independent centered symmetric vector with the remaining covariance, using its positive matrix square root on independent fair signs. This gives the required first three moments. The bounded number of slots and the support localization in the polarization give (TJ11). Take the atoms as the actual sites in the cluster.

### 2.5. Stochastic positive channels

On the cluster space let \(E_*\) be averaging conditionally on location. Use this projection for both measured channels. We need a common positive semidefinite stochastic scalar channel \(B_0\) dominating all the slot projections up to a constant, with positive entries between every pair of clusters at equal or nearest-neighbor locations.

All slot projections have nonnegative entries and uniformly bounded row sums, and only boundedly many projections meet each row. For a projection onto a positive profile in a finite group, the row sum is at most the largest profile ratio on that group. In the distinguished pairs this is bounded by \(\beta^{-1/2}\) by (TJ4). The auxiliary ratios are bounded by constants depending on fixed \(\delta\) by (TJ8). The projections for frequency two and the measured projections are conditional averages. Thus the sum of all projections, including both real modes, multiplied by a small fixed factor has row sums at most one. Fill deficits on the diagonal to give a reversible positive semidefinite stochastic operator \(B_1\).

On the location lattice with probability proportional to \(\mu_y+m_y\), take a reversible positive semidefinite lazy nearest-neighbor walk with every neighbor transition positive. For example take the half-lazy version of the Metropolis walk with uniform coordinate-neighbor proposal. Lift it by averaging on the destination location with its conditional cluster weights, giving \(B_2\). Then \(B_0=(I+B_1+B_2)/3\) has all required properties, uniformly bounded jumps, and dominates every slot projection entrywise up to a fixed factor. It does not depend on the heat time.

For any site function \(G\), let \(G_0,G_{i,r}\) be its conditional cluster coefficients against \(1,A_{i,r}\), extended by zero at inactive slots. Include the measured modes with their single slot each in the index sum below. Define
\[
        P_sG=B_0G_0+\sum_{i,r}
                e^{-s n_i^2} A_{i,r} W_{n_i,r}G_{i,r},
          \qquad W_{1,r}=E_* .                                  \tag{TJ12}
\]
This is a direct orthogonal sum of the scalar operator, the scaled projected channels, and zero on the remaining conditional coordinates. Thus the steps commute, are self-adjoint positive semidefinite in site probability and preserve the unit. On a positive entry of \(B_0\) divide the site transition by that entry and the destination conditional atom probability. The ratio differs from one in absolute value by at most
\[
                          C\sum_{n\ge1} e^{-s n^2}\beta^{-2n}
\]
by (TJ11), the finite number of channels per mode and the domination estimate. Take \(s_0\) large enough that this is less than \(1/2\) throughout the ray. Elsewhere every term vanishes. Hence the transitions are nonnegative and indeed strictly positive across every edge of the scalar channel, giving irreducibility and aperiodicity. Choose \(\xi\) in TP small enough for strict positivity of all actual site letters, using the uniform measured bound (TJ11).

The first identity in (TJ3) follows because each projection fixes its own profile. For the second, the conditional constant coefficient of \((U\phi_p)(U\phi_i)\) is \(\delta_{pi}\) for positive frequencies, just as in the target. If \(i\) is measured the only other coefficients are the frequency-two slots, already equal to the required multiples of their profiles. Conversely from frequency two to the measured modes, \(E_*\) averages the summed squared profiles to one by (TJ6). Between consecutive high modes the conditional coefficients have precisely the overlap corrections of (TJ5) and (TJ9). Applying the target channel projection therefore restores each required profile separately. The case \(i=0\) is the first identity. This completes (TJ3).

There are uniformly boundedly many clusters per lattice location and uniformly boundedly many conditional atoms per cluster. Split into the corresponding numbers of distinct positions in fixed small boxes and rescale once to the requested separation. All jumps remain bounded. Site masses sum at each location to \((\mu_y+m_y)/Z\), so the stationary probability is exponentially localized.

### 2.6. Sharpness and stronger comparisons

For any infinite time subset, a directed two-branch model has (TJ1), so the proof of PF gives, in a ball of radius \(m+1\) at **each** site, an evaluation-row span containing all circle harmonics through degree \(m\). Here one uses that the two measured first modes generate those harmonics by products, and that every spectral multiplier on each row is available by one-step interpolation. These common nested spaces have dimensions \(2m+1\). The nested deficit bound [S (S4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) excludes the line since \(\sum_j 2^{-j}2^j=\infty\). That counting argument uses only the common subspaces in microscopic balls and separated packing. No reversibility or stationary concentration is used. Together with the construction this proves TP. \(\square\)

Four-arm equality is impossible for this same smooth source against any countable stationary model, with no locality restriction. For circle modes, strict future polynomials are exactly preparable: use one step with its nonzero multipliers to undo heat on each finite Fourier span, and the two first modes for multiplication. Four-arm data would therefore give
\(\|(Uu)^2-U(u^2)\|_2^2=0\)
for every real trigonometric polynomial \(u\), by expansion and the lower moments. Polarization makes every individual positive-mass site evaluation a character on the trigonometric algebra, since the relations can be tested first on a countable basis. The one-letter stationary integrals would represent normalized arclength by countably many point masses, contrary to trigonometric density in the continuous functions. This is a strict change from three branches to four even with the commuting, reversible and localized model above.

## 3. The planar minimum already holds at a single tick

The infinite-set hypothesis in the lower bound of TP can be dropped. This strengthens the conclusion to the same sharp minimum at **each single** \(s\ge s_0\), again for directed competitors and arbitrary stationary tails.

**Theorem TL.** For the circle experiment in TP, any countable stationary directed realization on a line with positive separation and bounded jumps fails the two-branch comparison at any one fixed ordinary heat tick. More generally on a graph with uniform linear forward-ball growth, the two-branch comparison would force every site evaluation to have uniformly bounded Fourier support.

**Proof.** Write \(q=e^{-s}\) and work in the complex Fourier basis \(e_j\), \(j\in\mathbb Z\), with \(K e_j=q^{j^2}e_j\). From (TJ1), by taking adjoints, each \(Kv_x\) and each \(M_{\exp(\pm i x)}Kv_x\) lies in the span of successor rows. Here the \(x\) in the exponential means the circle angle. Denote these last two continuum operations by \(L_\pm\). The two-step product \(D=L_-L_+\) satisfies
\[
                      D e_j=q^{2j^2+2j+1}e_j .
\]
Thus all \(K^aD^b v_x\) with \(a,b\ge0,\ a+2b\le m\) belong to the ball span at radius \(m\). Their number is of order \(m^2\).

For each fixed \(m\) the scalar functions \(q^{(a+2b)t^2+2bt+b}\) of a real variable \(t\) have distinct quadratic-linear exponent pairs. Every nontrivial linear combination has a bounded number of distinct real zeros, with bound depending on \(m\) but not the coefficients. Here is a direct argument. In a sum of \(r\) polynomial coefficients of degrees at most \(l\) multiplying exponentials of real quadratics with distinct nonconstant parts, divide by the first exponential and differentiate \(l+1\) times. This eliminates the first coefficient, leaving at most \(r-1\) terms with degrees at most \(2l+1\). Each other nonzero polynomial stays nonzero, since differentiation after conjugation by a nonconstant quadratic exponential is \(p\mapsto p'+Q'p\), injective on polynomials. Rolle's theorem and induction starting at one polynomial give the bound. For complex coefficients take a nontrivial real or imaginary part of the coefficient list.

Choose \(m\) so large that the list of those operators outnumbers the uniform ball bound at radius \(m\). At every \(x\) there is then a nontrivial relation on \(v_x\). Each nonzero Fourier component must be an integer zero of its scalar combination. The support bound just proved is uniform in \(x\); call it \(B\).

The normalized row \(v_x/\sqrt{\pi_x}\) has mean one. Polynomial interpolation in \(K\) through degree \(B\) therefore puts \(1\) in every radius-\(B\) ball span. The operations \(L_+,L_-\) send any pure Fourier mode to a nonzero multiple of its neighbor. Consequently every radius-\((B+m)\) ball span contains all modes through \(|j|\le m\). The nested deficit argument of S (S4) again excludes dimension one, now using only one heat tick. \(\square\)

Thus the same irreducible reversible positive semidefinite family realizes the minimum two at one tick, at arbitrary nonempty finite sets of late ticks, and on the full late ray. The obstruction comes from the strict quadratic curvature of the logarithmic heat multiplier. The calculation would lose the independent linear term if the energy were affine on the high-frequency half-line.

## 4. A single tick on a general flat torus

The linear-growth argument admits a higher-dimensional extension, including oblique metrics. The key is that a closed frequency walk of length \(O(m)\) can prescribe a vector of total intermediate displacements in a box of side \(m^2\).

**Theorem TT.** For ordinary heat at one positive tick on a \(d\)-torus with **any** flat cometric, let the measured likelihood span contain both sine and cosine of each lattice basis angle. Every countable stationary directed **two-branch** comparison with bounded jumps at positive separation requires placement dimension at least \(d+1\), without any tail assumption. In particular this applies to ordinary one-chain comparisons with reversible transitions. The established reversible construction S gives equality \(d+1\) for a complete generating finite spectral band on any such torus, in the weak probability encoding of S.

**Proof.** Write \(K e_x=e^{-Q(x)}e_x\) in the complex Fourier basis indexed by \(x\in\mathbb Z^d\), absorbing the positive tick in the positive definite form \(Q\) with polarization \(B\). The available one-step operations on site rows are
\[
           K,\qquad L_{\pm i}=M_{\exp(\pm i\theta_i)}K
                                      \quad(1\le i\le d)
\]
by (TJ1). Thus a path of \(l\) unit or zero increments with partial sums \(h_0=0,h_1,\ldots,h_l\) acts on \(e_x\) by
\[
      e_x\longmapsto
       \exp\left(-lQ(x)-2B\left(x,\sum_{j=0}^{l-1}h_j\right)
                                      -\sum_{j=0}^{l-1}Q(h_j)\right)
                                  e_{x+h_l}.                     \tag{TJ13}
\]

**Closed paths.** For every integer \(M\ge1\), at a common length \(l=O_d(M)\), closed paths supply the multipliers
\[
            e^{-lQ(x)} e^{2B(x,v)},\qquad
                     v\in\mathbb Z^d,\quad \|v\|_\infty\le M^2 . \tag{TJ14}
\]
A nonzero scalar factor is immaterial. In one coordinate the path from zero to \(a\) by unit steps and back has total intermediate sum \(a^2\). For any magnitude \(j\le M^2\) take \(a=\lfloor\sqrt j\rfloor\) and insert \(j-a^2\le2a\) waits at height one, then reverse the sign if required. Concatenate the coordinate loops and pad by waits at zero. Use the opposite displacement sign in (TJ13).

**A separated collection of interpolation blocks.** Suppose the Fourier support sizes of the evaluation rows \(v_z\) are not uniformly bounded. For each large \(m\) choose a row containing \(m\) nonzero frequencies \(x_1,\ldots,x_m\) at pairwise sup distances greater than \(2m\), by the greedy bound \(m(4m+1)^d\) on the number excluded. Write \(D_m=[-m,m]^d\cap\mathbb Z^d\), and \(S=\bigcup_{j=1}^m (x_j+D_m)\). A generic linear combination of paths of length at most \(dm\) applied to this row is nonzero at every point of \(S\). Indeed translate the corresponding anchor by a unit walk to test each point separately, then avoid finitely many proper hyperplanes in the combination coefficients.

Define \(E_v(x)=e^{2B(x,v)}\). The span of \(E_v\) for \(v\in D_m\) interpolates arbitrary functions on each block \(x_j+D_m\). Dropping a nonzero column factor, its evaluation matrix there is \((e^{2B(y,v)})_{y,v\in D_m}\). This is strictly positive definite by multiplying rows and columns by \(e^{-Q(y)},e^{-Q(v)}\) to get the Gaussian Gram matrix. For example the Fourier integral of the Gaussian has strictly positive density, so any nonzero finite coefficient vector has strictly positive quadratic form.

The enlarged set \(D_{m+1}\) interpolates on one block plus **any one outside point** \(x_*\), regardless of its distance. Otherwise evaluation at \(x_*\) would equal \(\sum_{x\text{ in block}}c_x\) times the respective point evaluations on the enlarged span. Apply this relation to each \(F\) in the original span and to \(E_{e_i}F\). Subtracting gives
\[
          c_x\big(E_{e_i}(x_*)-E_{e_i}(x)\big)=0
\]
for every \(i,x\), by interpolation on the original block. Since the \(E_{e_i}\) separate points, all coefficients vanish, contrary to the constant test.

For any target point of \(S\), take a cardinal interpolant on its own block. For each other block multiply by an interpolant equal to one at the target and zero on that block. Since \(E_v E_w=E_{v+w}\), the total frequency indices needed lie in \(D_{m(m+1)}\). Use (TJ14) with \(M=m+1\). The common extra factor never vanishes, so the row previously made nonzero on \(S\) now gives at least \(m(2m+1)^d\) independent vectors in a ball span of radius \(O_d(m)\). This contradicts the uniform packing bound in dimension at most \(d\).

It follows that in dimension at most \(d\) every row would have a uniformly bounded Fourier support. Interpolate the constant component by a uniformly bounded polynomial in \(K\), as in TL. From there recover all pure characters in \(D_m\) by (TJ13) in \(dm\) more jumps, up to nonzero scalar factors. The nested common-space deficit bound S (S4) excludes dimension \(d\), and ordinary packing excludes smaller dimensions. This proves TT. \(\square\)

## 5. Binary scalar and every finite band on the circle

There is a binary version of the sharp planar result. For example take a sufficiently small nonzero affine scaling into strictly positive probabilities of
\[
                   p(x)=\cos x+\delta\cos(2x+\pi/4),
                    \qquad \delta\ne0 .
\]
At every single sufficiently late tick, and simultaneously on the full late ray, the minimum placement dimension for three-arm agreement is exactly **two**, even with the irreducible reversible commuting construction on the upper side and unrestricted stationary directed competitors on the lower side.

**Lower bound.** More generally take the finite scalar background hypotheses of [G2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md), in any torus dimension. This includes the displayed circle sensor. At the given tick the complex symmetric word span supplies, for a common integer \(H\) and with bounded word length \(l_*\),
\[
                K'^{1/2}M_{\exp(\pm i\theta_i)}K'^{1/2},
                        \qquad K',\qquad K'=K^{2H+1}.
\]
This is exactly the fixed-shift part of G2, requiring only finitely many shifts. The same formulas show that the continuum word span is full, since application of the weighted shifts to the unit reaches all Fourier modes. As in TJ, with \(r_x=K^{1/2}J^* e_x\), each of these operations on \(r_x\) costs at most \(l_*\) jumps, by using the adjoint in the word span before taking the evaluation row. For the closed paths of TT, half-heat powers telescope and reproduce (TJ13) with \(Q\) replaced by \((2H+1)Q\), since the two endpoints coincide. Open paths still translate the support with nonzero coefficients. The proof of TT therefore gives the same lower bound \(d+1\) for this single scalar. It needs only the two-branch laws.

**Upper bound.** In TP one can realize all mode multipliers of frequencies \(1,\ldots,k\) for any fixed \(k\), with sufficiently small probability coding. Group actual frequencies \(n\ge1\) into blocks \(\ell(n)=\lceil n/k\rceil\). Give every first-block mode a measured slot with profile one and projection \(E_*\). Use (TJ4) and (TJ8) for higher modes with profile index \(\ell(n)\), retaining separate conditional variables for every real mode. All active counts increase by at most the fixed factor \(k\). Retain the true energy \(n^2\) in (TJ12).

For any measured mode \(p\), multiplication connects two high modes only within a block or across adjacent blocks. Use correction one within a common block on each matched channel and the same adjacent-block corrections as before. Three measured slots have conditional tensor \(T_{pqr}\) itself, independent of the cluster. Two measured modes can connect to a high mode only in block two. Thus the pointwise compensation in (TJ6) is exactly the required one. For a high-only triple of actual frequencies \(i\ge j\ge k+1,\ i+j\), put \(a=\ell(i),\ b=\ell(j)\). The largest frequency belongs to block \(a+b\) or \(a+b-1\), both active on channel \(C\) at \((a,b)\). Give the tensor (TJ10) there with the actual block indices in the three profiles and with the factor \(1+\mathbf1_{\{i=j\}}\) testing equality of actual frequencies. If \(i>j\) in one block only the assignment with \(i\) on \(A\) is used. If they coincide both assignments enter the expansion as before. The bound uses \(1/c_b\) and remains exponential in the smallest actual frequency. The same finite tensor construction, domination and channel proof apply. Consequently the first two Fourier harmonics, with either quadrature, can be combined in the single binary example above. This also keeps the exact three-branch identity for arbitrarily long branch words. \(\square\)

## 6. Sharp three-arm placement on arbitrary flat tori

**Theorem TG.** For an arbitrary flat \(d\)-torus with likelihood alphabet weakly encoding the two quadratures of each lattice basis direction, the exact minimum for common-root three-branch agreement on any nonempty selection of sufficiently late ticks is \(d+1\). A single irreducible reversible commuting family of positive semidefinite steps works on the full late ray. The minimum already holds for two branches against any stationary directed competitor at a single tick, by TT. The stationary probability of the construction has stretched-exponential localization. A finite frequency extension and scalar variant follow in §7.

There are \(O(R^{2d})\) frequency triples of size \(R\), so placing a single array indexed by two frequency vectors would pay dimension \(2d\). Instead we will use one lattice of dimension \(d+1\). Dyadic clusters support the smallest frequency of the triple. Parallel layers carry its two remaining frequencies. A spatial permutation with bounded distortion makes the three active at the same sites. The permutation is applied **before** assigning weights to the dyadic cells.

### 6.1. Frequency labels and the auxiliary grid

Represent each pair \(\{i,-i\}\subset\mathbb Z^d\setminus\{0\}\) by the vector with first nonzero coordinate positive. A label has size \(|i|=\|i\|_\infty\), and carries two real modes \(\sqrt2\cos(i\cdot x),\sqrt2\sin(i\cdot x)\), called separate indices. Include all size-one labels in the low slots. This finite enlargement includes the measured basis directions. The graph distance on labels including zero is
\[
                  d_0(i,j)=\min(\|i-j\|_\infty,\|i+j\|_\infty).
\]
It is the quotient lattice distance when all unit sup increments are allowed. A nonzero triple with one low and two high indices requires \(d_0(i,j)\le1\) for the high labels. With two lows the remaining high label has size two. A triple of high labels requires some signed sum of all three equal to zero.

Work on the spatial lattice \(Y=\mathbb Z^{d+1}\), written \((v,m)\in\mathbb Z^d\times\mathbb Z\). For labels \(i\) of size at least four use the dyadic moving clusters \((i,C)\) of S §3 with height \(h_i=|i|-3\), spanning the label graph with core all sizes through three. In particular the cell side is \(2^{\lfloor\log_2 h_i\rfloor}\). Write \(F_i(C)\) for the initial assigned location given by that result. It has bounded combined occupancy and lies within \(C_d |i|\) of every point of \(C\) in Euclidean distance. For adjacent moving labels and intersecting cells the assigned positions are a bounded distance apart. These facts apply because the quotient label graph has uniform growth \(O((1+R)^d)\), strictly below dimension \(d+1\). Add one head at every lattice point.

### 6.2. Anchor positions for the smallest frequency

For every high label \(i\), meaning size at least two, choose \(L_i=\lceil A|i|\rceil\) with one sufficiently large constant \(A\). For each residue \(r\in(\mathbb Z/L_i\mathbb Z)^d\) reserve a distinct positive integer layer \(m=m(i,r)\). Reserve them by increasing \(|i|\) with successive gaps at least \(A\) times the sum of the two corresponding label sizes. They can be chosen with
\[
                   m(i,r)\le C(1+|i|)^{2d+1},                    \tag{TJ15}
\]
since at shell \(l\) there are \(O((1+l)^{d-1})\) labels and \(O((1+l)^d)\) residues per label. The targets for that layer are all \((v,m(i,r))\) with \(v\equiv r\pmod{L_i}\).

For \(|i|\ge4\) we want the cluster of type \(i\) whose original cell contains the target \(y\) to be placed **at** \(y\). This is possible simultaneously for all targets by applying one bi-Lipschitz lattice permutation \(\Phi\) to the entire preliminary arrangement. Indeed for each target the desired initial position \(y'=F_i(C_i(y))\) is within \(C_d|i|\). The lattice balls about targets of radii \(C'_d|i|\), for a sufficiently large fixed \(C'_d\), are disjoint after increasing \(A\).

For detail, first use a volume-preserving bi-Lipschitz map on Euclidean space, equal to the identity outside those disjoint balls. Rotate by \(\pi\) about the midpoint of \(y',y\) in a two-plane containing their difference, tapering the angle to zero as a smooth function of distance to the midpoint between radii \(R,2R\), with \(R=\|y'-y\|+2\sqrt{d+1}\). Rotation preserves the radius and sphere area at each radius, and the derivative bound for the angle is \(C/R\), giving uniform Lipschitz bounds in both directions. The case \(y'=y\) needs no action. The disjoint local maps patch with these same bounds by subdivision of line segments. Round to a lattice permutation by matching source unit cubes to destination unit cubes with positive volume of intersection after transport. The intersection masses are doubly stochastic. Each moved region gives a finite matching problem, separated from the others by increasing \(A\) if necessary, so Hall's criterion gives a permutation. Matched centers stay within a uniform distance of the Euclidean map, with the corresponding inverse bound, hence the permutation is bi-Lipschitz on the lattice. Finally interchange the image of each \(y'\) with its target \(y\). These are disjoint bounded displacements, giving the claimed \(\Phi\).

The actual positions are now \(\Phi(F_i(C))\) for moving types and \(\Phi(u)\) for the head originally at \(u\). Intersecting adjacent cells still have bounded location distances. Every target for \(|i|\ge4\) has its designated type there. For labels of size two or three we will use the head already present at each target.

### 6.3. Two layer channels with controlled amplitudes

Write \(i_m=i\) on the reserved layers \(m(i,r)\), and \(i_m=0\) on unused layers. Put a prescribed total probability at every location
\[
    \mu(v,m)=b_m p(v),\qquad
    p(v)=c_1\beta^{\|v\|_\infty},\qquad
    b_m=c_2\exp(-|m|^{1/(2d+1)}),\qquad
    \theta_m=c_3 b_m\beta^{|i_m|},
\]
with the three constants normalizing \(p,b,\theta\) separately and \(0<\beta<1\) fixed. The ratio of values of \(\mu\) at points of distance \(l\ge1\) is between \(e^{-Cl}\) and \(e^{Cl}\). On a reserved layer (TJ15) gives \(\theta_m\ge e^{-C(1+|i_m|)}\).

Use both orientations \(a=\pm i\) for each high label, as distinct slots of the same actual real mode within each of two channels \(B,C\). For \(\|a\|_\infty=2\) set \(Q_a=[-4,4]^d\cap\mathbb Z^d\) independently of \(a\). For \(\|a\|_\infty\ge3\) set \(Q_a=a+([-1,1]^d\cap\mathbb Z^d)\). With \(|Q_a|\) denoting cardinality, define
\[
  f_{a,B}(v,m)=\sqrt{\frac{\theta_m}{|Q_a|\mu(v,m)}}\,\mathbf1_{\{v\in Q_a\}},
  \qquad
  f_{a,C}(v,m)=\sqrt{\frac{\theta_m}{|Q_a|\mu(v,m)}}\,
                                      \mathbf1_{\{v+i_m\in Q_a\}}. \tag{TJ16}
\]
These profiles are used on **all** clusters at the specified location. Each has unit \(L^2\) norm, with squared mass \(\theta_m\) on layer \(m\). Each is bounded by \(C\beta^{-\|a\|_\infty/2}\) since the factor \(\beta^{|i_m|}\) pays for the shift in channel \(C\). Only boundedly many slots meet any location. The projection in each of these slots is onto the corresponding profile separately on each layer. Its groups have uniformly bounded diameter, and its row sums are uniformly bounded by the profile ratio on the group.

Use actual coefficients \(\gamma f_{a,B},\gamma f_{a,C}\) with a fixed small \(\gamma>0\). All size-two labels have the same local squared sum over these four slots. Choose \(\gamma\) so small that the residual
\[
           \rho(y)^2=1-\gamma^2\sum_{a=\pm i,\ r=B,C} f_{a,r}(y)^2
                                 \qquad (|i|=2)                  \tag{TJ17}
\]
is at least \(1/2\) everywhere. Define a weight on the **original** lattice by
\[
                        m'(u)=\rho(\Phi(u))^2\mu(\Phi(u)).
\]
Its total is \(1-4\gamma^2\), and ratios at distance \(l\ge1\) are bounded by \(e^{Cl}\) using the bi-Lipschitz map.

### 6.4. The anchored channel

Assign mass \(\delta^{h_j}m'(C)\) to moving cluster \((j,C)\), where \(m'(C)=\sum_{u\in C}m'(u)\). Fill the remaining mass at \(y\) by the head there, of weight \(h(y)\). For fixed small enough \(\delta>0\),
\[
                       \mu(y)/2\le h(y)\le\mu(y).
\]
Indeed a cluster placed at \(y\) has original position \(\Phi^{-1}(y)\) and all points of its cell are within distance \(C(1+h_j)\) of that original position. The ratio bound and the polynomial cell size make its mass at most \(C\delta^{h_j}(1+h_j)^{d+1}e^{Ch_j}\mu(y)\), and occupancy is bounded.

The third channel \(A\) for each high label uses one slot per real mode. At size two take \(g_i=\rho(y)\) on every cluster at \(y\), with projection \(E_*\) averaging at that location. At size three use only the head type \(o\), with type set \(D_i=\{o\}\). At size four or larger take
\[
               D_i=\{j:\ |j|\ge4,\ d_0(i,j)\le1\}
                     \ \cup\ \{o:\ |i|=4\}.
\]
Put \(w_i(j)=|D_i|^{-1/2}\) for \(j\in D_i\), zero otherwise. For sizes at least three define
\[
 g_i(j,C)=w_i(j)\delta^{-h_j/2},\qquad
 g_i(o,y)=w_i(o)\rho(y)\sqrt{\mu(y)/h(y)} .
\]
Each \(g_i\) has squared norm \(1-4\gamma^2\), since summing over each type gives \(w_i(j)^2\sum m'\). Together with the layer channels this normalizes each real mode. The site occupancy of all the slots is bounded by a constant depending on \(d\).

Project onto \(g_i\) separately in each group formed over a coarsest original dyadic cell among its types, taking the head partition as singletons in the original lattice. Every type in \(D_i\) has one or boundedly many cells over that coarsest cell. All their locations are at bounded distances. For a moving center \(i\) this follows by going through the type-\(i\) cell whenever possible. More explicitly, if the center's cell is finer than the coarsest one, some adjacent type is coarsest and connects all the type-\(i\) cells there. Every other cell meets at least one such center cell. A head occurs only at bounded heights, where the displacement bound works directly. The Lipschitz permutation preserves all these bounds. The projection has uniformly bounded row sums by the bounded profile ratios within each group.

For two high labels connected by a measured multiplier, the correction for channel \(A\) is one if both sizes are two. For sizes two and three it is \(\sqrt{\mu(y)/h(y)}\) on the common head, exactly as in (TJ9). For both sizes at least three it is \(\langle w_i,w_j\rangle^{-1}\), finite and uniformly bounded because their type sets have a common element. The corrected profile of either index projects onto the other exactly. Indeed on a group for \(i\), each shared type contributes \(w_i(l)w_j(l)\) times the same \(m'\)-mass of its coarsest cell, while the squared norm of \(g_i\) there equals that mass. This calculation uses the original cell decomposition, not the new point locations.

In channels \(B,C\), match orientations \(a=\pm i,\ a'=\pm j\) with \(\|a-a'\|_\infty\le1\). There is exactly one matching orientation on either side for nonzero low-mode triples between high labels. Use no cross-orientation coupling other than this matching. On the matched slots use correction
\[
                       \frac{\sqrt{|Q_a||Q_{a'}|}}{|Q_a\cap Q_{a'}|}.
\]
The intersection is nonempty by construction. Layerwise inner products of the two profiles on a common layer equal \(\theta_m\) divided by this factor, so (TJ9) holds here too. The norm and correction formulas remain valid if some labels have equal eigenvalues.

### 6.5. Installing the triple moments

Each low slot has profile one and projection \(E_*\). Prescribe the centered orthonormal conditional variables as in §2.4. For three low slots their tensor is exactly the target \(T_{pqr}\). For two low slots and a size-two label it is the target times that slot's actual profile. For one low slot and two high slots use the target times the stated correction on each matched channel, and zero between other channels. Equation (TJ17) is the exact required low return average at every location.

For each unordered triple of high real indices with \(T_{ijk}\ne0\), fix one ordering with \(i\) a smallest label by size, breaking ties consistently including the real sine or cosine index. There are signs such that \(v=\pm j\) and \(v+i=\pm k\), identifying each index with its representative lattice label here. Take the layer \(m=m(i,r)\) for \(r=v\bmod L_i\). At \(y=(v,m)\) use the anchored \(i\)-cluster of channel \(A\) if \(|i|\ge4\), otherwise its head. Call it \(z\). The three slots for \(i\) on \(A\), for orientation \(v\) of \(j\) on \(B\), and for orientation \(v+i\) of \(k\) on \(C\) are all present. Let \(b_{ijk}\) be the product of the factorials of multiplicities of equal **real indices** among the three. Install only on this slot triple the moment
\[
       \frac{T_{ijk}}
         {b_{ijk}\,\pi(z) g_i(z)\,
                  \gamma f_{v,B}(y)\,\gamma f_{v+i,C}(y)} .       \tag{TJ18}
\]
Distinct unordered triples cannot impose conflicting prescriptions since each slot specifies its real index. In the expansion of the global moment exactly \(b_{ijk}\) assignments give this slot triple. Thus (TJ18) yields the required value. Use zero for unprescribed entries.

For a moving anchor, the original cell \(C\) contains the target \(y\) in original lattice coordinates, while \(F_i(C)=\Phi^{-1}(y)\) lies within \(C_d |i|\) of \(y\). Hence \(m'(C)\ge e^{-C(1+|i|)}\mu(y)\) by the ratio bound, using the summand at the original \(y\). It follows that \(\pi(z)/\mu(y)\ge e^{-C(1+|i|)}\), also true for a head. The profile \(g_i(z)\) is bounded below by a positive constant, and by (TJ16) the product of the two layer factors is at least \(c\theta_m/\mu(y)\). Thus the required conditional moment is bounded in absolute value by \(e^{C(1+|i|)}\), using (TJ15). Since \(i\) is a smallest label, the polarized construction of §2.4 gives a uniform finite number of conditional atoms, bounded low variables, and high variables of size at most \(e^{C(1+|j|)}\) at their own label \(j\).

### 6.6. Completing the stochastic family

Use the projections just specified in (TJ12) with true eigenvalues \(Q(i)\) in common heat units. Here \(Q\) is the fixed torus cometric, with the time parameter separated off. All projection rows are nonnegative, uniformly bounded in row sum and finite incidence. Each support lies at bounded jump distance. The scalar channel construction of §2.5 with location weights \(\mu(y)\) therefore applies verbatim. On any positive scalar transition the total relative error is bounded by
\[
                       C\sum_{j\ne0} e^{-s Q(j)+C|j|},
\]
which tends to zero as \(s\to\infty\) by positive definiteness. The same channel proof gives (TJ3), using the local variance identity (TJ17) and the matched projection identities of §6.4. Strictly positive probability encoding of the low modes follows by taking sufficiently small amplitudes. The finite number of clusters and slots per location and the prescribed location measure give separated placement at arbitrary scale with stretched-exponential localization. This proves TG. \(\square\)

The role of locality is visible in the separation between physical position \(v\) and layer \(m\). One layer can move both high labels by a common frequency increment while leaving their fixed difference unchanged. The sparse anchored third label supplies that difference. Paying one layer for every residue is possible because the size of the required third moment depends exponentially only on the smallest label, and its heat attenuation is quadratic in that label's size.

## 7. Finite bands, one scalar and the four-arm boundary

For any fixed \(k\ge1\) the construction of TG can encode all nonzero frequencies through sup norm \(k\), including both quadratures. Use label size \(\lceil\|i\|_\infty/k\rceil\) and graph distance \(\lceil d_0(i,j)/k\rceil\) throughout the assignment of types, layers and low slots. This graph is the signed quotient of the lattice with all increments of sup norm at most \(k\). It has the same growth exponent and its shell counts are \(O_k((1+l)^{d-1})\). Use \(Q_a=[-4k,4k]^d\cap\mathbb Z^d\) at block size two and \(Q_a=a+([-k,k]^d\cap\mathbb Z^d)\) above that. Match orientations at actual sup distance at most \(k\). Opposite orientations cannot both match for a given pair of high labels, since each has actual norm greater than \(k\). The two support cubes intersect whenever matching is required, including at the change from size two to three. In (TJ16) keep the weight \(\theta_m\) proportional to \(b_m\beta^{\|i_m\|_\infty}\) with the actual sup norm. All growth and positivity estimates only change by constants depending on \(k\). This verifies the finite extension.

Consequently for the scalar trigonometric backgrounds of G2 with a sufficiently small nonzero affine probability encoding, in **every** flat dimension \(d\), the minimum for three common-root branches on any nonempty subset of the late ray is \(d+1\), achieved by an irreducible commuting reversible family. A single tick is enough for the matching lower bound of §5. Restricting the construction to one-chain observations gives the same sharp reversible minimum for these scalar backgrounds on the late ray. No claim is made about the unrestricted directed one-chain minimum here.

Four common-root branches are impossible against any countable model for these experiments, including arbitrary tails and unbounded jumps. Every Fourier character is exactly preparable by signed strict future columns at a single tick. For quadratures this follows from the explicit \(L_{\pm i}\), and for the scalar case from G2 and \(K^{1/2}\mathcal U_L1\) being strict columns up to linear combination, with nonzero Fourier multipliers on the basis. Thus the argument at the end of §2.6 applies to all trigonometric polynomials and all \(d\) angles. This gives a sharp comparison between three and four branches at a fixed positive spacing, independently of the time-continuation issue for general smooth observations.

## 8. Why a single positive Markov tick need not admit a jump generator

The construction does not contradict the heat dissipation of [TE](triple-extra.md). There are two separate obstructions at the level of the generator and at the level of the hidden kernel.

**Dissipation for a symmetric jump generator.** Let \(A\) generate a conservative symmetric countable Markov semigroup with Dirichlet form
\[
          \mathcal E_A(g)=\tfrac12\sum_{x,y}c_{xy}|g_x-g_y|^2,
                        \qquad c_{xy}=c_{yx}\ge0 .
\]
Assume the form has this pure jump expression on its full domain. Suppose a real unital isometry \(J\) from a smooth heat space intertwines the continuous semigroups and preserves the cubic products against the reached space, with source bounded reached functions closed under multiplication. For bounded reached \(u\) with bounded \(Ju\), set \(u_t=K_tu,\ g_t=Ju_t,\ B_t=g_t^2-J(u_t^2)\). The cubic condition here is that \(B_t\) be orthogonal to the image for the inputs under consideration. Then
\[
      \frac d{dt}\|B_t\|^2
               =-3\mathcal E_A(B_t)
                   -\tfrac12\sum_{x,y}c_{xy}|g_t(x)-g_t(y)|^4 .
                                                                    \tag{TJ19}
\]
Indeed \(4(a-b)(a^3-b^3)=3(a^2-b^2)^2+(a-b)^4\). Apply this on the hidden side in the derivative of the fourth moment, while the continuum derivative has only the squared-function energy term. Orthogonality in the form follows by semigroup reduction. All expressions are justified for \(t>0\) by spectral smoothing in the operator domain, preservation of the uniform bound, and closure of the form domain under bounded Lipschitz compositions. In particular \(t\mapsto\sum\pi_x g_t(x)^4\) differentiates by the \(L^2\) derivative and the uniform quadratic Taylor remainder bound.

If \(B_0=0\), continuity at zero and (TJ19) force \(B_t=0\) and every edge difference to vanish. Thus \(g_t\) has zero energy and is stationary for every positive time. On a connected continuum, passage to large heat time then forces \(u\) constant. The exact extra term in (TJ19) is absent for an ordinary diffusion target.

**Obstruction already at one tick.** In fact under (TJ1) with any nonconstant smooth source mark on a connected manifold and its bounded site counterpart, a positive semidefinite reversible \(P\) cannot have a positivity-preserving projection onto \(\overline{\operatorname{ran}P}\). To see it, write \(E\) for the projection. Equation (TJ1) implies
\[
               E J=J,\qquad E D_i J=J M_i ,
\]
using dense range of \(K\) and cancellation of \(P\) on \((\ker P)^\perp\). If \(E\) were positive, it would be an averaging projection. Explicitly \(E1=1\) and \(E\) preserves the stationary probability. For any bounded fixed vector \(u\), the nonnegative variance \(E(u^2)-u^2\) has integral zero. Thus \(E(uv)=u E v\) for bounded \(v\), by rowwise Cauchy–Schwarz, and the same identity holds for \(u\in\operatorname{ran}E\) by rowwise zero variance directly in \(L^2\). Hence \(J M_i u=(E D_i1)Ju\) for every reached \(u\). All powers applied to the unit would give equality of the scalar mark law with the law of this site function. Compact moment determinacy contradicts the positive absolutely continuous component of a nonconstant smooth mark, obtained on a submersion chart.

Consequently some fixed matrix entry of \(P^\alpha\) tends to a strictly negative number as \(\alpha\downarrow0\), since the spectral powers converge strongly to \(E\) and on a countable space nonnegative entries would give positivity. In particular these steps cannot be subdivided by their spectral roots into arbitrarily fine Markov ticks. More generally an injective directed hidden step is impossible directly from \(P(D_iJ-JM_i)=0\). This explains the necessity of a nontrivial discarded kernel even where three arms are realized exactly.

## 9. Removing the late-time restriction

**Theorem TU.** The conclusions of TG and §7 hold on **every prescribed ray \(s\ge t_0>0\)**. For any fixed strictly positive finite-alphabet trigonometric experiment, a single irreducible commuting reversible positive semidefinite family in dimension \(d+1\) realizes the complete three-arm table there. In the generating quadrature and scalar G2 cases the minimum equals \(d+1\) already at one tick. No smallness of the already positive continuum likelihoods is required.

The extra work is to keep the low part of each stochastic kernel close to its ordinary positive heat kernel at the shortest time. We give the parameters and conditional-cubature proof. All constants below may depend on the fixed dimension, flat metric and \(t_0\). The large integer \(k\) is the low cutoff in actual sup norm, and \(|i|\) in this section denotes actual sup norm. Take \(k\) larger than twice every measured frequency size.

### 9.1. Uniform geometry and a slowly changing overlap

Use the construction of §§6–7, with height measured in blocks of size \(k\), and the following adjustments. Choose a tolerance \(\zeta>0\) and a large fixed integer \(L\) depending on that tolerance, both **before** increasing \(k\).

* Use cubes \(Q_a\) of radius \(Lk\), centered at zero for block two and at \(a\) otherwise. At a required layer-channel overlap the two centers are at most \(3k\) apart. Thus the corrections of §6.4 are \(1+O_d(1/L)\). Use \(\gamma=\exp(-C_L k)\) with \(C_L\) sufficiently large that on block two every actual layer coefficient is at most \(\zeta\) and \(|1-\rho|\le\zeta\). This is possible by (TJ16) and the cancellation of \(b_m\) in that formula.
* Use the dyadic moving types at block number four and above as before, with heights equal to block number minus three. For block number three take \(w_i=e_o\). For block number \(J\ge4\), let \(\xi_i\) be the normalized indicator of the set of moving types within label distance \(L\) in the block graph. Set
\[
          w_i=\cos\theta_i\,e_o+\sin\theta_i\,\xi_i,
           \qquad \theta_i=\tfrac\pi2\min(1,(J-3)/L).
\]
Use exactly the formula of §6.4 for \(g_i\) with these weights. At neighboring labels the inner product of the \(w\)'s tends uniformly to one as \(L\) increases. Indeed the symmetric difference of their two balls is contained in a fixed-thickness block annulus of cardinality \(O_d(k^d L^{d-1})\), by lifting to signed lattice cubes, while each ball has at least \(c_d k^d L^d\) moving types for large \(L\). The head angles differ by \(O(1/L)\). Take \(L\) large enough that every such overlap correction differs from one by at most \(\zeta\), and likewise for the layer corrections.

* The group projection formula of §6.4 still applies for these larger supports. At a fixed profile, all cell sides are comparable with constants depending only on \(L\). When the head is present heights are bounded in terms of \(L\), so the displacement bound suffices. At large height use paths of at most \(L\) label edges through the center label. For a common original base point \(u\), corresponding positions along these paths are uniformly close. Such paths avoid the core when the center is farther than \(L\) from it. To connect different original points in the coarsest cell, go through a type with that cell, constant throughout the group. These arguments do not require all intermediate path types to belong to the profile support. Orthogonal projection on the positive profile in each such group still corrects the overlaps by the reciprocal inner product of the type vectors.
* Choose the moving weight parameter \(\delta=\delta_0 k^{-d}\) with small fixed \(\delta_0\). The head fraction at each location then differs from one by at most a prescribed small constant independent of \(k\). Indeed for height \(j\), the number of types is \(O_d(k^d(1+j)^{d-1})\); for each type only boundedly many cells can be placed at one location by displacement relative to their side. Their unscaled masses relative to location are bounded by \(C(1+j)^{d+1}e^{Cj}\). The displacement bound in S §3 is independent of the core size, and the bi-Lipschitz constants of the permutation can be taken independent of \(k\) by reserving target spacing proportional to the **block** size. Thus the constants in this estimate are uniform. Choose \(\delta_0\) so the size-two to size-three correction differs from one by at most \(\zeta\).

The number of active slots at any cluster is \(O_{d,L}(k^d)\), by the block ball counts and the layer cubes. Every projection row sum is bounded by \(e^{C_L k}\). In detail, for anchored groups the ratio between active profile values is bounded by a fixed power of \(k\) using heights differing by at most \(2L\) and the weights just chosen. Near the head the nonzero trigonometric mixing factors are bounded below at fixed \(L\). The ratio on layer groups is at most \(e^{C_L k}\) by their diameter. Hence the scalar channel \(B_0\) of §2.5 can be chosen to dominate each high projection with factor at most \(e^{C_L k}\). Use \(B_0\) itself for every low channel, **not just** \(E_*\). It still acts correctly because the summed squared profiles on block two equal one pointwise on every cluster by (TJ17).

The largest required conditional high-only moment in (TJ18) is at most \(e^{C_L |i|}\) for a smallest actual label \(i\). To verify uniformity, a reserved layer at block size \(l\) now has \(m\le C k^d(1+l)^{2d+1}\), since there are \(O_d(k^d(1+l)^{d-1})\) labels at that block and the residue widths are proportional to \(l\). Thus \(\theta_m\ge e^{-C|i|}\), since \(k^{d/(2d+1)}(1+l)=O(|i|)\) for high labels and the layer weight uses actual \(|i|\). The cost \(\delta^{-l}\) is at most \(e^{C|i|}\), as are \(\gamma^{-2}\) and the layer cube cardinalities. At a moving anchor the active type weight is at least \(c_L k^{-d/2}\), because the taper is already positive at block four. Combining with the anchor mass estimate of §6.5 proves the uniform claim.

### 9.2. A correction that keeps the small Fourier slots accurate

At a cluster denote by \(T^*_{ijk}\) the required conditional third tensor from §6.5, with the adjusted overlaps. Here the indices include the active slot choices. A **small** slot has actual frequency size at most \(k/2\). We claim the tensor can be realized by centered orthonormal real variables \(A_i\), with a common torus coordinate \(x\) for each outcome and
\[
 \begin{array}{ll}
    |A_i-\phi_i(x)|\le C_d\varepsilon(1+|i|)^{d+2}
                                          & (|i|\le k/2),\\
    |A_i|\le \exp(C_{L,\varepsilon}|i|)   & (|i|> k/2).
 \end{array}                                                     \tag{TJ20}
\]
The small-slot constant is independent of the tolerance and \(L\).

Use independent uniform torus \(x\) and two independent uniform angles \(\psi_B,\psi_C\). For the low and anchored slots use \(F_i=\phi_i(x)\). For a layer slot of a mode with representative \(i\) and orientation \(\sigma i\), \(\sigma=\pm1\), use the same normalized sine or cosine but with phase \(i\cdot x+\sigma\psi_r\) for \(r=B,C\). These form a centered orthonormal list by Fourier orthogonality in the extended torus. Their third tensor \(T^0\) with three low modes is exact. With two low slots and one high slot it gives the circle or torus coefficient for the anchored slot and zero for the layer slots. With a low slot \(p\) and two high slots it gives the target torus coefficient exactly on the matched channels and zero otherwise, before the overlap correction. Indeed a signed frequency relation between the three actual labels survives phase averaging precisely when the two extra phases cancel. For high labels the relative signs of their frequencies are unique when a low frequency closes the relation, since opposite orientations cannot both match. Thus the two conjugate Fourier terms survive or disappear together.

Take \(0<\varepsilon<1/8\) and set
\[
   a=\frac{(1+\varepsilon^2)^{3/2}-1}{3\varepsilon^2},
    \qquad
   \kappa=\frac{\varepsilon^3(1-a)^{3/2}}{(1+\varepsilon^2)^{3/2}} .
\]
For a fair sign \(Z\), independent of the preceding coordinates, and a further independent centered vector \(V\) of identity covariance, put
\[
                  A_i=\frac{(1+\varepsilon\sqrt a\, Z)F_i
                                    +\varepsilon\sqrt{1-a}\,V_i}
                                   {\sqrt{1+\varepsilon^2}}.
\]
These variables are centered orthonormal, and their third tensor is \(T^0+\kappa\,\mathbb E V^{\otimes3}\). We need the residual tensor \(R=(T^*-T^0)/\kappa\).

Any nonzero residual entry involving a small slot \(p\) has its other two slots **both larger than \(k/2\)**. Two small frequencies cannot reach a high one, and all low-only triples already agree. For each fixed such \(p\), the symmetric matrix \(R_{pij}\) on larger slots has absolute row sums at most \(C_d\zeta/\kappa\). The entry bound follows from the overlap tolerance and the block-two profile estimates. In each row, adding or subtracting the fixed frequency \(p\) gives only a bounded number of possible columns, including the finite real and orientation choices. Choose \(\zeta\) after \(\varepsilon\) so that every such matrix has row bound less than \(1/2\).

Use \(r_p=C_d'(1+|p|)^{d+2}\), with \(C_d'\) so large that \(\sum_{p\ {\rm small}}1/r_p\le1/4\). For each small \(p\) let \(V_p\) take \(\pm r_p\) with probabilities \(1/(2r_p^2)\) each and zero otherwise, independently. Give the larger slots a centered contribution
\[
          \sqrt{r_p}\,\mathbf1_{\{V_p\ne0\}}
               (I+\operatorname{sgn}(V_p) R_{p\cdot\cdot})^{1/2}
                                       \sigma^{(p)}
\]
from this \(p\), using independent vectors of fair signs. The square root exists, with uniformly bounded absolute row sums by the binomial expansion. This contribution has unconditional covariance \(I/r_p\) and vanishing own third moments. Its second moments paired with \(V_p\) give exactly \(R_{pij}\). Mixed third moments involving two small slots vanish. Sum the independent contributions, leaving at least \(3I/4\) of the large-slot covariance available.

Finally realize the desired remaining tensor on larger slots only by the independent polarization construction of §2.4. The number of slots is now \(O_{d,L}(k^d)\), so the number of cube terms is polynomial in \(k\). The common variance scale on these cubes can be chosen inverse polynomial in \(k\), leaving a positive covariance remainder for symmetric signs. The coefficients involving only larger slots are at most \(e^{C_{L,\varepsilon}|i|}\) for each involved slot \(i\), by the smallest-index estimate in §9.1. All polynomial losses are absorbed into this bound since \(|i|>k/2\). This proves (TJ20), including its uniform small-slot constant. All conditional outcomes can be finite. In the torus and angle variables take any finite positive cubature reproducing these first three moments, by finite-dimensional convexity on their compact domain. All signs and rare variables already have finite support.

### 9.3. Positivity and the choice of constants

Apply (TJ12) with the true energies \(Q(i)\), low projections \(B_0\), and these variables. As noted above the low coefficients returning from block two are constant at each cluster when summed over the slots, so the proof of (TJ3) is unchanged. All other projections and overlap corrections have exactly the same identities. For each positive scalar transition divide by its entry and the destination conditional mass. The ratio is the sum of one, the full low contribution with its true heat weights, and the high contribution with the indicated projection-to-scalar entry ratios. Compare with the full flat heat kernel at the two outcomes' torus coordinates \(x,y\). This kernel has a positive uniform minimum for \(s\ge t_0\), by strict positivity at \(t_0\) and averaging at the additional time.

For the small slots the comparison costs at most
\[
              C_d\varepsilon\sum_{i\ne0}
                       (1+|i|)^{2d+4}e^{-t_0 Q(i)}
\]
by (TJ20). First choose \(\varepsilon\) making this less than one quarter of the minimum. Also require the site versions of the actual finite likelihoods, formed by the same Fourier combinations of the low variables, to remain positive by their fixed positive margin and the first estimate of (TJ20). Their sum is identically one by the original linear relation. Then choose \(\zeta,L\) and the fixed profile constants as above. The remaining true and actual terms together cost at most
\[
                  C\sum_{|i|>k/2}
                           \exp(-t_0 Q(i)+C'_{L,\varepsilon}|i|).
\]
This uses the domination factor \(e^{C_L k}\) for the high projections and the bounded number of orientation channels per individual real mode. There is no factor from the number of atoms in a cluster. The displayed quantity tends to zero as \(k\to\infty\). Fix one \(k\) with this cost below one quarter of the minimum and with all measured modes small. Hence every transition ratio is positive, indeed uniformly bounded below. The remaining conclusions follow from the same direct-sum channel and spacing arguments as in §6. This proves TU. \(\square\)

For clarity, TU permits any positive lower bound on the measured gaps but does not extend one fixed construction to gaps tending to zero. The hidden family intertwines the physical heat action on the observed columns. It need not form a semigroup on the discarded coordinates, and §8 explains why this distinction is essential.
