# Reversible attainment of both three-branch exponents

Use the three-arm comparison of [CT](triple-tail.md) and [TJ, TG, TU](triple-jumps.md). Each branch starts after a strictly positive heat gap. We use ordinary heat on an arbitrary flat \(d\)-torus in its lattice basis with signed characters \(e_n\) and eigenvalues \(Q(n)\) for a positive definite quadratic form. In this note \(|\cdot|\) denotes the sup norm on lattice vectors unless specified otherwise.

**Main conclusion, TR+.** On every prescribed ray \(s\ge t_0>0\), the dimension and mass-count optima hold together in one **reversible** model. A fixed strictly positive trigonometric probability encoding supplying the generating quadratures is allowed. The lower bounds in dimension \(d+1\) already hold at each single positive tick. Sections 1–6 give the simpler late-ray argument, §7 removes both the late-time and weak-encoding restrictions, and §8 checks the directed comparison and lower bounds.

**Theorem TR.** There is a countable stationary model for the generating coordinate quadratures, weakly encoded by strictly positive site probabilities, matching the complete three-branch laws on a sufficiently late ray. It has all the following properties simultaneously.
\[
 \begin{gathered}
  \text{separated placement in }d+1\text{ dimensions with bounded jumps},\\
   \text{irreducible commuting positive semidefinite reversible steps},
       \qquad N_\pi(e^{-u})\asymp u^{2d/3}.
 \end{gathered}                                                     \tag{TR1}
\]
The step family and the bounded site marks are independent of the individual time on that ray. The two exponents are sharp there by TT and CT. The construction below works in every dimension, including one. It avoids a directed destination readout by giving all three channels constant squared norms on their respective groups of partners.

## 1. A sparse set of origins, with dense triple incidences

Use \(Y=\mathbb Z^d\times\mathbb Z\) for locations \((v,m)\). Only the primary channels below use reserved layers. A positive dyadic number \(M=2,4,8,\ldots\) corresponds to the smallest signed frequency in a triple. Let \(L=64M\). Reserve \(L^d\) layers
\[
                             L^d\le m<2L^d .
\]
These intervals are disjoint, including for \(d=1\). In this interval choose an enumeration \(l_m\) of the residues modulo \(L\) in all \(d\) coordinates, with consecutive representatives at distance one. Use a back-and-forth ordering of the rows of the integer cube, inductively reversing the preceding order on alternate slices. Define the origins
\[
             \mathcal O=\{(u,m):m\text{ reserved},\
                                       u\equiv l_m\pmod L\}.
\]
At a fixed layer they are \(L\)-separated.

Use high signed labels of size \(|n|\ge2\). For every ordered signed incidence \(a+b=c\) with \(2\le |a|\le |b|\le |c|\), choose \(M\le |a|<2M\), put \(u=b-a\), and use the reserved layer for \(u\bmod L\). Then
\[
                      b=u+a,\qquad c=u+2a .                     \tag{TR2}
\]
The three channel nodes will be located together at \((b,m)\). For fixed \(m\), the targets for \(b\) determine \(u,a\) uniquely since \(|b-u|<2M\). The same is true for \(c\) by \(|c-u|<4M\). This is why the second grid can contract by a factor two without any division assumption on lattice labels. The first grid has only one origin per large cube in each layer. The small motion \(n\mapsto u+n\) is injective on that cube. At much larger labels we must merge those origins to keep bounded occupancy.

## 2. The first channel and its delayed merging

For every high signed type \(n\) give an origin in the \(M\)-band an integer height
\[
 h(n,M)=
 \begin{cases}
       1 & |n|\le 2M,\\
       2(|n|-2M)&2M<|n|<4M,\\
       |n| & |n|\ge4M .
 \end{cases}                                                       \tag{TR3}
\]
It changes by at most two under a unit type step. Use the aligned dyadic cube of side \(2^{\lfloor\log_2 h\rfloor}\) in \(Y\) containing the origin and keep its intersection with \(\mathcal O\). For each fixed \(n\) these nonempty cubes give a partition of the origins. Indeed whenever a height in a band differs from the common value \(|n|\), both its cell side and the ordinary \(|n|\)-cell side are at most \(4M\). Such cells stay inside that layer band by the dyadic alignment of the endpoints. All other bands use the ordinary partition, allowing the larger ordinary cells to meet more than one such band. Write \(C\) for the original cube also when only its origins are counted.

A node is \((n,C)\). Join nodes on adjacent signed types when their cells have a common origin. The seed is the interpolated center in [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) at height \(h\), plus \((n,0)\). Use the center of a singleton equal to the lattice point itself. Interpolation from a center to its dyadic parent makes the seed Lipschitz along every edge, because for the shared origin the two heights differ by at most two. Its displacement from \((u+n,m)\) is \(O(h)\) for every \((u,m)\in C\). Use the 1-Lipschitz height \(\lceil h/2\rceil\) in [PA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/placement_anchored.md).

**Packing check.** A radius-\(R\) graph ball starting at height much greater than \(R\) contains \(O((1+R)^d)\) nodes. The type count has this bound and the dyadic side lengths are comparable. Intersecting cubes are nested, and the whole path stays in a cube of one common larger comparable dyadic side. Thus there are boundedly many cells for each type.

We verify the seed count at heights comparable with \(R\ge1\) in a spatial cube of side \(R\). The heights \(h\) themselves are then between fixed positive multiples of \(R\). For \(|n|\le C R\) there are \(O(R^d)\) types and only boundedly many cubes for each, by comparable sides and the seed displacement. Otherwise, taking \(C\) large, the origins in question are from bands with \(M\gg R\) and \(|n|\le4M\). Their layer coordinates belong to an interval of length \(O(R)\) about the given spatial cube. Only boundedly many such large bands can be involved. Within each, the representatives \(l_m\) vary by \(O(R)\) on this interval. The relevant \(u\)'s are within \(4M+O(R)\) of the horizontal cube and hence are contained in boundedly many boxes of side \(O(R)\), by their residue rule. Since \(u+n\) is within \(O(R)\) of the same spatial cube, the possible \(n\)'s lie in boundedly many boxes of side \(O(R)\) as well. Each such type again uses boundedly many cubes. This proves the annular bound \(O(R^d)\), with no hidden logarithmic loss from the large bands.

PA with exponent \(d<d+1\) gives actual integer positions of bounded occupancy and bounded edge distances. Its uniform anchor estimate is at most \(\lceil h/2\rceil/2\) in sup norm. Consequently when \(h=1\) the position is **exactly** \((u+n,m)\) by integrality. This gives the prescribed first-channel positions at every target (TR2).


## 3. The two layer grids and their shared masses

Use constants \(\lambda,b_0,D>0\) with \(D>2b_0\). Give each origin an unnormalized mass
\[
                 \nu(u,m)=e^{-b_0 M^3-\lambda|u|^3}
\]
and write \(\nu(C)\) for the sum over origins in the cube. At the first-channel node of type \(n\) give the cluster the mass
\[
                         w_n \nu(C),\qquad w_n=e^{-D|n|^3}.
\]
These masses sum finitely. On each reserved layer set \(\theta_m=e^{-b_0 M^3}\).

The second and third channels, named \(B,C\) respectively, each have one node for every high signed type \(n\) on every reserved layer. For \(B\) use location \((n,m)\). For \(C\) replace \(n\) inside the ball \(|n-u|\le4M\) about any origin by \(u+(n-u)/2\), returning to the identity outside \(|n-u|\le8M\). To specify the interpolation, replace the radius \(r\) in the sup norm by \(r/2\) up to \(4M\), interpolate linearly from \(2M\) to \(8M\) on the next interval, and use \(r\) beyond. The radial map and inverse have uniform Lipschitz constants, by the bounds on slopes and ratios to \(r\). The balls are disjoint with uniform separation relative to radius. Round the resulting positions to the nearest lattice point. This gives bounded occupancy and bounded step distances, and sends \(c=u+2a\) exactly to \(u+a\) on (TR2).

Each layer node has unnormalized mass
\[
                   \theta_m e^{-H_{q,m}(n)},\qquad q=B,C .
\]
Set \(s_B=1,\ s_C=2\). Outside the balls \(|n-u|<8M\) put \(H_{q,m}(n)=\lambda|n|^3\). Inside one of these balls interpolate by
\[
 H_{q,m}(n)= (1-\chi)\lambda |n|^3+
       \chi\left(\lambda|u|^3+D|n-u|^3/s_q^3\right).
\]
Here \(\chi\) is the product of two piecewise linear cutoffs. The first is one for \(|n-u|\le4M\) and zero from \(8M\) onward. The second is zero through \(|n|\le M/2\) and one for \(|n|\ge M\). Both are between zero and one.

There are constants independent of layer and label such that
\[
       c |n|^3\le H_{q,m}(n)\le C |n|^3,\qquad
       |H_{q,m}(n)-H_{q,m}(n')|
                       \le C(1+|n|)^2\quad(|n-n'|\le C_0).        \tag{TR4}
\]
The lower bound follows by the triangle inequality. For the upper bound, an active cutoff forces \(|n|\ge M/2\), and \(|u|\le |n|+8M\). On a changing cutoff the difference between the two cubic expressions is \(O(M|n|^2)\), while the cutoff has Lipschitz constant \(O(1/M)\). Both cubic terms themselves have derivatives \(O(|n|^2)\) there, interpreted almost everywhere along segments. This proves the last bound for any fixed \(C_0\).

At every target of (TR2), both layer exponents are exactly \(\lambda|u|^3+D|a|^3\). Identify the three designated nodes as **one** cluster, counted only once in the mass distribution. Their prescribed masses agree. All other nodes give separate clusters, even when their locations coincide. A target node is identified only within its own triple of nodes, since a designated \(B\) or \(C\) node determines \(u,a\), while the designated first node is a singleton. The conditional slots of distinct channels on a shared cluster remain separate.

Multiply all these cluster masses by one small common \(\delta>0\), to be fixed below. Let
\[
                     V_0=\sum_{\mathcal O}\nu(u,m),\qquad
                     V_1=\sum_{m\ {\rm reserved}}\theta_m .
\]
These are finite and positive. There is a normalized location weight
\[
                 \mu(v,m)=c_* e^{-c_1(|v|^3+|m|^{3/d})}         \tag{TR5}
\]
on **all** of \(Y\) such that the total of the three-channel clusters placed at a location is at most \(\mu(v,m)/4\). First choose \(c_1>0\) small, then choose \(\delta\) small. For the first nodes, the displacement bound gives \(|v|\le |u|+C|n|\) and \(|m_{\rm actual}|\le |m|+C|n|\) for every contributing origin. The dyadic cell size costs at most a polynomial in \(|n|\). Their masses therefore admit a uniform multiple of (TR5) before \(\delta\). For either layer grid, \(|v|\le |n|+8M+1\) and \(|m|^{1/d}\asymp M\), so (TR4) suffices. Bounded occupancy completes the proof.


## 4. Orthonormal profiles and the overlap correction

For each unordered nonzero frequency pair use the two actual real indices of [TG](triple-jumps.md), the normalized cosine and sine. Call size-one indices low. At each assigned cluster put the following **primary** slots. Each high real index has the two signed orientations \(a\) and \(-a\) in each of \(A,B,C\). Both orientations have the same real basis function, regardless of sine parity. The signs specify routing only. Let
\[
     D_a=\begin{cases}
             \{n:|n|=2\} & |a|=2,\\
             \{n:|n|\ge2,\ |n-a|\le1\} & |a|\ge3 ,
          \end{cases}
      \qquad u_a=|D_a|^{-1/2}{\bf1}_{D_a}.
\]
On nodes of type \(n\) in the indicated channel use profiles
\[
     \alpha_{a,A}=\gamma u_a(n)/\sqrt{w_n},\qquad
     \alpha_{a,q}=\gamma u_a(n)e^{H_{q,m}(n)/2}\quad(q=B,C).     \tag{TR6}
\]
Here \(\gamma>0\) will be sufficiently small. Only nonzero slots are present. Each cluster has boundedly many of them. Their individual squared masses after summation over the respective channel are \(\delta\gamma^2 V_0\) or \(\delta\gamma^2 V_1\) respectively. Thus each actual high index has total primary squared mass \(S_0=2\delta\gamma^2(V_0+2 V_1)\), including the two orientations, independently of its label.

For \(B,C\), project onto a given profile within each layer. For \(A\), partition the origins into the coarsest cubes appearing among its types \(D_a\). These are the inclusion-maximal cubes, disjoint by dyadic nesting. Group all nodes of its types lying in such a maximal cube and project onto the profile in that group. Every type partitions the origins of the maximal cube since none of its cells can be a strict superset of that cube. The groups have bounded spatial diameters. For fixed types in the support their heights at a common origin differ by a fixed bounded amount. Hence each maximal cube contains only boundedly many subcells of each type. For the diameter, a node and the node of the maximal cube share an origin and their types lie at bounded signed lattice distance. For large labels connect through the center type \(a\) along edges sharing this same origin. For bounded labels the direct displacement estimate suffices. The signed nodes used for the two orientations are independent slots even when their supports agree.

For a nonzero low-high-high integral \(T_{pij}\), match the two high orientations \(a,a'\) of the indicated indices with \(|a-a'|\le1\). Such a matching is unique on each side as in TG. Within each primary channel correct the conditional moment on the matched pair by the factor
\[
                         \langle u_a,u_{a'}\rangle^{-1}.
\]
It is bounded since the two type sets intersect. For a layer the matched-profile inner product is \(\delta\gamma^2\theta_m \langle u_a,u_{a'}\rangle\). For a maximal-cube group over \(C_*\) it is \(\delta\gamma^2\nu(C_*)\langle u_a,u_{a'}\rangle\), by additivity of the origin masses on the shared types. The squared norm on the same group replaces the inner product of \(u\)'s by one. Thus projecting either corrected neighbor onto the other gives precisely its own profile. In this computation the grouping is that of the **output** slot. There is no need that the two group partitions be the same.

The primary profiles have ratios at most \(Ce^{C|a|^2}\) within a projection group, by the cubic differences in \(w_n\) and (TR4). For size two all their entries are uniformly bounded even when the layer is remote. The pointwise sum of primary squared profiles for each given size-two actual index is the same for every such index by the first line of \(D_a\).

## 5. The auxiliary channel

Complete the masses to (TR5), using the following version of [TG §6.4](triple-jumps.md). At every location \(y\) define
\[
   \rho(y)^2=1-\frac{1}{\mu_y}
         \sum_{z\ {\rm primary\ at}\ y}\pi_z
            \sum_{\text{primary slots of }i}\alpha^2 ,
                        \qquad |i|=2 ,
\]
where \(\pi_z\) is the primary cluster mass. The sum is independent of \(i\). Take \(\gamma\) sufficiently small that \(\rho^2\ge1/2\) everywhere. Use \(\mu'_y=\rho(y)^2\mu_y\), of total mass \(1-S_0\), on the original auxiliary lattice.

Use moving types \(j\) of actual size at least four in the quotient label graph of TG, at height \(h=|j|-3\) and ordinary dyadic cell side \(2^{\lfloor\log_2h\rfloor}\). Given the interpolated center \(z=(v,m)\) of S §3, use the soft threshold in (CT12) on \(v\) in the **sup norm**, and on \(m\) separately, moving inward by \(D_0h\) in each, or to zero. The map \(v\mapsto(1-D_0h/|v|)_+v\) is uniformly Lipschitz at fixed cutoff, by the triangle inequality, and 1-Lipschitz in the cutoff. This placement meets PA1 by the ordinary cell counts of S §3, since the displacement is \(O(h)\). The integer output is within \(h/2\) of the new seed. Taking \(D_0\) larger than the center displacement constant plus one gives at the actual location \(y'\), for each \(y\) in the original cell,
\[
              |v'|^3+|m'|^{3/d}
                 \le |v|^3+|m|^{3/d}+C(h^3+h^{3/d}).
\]
Indeed each norm is no larger than the original one or at most a fixed multiple of \(h\). This works also in dimension one, since (TR5) has separate costs.

Give the moving cluster \((j,C)\) mass \(w'_h\mu'(C)\) with \(w'_h=e^{-D_1h^3}\). Taking \(D_1\) sufficiently large limits the total moving mass to \(\mu_{y'}/4\) at each actual location by bounded occupancy and polynomial cell sizes. At each location put the remaining mass on a head, of mass \(h_y\ge\mu_y/2\). The total at \(y\) is now exactly \(\mu_y\).

For size two the additional slot has profile \(\rho(y)\) on **all** clusters at that location, and projection \(E_*\) averaging at the location. For higher labels use one auxiliary slot per actual real index. Use only the head for size three. For sizes at least four take the moving types within quotient distance one of the label, plus the head type for size four. Write \(\xi_i\) for the normalized indicator of this type set. At a moving cluster of type \(j\) the profile is \(\xi_i(j)/\sqrt{w'_{h_j}}\) and at a head it is \(\xi_i(o)\sqrt{\mu'_y/h_y}\). Group by coarsest original dyadic cell as in TG and project onto the profile there. The squared mass of every auxiliary profile is \(1-S_0\) by cell additivity. The correction on the auxiliary pair is one when both sizes are two, \(\sqrt{\mu_y/h_y}\) on the common head for sizes two and three, and \(\langle\xi_i,\xi_j\rangle^{-1}\) for sizes at least three. The same two-sided projection calculation as in §4 is valid, using \(\mu'\) in the coarsest-cell formula. The size-two to size-three rule follows by substituting the head profile and averaging with \(E_*\) in the reverse direction. Projection groups have bounded diameters by the usual cell paths of TG, and ratios are at most \(Ce^{C|i|^2}\).

The low indices have a single profile one on every cluster and projection \(E_*\). The averaged squared sum of the high profiles at size two, after this location averaging, equals exactly one. This is the required low return condition.


## 6. The three conditional moments and stochastic steps

At each cluster use centered orthonormal real variables, one per active slot. Put \(U1=1\), and let \(U\phi_i\) be the sum of the slot variables of the real index \(i\) multiplied by their actual profiles. Orthogonality and §§4–5 give a global isometry in the stationary mass. With \(T_{ijk}=\int\phi_i\phi_j\phi_k\), prescribe the target conditional tensor for all-low triples. For two lows and one size-two slot use \(T_{ijk}\) times its profile. For one low and a high pair use \(T_{ijk}\) times the indicated correction on each matched channel. Set all other entries with a low slot to zero.

For an unordered triple of high actual indices with \(T_{ijk}\ne0\), choose one ordering and signs as in (TR2). This is possible because the Fourier integral requires a signed relation. At its unique shared cluster use only the three designated slots of types \(a,b,c\) in channels \(A,B,C\). Prescribe
\[
                     \frac{T_{ijk}}{b_{ijk}\,\pi_z\,
                                   \alpha_{a,A}\alpha_{b,B}\alpha_{c,C}},
\]
where \(b_{ijk}\) is the product of factorials of the multiplicities of equal actual indices. All other entries for this triple are zero. Such assignments do not conflict because the slots determine the real indices. At this location
\[
        \pi_z\alpha_{a,A}\alpha_{b,B}\alpha_{c,C}
          =\frac{\delta\gamma^3}
                     {\sqrt{|D_a||D_b||D_c|}}\,
                     e^{-b_0 M^3+D|a|^3/2} .                    \tag{TR7}
\]
In particular the denominator is bounded away from zero, including for repeated indices. This is the purpose of sparse origins. The cost of the common layer is controlled by the smallest frequency. All conditional third moments are uniformly bounded. The independent cube polarization in [TP §2.4](triple-jumps.md) realizes them with uniformly bounded coordinates and a uniformly bounded finite number of atoms per cluster. Integration gives the desired global triple tensor. In the high case each selected slot triple appears exactly \(b_{ijk}\) times. The low cases follow from the profile identities already checked.

Use the reversible orthogonal direct sum of (TJ12). On the conditional mean channel take one scalar stochastic operator \(B_0\) on clusters as follows. Each projection onto a positive profile in a finite group has nonnegative entries and row sums bounded by the largest profile ratio in that group. Each cluster meets boundedly many slots. Multiply each projection in the sum for the scalar operator by \(c e^{-C_2 |i|^2}\) with \(C_2\) sufficiently large and \(c>0\) small. The sum has row sums at most one. Fill deficits on the diagonal. Average this positive semidefinite Markov operator with the identity and the lift of a lazy Metropolis walk between adjacent lattice locations with masses \(\mu\) and destination conditional cluster probabilities. Take equal positive coefficients on the three operators. The lift uses conditional averaging at the source as well, so preserves positive semidefiniteness. This gives a reversible positive semidefinite \(B_0\) dominating each slot projection entrywise up to \(Ce^{C_2 |i|^2}\).

On the slot coordinates use their orthogonal projections multiplied by \(e^{-sQ(i)}\), and put zero on the remaining conditional coordinates. These self-adjoint operators commute for all \(s\), preserve the unit and are positive semidefinite. After division by the destination conditional mass and the scalar transition, the sum of the nonconstant corrections is bounded absolutely by
\[
                     C\sum_{i\ne0} e^{-sQ(i)+C_2|i|^2}.
\]
This tends to zero on a late ray by strict positive definiteness of \(Q\). Outside the scalar support there is no correction. Thus the transitions are nonnegative and retain every scalar edge. This proves irreducibility and aperiodicity, and bounded jumps follow from the group diameter bounds. A single rescaling after splitting the boundedly many atoms per location gives any prescribed positive minimum separation.

For completeness, if \(p\) is a low mode, the mean and slot comparisons give
\[
              P_s U=U K_s,\qquad P_s M_{U\phi_p} U
                                           =U K_s M_{\phi_p}.
\]
Indeed the conditional mean of \((U\phi_p)(U\phi_i)\) is \(\mathbf1_{\{p=i\}}\), and each profile correction on the target projection is exactly the one in §§4–5. In the high-to-low case the sum of squared profiles at size two is averaged at the location by \(E_*\). These are the same computations as (TJ3). Take sufficiently weak probability combinations of the low images, which are uniformly bounded. Every strict-future column is intertwined by induction, and all products of up to three such columns integrate correctly by the global moments. Finally (TR5) puts mass at least \(1-e^{-u}\) in a box \(|v|\le C u^{1/3},\ |m|\le C u^{d/3}\) for large \(u\). This proves the upper estimate with \(O(u^{2d/3})\) sites. CT gives the reverse estimate. This proves TR.


## 7. Every prescribed positive ray, without rescaling the given probabilities

**Theorem TR+.** The same simultaneous optima in (TR1) hold for the generating quadratures on **any prescribed ray \(s\ge t_0>0\)**, with any strictly positive trigonometric probability encoding that supplies them linearly. More generally the upper construction works on such a ray for any strictly positive finite trigonometric probability alphabet. In the latter generality we assert only the upper bounds unless a separate lower-bound test applies. One model is chosen for the entire prescribed ray.

We use the small-character adjustment of [TU §9.2](triple-jumps.md) with three independent phase shifts. We detail the parameter bounds, since the cubic tails and the additional primary clusters require changes to the location normalization.

### 7.1. Scaled masses with the same spatial layout

Fix a tolerance \(\zeta>0\) and then an integer \(L_0\ge10\) large in terms of \(\zeta,d\). These will be chosen before an integer \(k\) that tends to infinity. Low labels now have \(1\le |i|\le k\), and a high label has \(|i|>k\). Use all **signed grid types** \(n\in\mathbb Z^d\), including zero and the low types, for each primary grid in §§1–3. These are only spatial types, not new high mode labels. The same PA argument works unchanged. The heights of Theorem TR and all anchor displacements have no \(k\)-dependence. Identify the three prescribed primary nodes for every target (TR2) with \(|a|\ge2\) as before. This layout is fixed even as the division into low and high indices changes.

Divide the exponents in the definitions of \(\nu,w_n,\theta_m,H_{q,m}\) by \(k^2\). Also divide the exponent of the normalized location mass (TR5) by \(k^2\). One can take a small fixed \(c_1>0\) there and a common prefactor \(\delta\) on all primary masses equal to an inverse polynomial in \(k\), times a sufficiently small constant, so the primary clusters use at most \(\zeta\mu_y/20\) at each location. To see this the unnormalized primary masses are bounded by
\[
     C (1+|n|)^{d+1}
       \exp[-c(|n|^3+|v|^3+|m|^{3/d})/k^2]
\]
at an actual location \(y=(v,m)\), using the displacement in §2 and (TR4). The normalizing sum for the location weights is polynomially bounded by ordinary one-dimensional sums or integration. Take \(c_1<c\) and absorb the remaining polynomial in \(|n|\) by a polynomial in \(k\) times the spare exponential. Occupancy is bounded independently of \(k\). The totals \(V_0,V_1\) of §3 are polynomially bounded in \(k\) as well.

For a high signed label \(a\), use the full cube \(D_a\) of integer radius \(L_0 k\) centered at zero if \(|a|\le2k\), and at \(a\) otherwise. Keep (TR6) with \(u_a\) the normalized indicator. For two high labels matched by a low increment of size at most \(k\), the center displacement is at most \(3k\). Thus every primary overlap correction differs from one by \(O_d(1/L_0)\). The first-channel groups of §4 are still finite of bounded diameter for each fixed \(k,L_0\). Indeed every type in the cube is within \(O_d(L_0k)\) unit type steps of any other. The analogous graph path through an origin connects their assigned nodes. At small heights relative to the type diameter this also follows from the direct anchor bound. For the other two channels this is immediate from their uniformly Lipschitz grids.

Choose \(\gamma=e^{-C_{L_0}k}\) with fixed \(C_{L_0}\) large enough. For every high label of size at most \(2k\), all primary slot amplitudes are at most \(\zeta/20\), by (TR4) and the divided exponents with the enlarged cubes. The total primary squared mass remains independent of the actual high label. The lower bound on the cubic denominator (TR7) now becomes
\[
                 \pi_z\alpha_{a,A}\alpha_{b,B}\alpha_{c,C}
                                    \ge e^{-C'_{L_0,\zeta} k}
\]
because \(D>2b_0\), and the cardinality and \(\delta\) losses are polynomial. This bound is independent of how large the other frequencies are.

### 7.2. A pointwise variance identity

For a size-two block index, meaning \(k<|i|\le 2k\), define \(\rho_z^2\) at each primary cluster as one minus the sum of the squares of its primary amplitudes for \(i\), including both orientations and all channels. The value is independent of the index by the common cube. Set \(\rho_z=1\) at every nonprimary cluster. The positive roots \(\rho_z\) are uniformly close to one. Define
\[
  \mu'_y=\mu_y-\sum_{z\ {\rm primary\ at}\ y}\pi_z(1-\rho_z^2).
\]
After installing the head and auxiliary masses this is exactly the total of \(\pi_z\rho_z^2\) at the location. Its global sum is the common missing squared norm of the high labels.

For the auxiliary grid take one quotient type for each \(\{n,-n\}\) in \(\mathbb Z^d\), including zero, with height \(h=1+|n|\). Use the shifted PA placement of §5 and the original dyadic cells at these heights. Give such a node mass \(w'_h\mu'(C)\) with
\[
                    w'_h=\delta' e^{-D_1 h^3/k^2}.
\]
One fixed large \(D_1\) and an inverse polynomial \(\delta'\) times a sufficiently small constant make the total at each point at most \(\zeta\mu_y/20\) by the estimate of §5, including when \(d=1\). The remaining head at \(y\) has mass \(h_y\ge(1-\zeta/10)\mu_y\).

For block two use the auxiliary profile \(\rho_z\) at every cluster, projecting onto it separately at each location. For other high indices let \(o\) denote the head type, and use the normalized vector
\[
       w_i=\cos\vartheta_i\,e_o+\sin\vartheta_i\,\xi_i,\qquad
       \vartheta_i=\frac{\pi}{2}
                    \min(1,(|i|-3k)_+/(L_0k))
\]
where \(\xi_i\) is the normalized indicator of the quotient ball obtained from the two integer cubes of radius \(L_0k\) centered at the two signed representatives of \(i\). Through size \(3k\) the sine term is zero. At the other end use exact zero on the head once the angle reaches \(\pi/2\). The auxiliary amplitudes at a moving node and a head are respectively
\[
             \frac{w_i(n)}{\sqrt{w'_{1+|n|}}},\qquad
                    w_i(o)\sqrt{\mu'_y/h_y}.
\]
Group moving nodes by coarsest original cells of the active types, treating the head as a singleton. The coarsest-cell comparisons through the central type of the quotient ball use \(O_d(L_0k)\) steps. The center, height, displacement and occupancy proofs of §5 apply in the quotient, including the zero type. At fixed \(k,L_0\) the groups have bounded diameter.

For neighboring high indices above block two the auxiliary correction is \(\langle w_i,w_j\rangle^{-1}\). It differs from one by \(O_d(1/L_0)\), by the cube boundary estimate and the bound on the angle variation. If both are block two take correction one. For a block-two index and a neighboring larger index \(j\), the latter has just a head. Use correction \(\sqrt{\mu'_y/h_y}/\rho_{\rm head}\) there, which is close to one. The projected coefficients agree in both directions by the definition of \(\mu'_y\). Increasing \(L_0\) and reducing the small tolerances by a fixed dimensional factor puts all these correction errors below \(\zeta\). The norm calculations of §§4–5 go through unchanged. In particular at block two the sum of squared amplitudes at each **cluster** is exactly one. This permits the low-slot projections to be replaced by \(B_0\) in the transition itself.


### 7.3. Conditional realization and positivity at the prescribed time

Use the same third tensor prescriptions as in §6, now with all low slots including the enlarged block as measured modes in the identities. With two low slots and a high slot the conditional value is its actual amplitude times the torus coefficient. With one low and two highs it uses the corrected overlaps. All high-only coefficients are at most \(e^{C_{L_0,\zeta} k}\). At each cluster the number of active slots is polynomial in \(k\), uniformly over all positions and labels. Indeed for each of the boundedly many channel types there, the indices using it lie in boundedly many radius-\(O_{L_0}(k)\) cubes. For the head, the size is bounded by \((3+L_0)k\).

We detail why [TU §9.2](triple-jumps.md) applies to this change of grid. For the preliminary orthonormal conditional variables take a common uniform torus point \(x\), using the actual real modes on the low and auxiliary slots. For each of the three primary channels \(r=A,B,C\) take its own independent uniform angle \(\psi_r\). For the slot of frequency representative \(i\) and signed orientation \(\sigma i\) translate the trigonometric phase to \(i\cdot x+\sigma\psi_r\). The resulting variables are centered orthonormal by Fourier orthogonality. All low-only target moments are exact. With two low slots and a high slot the preliminary coefficient is the torus one on the auxiliary slot and zero on every primary slot. With one low and two high slots it is the torus value on matched slots, zero otherwise. Indeed the phase shift cancels exactly for the signed matching, and the sign relation is unique up to reversing all three frequencies since the high labels have size greater than \(k\). Thus the required corrections to any tensors involving a low slot are \(O_d(\zeta)\).

Call the slots of actual size at most \(k/2\) small. Two small slots require no correction in their joint third entries, since they cannot sum to a high label. For each fixed small slot \(p\), the matrix of needed corrections on the remaining slots has absolute row sum \(O_d(\zeta)\), as adding or subtracting \(p\) leaves only boundedly many possible real labels and at most seven slots of each at a cluster. Thus the construction (TJ20) with the independent rare variables and the larger-slot polarization applies, first fixing \(\varepsilon>0\), then \(\zeta\) sufficiently small in terms of \(\varepsilon,d\), and finally \(L_0\) as above. It gives the required third tensor and covariance with
\[
        |A_i-\phi_i(x)|\le C_d\varepsilon(1+|i|)^{d+2}
                                      \quad\text{for small slots},\qquad
        |A_i|\le e^{C_{L_0,\varepsilon} k}
                                      \quad\text{for all other slots}.
\]
The latter estimate uses the polynomial number of slots and the uniform \(e^{C_{L_0,\zeta} k}\) bound on all conditional third entries. The former estimate has constant independent of \(L_0,k\). Conditional atoms can be finite with cardinality bounded at fixed \(k\), by the same cubature argument as in TU.

Every high projection has row sums at most
\[
                           e^{C_{L_0} k+C_{L_0}|i|^2/k}.
\]
For the first and layer channels this follows from (TR4), since the type radius is \(O_{L_0}(k)\) and the exponents have been divided by \(k^2\). For the auxiliary grid the same bound follows from the differences of \(D_1 h^3/k^2\) over heights differing by \(O_{L_0}(k)\). A head is present only at bounded multiples of \(k\). The normalizations of the taper and the type counts cost at most polynomial factors in \(k\) since any nonzero sine or cosine in the taper is at least \(c_{L_0}/k\). Block-two auxiliary ratios are bounded. In constructing \(B_0\), weight the high projections by the reciprocal of the above bound, reducing by an additional polynomial factor to pay for the number of active slots. Then use \(B_0\) itself for every low channel. This last substitution is valid because the block-two squared sum is pointwise one and every required low return is constant on all clusters. The commutation and positivity of the operator in the Hilbert-space sense persist under this change.

After removing the scalar transition and destination atom probability on each scalar edge, compare the site kernel with the true heat kernel at the two assigned torus points. The small-slot error is bounded by
\[
         C_d\varepsilon \sum_{i\ne0}
                       (1+|i|)^{2d+4}e^{-t_0Q(i)} .
\]
The combined remaining true and actual terms are bounded by
\[
           C\sum_{|i|>k/2}
                  \exp\{-t_0 Q(i)+C_{L_0,\varepsilon}k+
                                         C_{L_0,\varepsilon}|i|^2/k\}.
\]
These estimates use the finite number of orientation slots **per actual index** and are independent of the number of conditional atoms. The second sum tends to zero as \(k\to\infty\) by \(Q(i)\ge c|i|^2\). The flat heat kernel has a uniform positive minimum for \(s\ge t_0\) by strict positivity at \(t_0\), compactness and subsequent averaging. Choose \(\varepsilon\) to make the small-slot error less than one quarter of that minimum. Use also the strictly positive minimum of the finitely many given likelihoods to require that the small-slot perturbation keeps those Fourier combinations positive. Next fix \(\zeta,L_0\) and take \(k\) sufficiently large for the other error and to include all observed modes among the small slots. The sum of the actual likelihoods is identically one by linearity. The site transition is positive on every scalar edge. All other identities follow from §6. With this fixed \(k\), (TR5) with divided exponent gives exactly the asserted upper bound on \(N_\pi\).

For the quadratures, even a **single** positive tick in the selected ray now has both optimal exponents on one reversible family, by [CS and CT](triple-tail.md). The upper bound on concentration is unchanged when passing from the entire ray to any nonempty subset. This proves TR+.


## 8. Check of the directed construction and the tail obstructions

I find the following deductions of [CT, CU, CD, CS and CA](triple-tail.md) valid with the stated strict-future and mass conventions. The reversible construction above is independent of the directed readout correction. Here are the checks bearing on the conclusions.

* **CT.** The adjoint of the blank relation propagates \(K_s v_x\), and the adjoint of a prefixed marked column propagates \(M_p K_s v_x\), with the orientation reversed under complex conjugation if needed. Real quadratures provide either orientation. With \(D+1\) times and a common successor cap \(D\), a row cannot occupy \(D+1\) energy shells. A shifted heat row therefore occupies at most \(D^2\) shells. The tuple of original and \(d\) singly shifted energies is injective since the polarization is nonsingular. Thus \(D^{2d+1}\) is a valid support bound even at arbitrary multiplicities. Preparing a frequency of size \(O(R)\) takes \(O(R)\) bounded increments and the sum of the heat exponents along them is \(O(R^3)\). The three-site-column product over the removed tail has absolute mass at most \(e^{-u+O(R^3)}\). Strict inequality below one is enough to force at least one retained summand for every pair. No pointwise positivity of an individual Fourier summand is used.
* **CU.** The cutoff in (CT3) is constant in neighborhoods of the three sets \(a=0,\ b=0,\ a+b=0\) away from their common origin, in the sense needed in (CT4). In particular near \(b=0\) the formula is \(|a|^3+2|b|^3\). At equality in the incidence ordering the cutoff arguments are still at least \(1/2\). Thus the three profiles have exactly the stated constant product after multiplication by the location mass. The correction in (CT6) is independent of the size-two choice because the special cube is common. On the moving auxiliary grid the inward shift must precede the integer rounding. The uniform part of PA makes its linear correction independent of the shift parameter. After fixing that parameter, the sublinear bound can have its own constant. This gives the strict inequality \(3\eta<2\) needed for the Gaussian moving weight, without any uniform neighbor-ratio assumption on cubic location weights.
* **CD.** The two companion matrices have the required determinant and shifted determinant, and sums of 2 and 3 cover every \(d\ge2\). In (CT11), on fixing a channel frequency the other two affine forms in the layer vector have invertible linear parts. The unshifted minimum bound and the truncated cubic in the fixed label therefore give a uniform total primary squared mass. At an ordered triple \(|a|\le |b|\le |c|\), the choice of \(B\) removes the two larger-label truncations. The remaining positive exponent in the denominator dominates \(3\delta|a|^3\) with \(\delta\) chosen after \(\lambda\). At the auxiliary moving locations, the different powers in (CT13) require the inward spatial shift to dominate the possible change in \(A|m|^{1/d}\). For \(d\ge2\) the inequality between the linear and sublinear shift sizes is sufficient. The placement constants need independence of the chosen shift only for the initial linear correction, supplied by PA.
* **The directed transmission identity.** At a primary cluster a low real index can have a primary slot and the constant-amplitude slot simultaneously. In (CT15) the emission uses only the latter and the independent slot \(H_p\). Thus the coefficient of \(Y_p U\phi_j\) against the constant is \(\mathbf1_{\{p=j\}}\) at each cluster, and every local \(X,H\) coefficient is zero. The \(R_{q,l}\) coefficient is precisely \(\mathbf1_{\{p=q,\ i(l)=j\}}\alpha_l\). For input \(Y_p\), the difference in (CT17) cancels the \(1/d_p\) term only at the designated constant slot and gives the desired amplitude at **every** slot of the mode. Routing to \(j\) cancels the destination amplitude before averaging. In (CT14) the ratio \(m_z/m_{z'}\) is the correct one under outgoing Metropolis normalization. For intersecting cells the product of the routing probability and this mass ratio is at most \(w_h/w_{h'}\). The last two channels of (CT17) disappear after one step, so (CT18) indeed commutes across times. Reversibility is not needed for its stationarity or for its three-arm identities.
* **CS.** The one-variable zero bound in (CT20) handles roots with identically vanishing coefficient functions by discarding zero branches separately. A powered loop of the algebraic branches has logarithmic winding \(m_1\ne0\) because the first coordinate is the variable. Positive definiteness gives the required nonzero quadratic monodromy coefficient. In the field argument, rejecting subsets of uniformly bounded size in each row forces every fixed-degree simultaneous algebraic test to fail on the chosen ultrafilter. In (CT21) the nonchosen \(X_i\) are algebraic over the chosen \(X\)'s alone, even when \(Z\) has been added separately. Hence the lattice of zero-valued exponent vectors has the stated rank, and translation by its elements keeps the least-valued \((a,b)\) class unchanged. The Gaussian Gram matrix remains invertible over the residue field. This proves the single-clock bound in the minimum placement dimension. The argument does not give that single-clock count for arbitrary higher dimensions.
* **CA.** The parity slots for the third channel retain translation of any prescribed label within a layer, also in dimension one. The separate inward shift there removes the obstruction in the equal-scale one-dimensional estimate. The normalized auxiliary profiles have squared mass \(1-P_i\) and the two-low tensor uses \(1/D_i\) only on that channel. Thus each low output coefficient is exact locally. In (CT25), on input \(Y_p U\phi_j\) the \(R\)-variables first subtract the whole local \(X\)-coefficient, including contributions from simultaneous slots with the same index. The routed sum then inserts the prescribed target. In the positivity proof only the number of routed edges excluding routes to a same-location head needs a polynomial bound in \(k\). The head has a uniform fraction of the location mass, and conditional averaging pays for every such local transition regardless of the occupancy constant in PA. These observations give the stated all-ray upper bound with the directed construction as well.

All uses of large or small auxiliary parameters above select a single model before any clock is queried. The family preserves the heat action on the observed columns. No equality \(P_sP_t=P_{s+t}\) on the discarded channels is asserted.
