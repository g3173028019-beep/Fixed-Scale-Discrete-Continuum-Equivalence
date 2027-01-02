# Three common-root branches at arbitrary fixed positive torus ticks

The restriction to late heat ticks in [triple-jumps §§2–7](triple-jumps.md) can be removed. So can the smallness requirement on a fixed trigonometric probability encoding, provided it is strictly positive. The key is to realize the prescribed third moments with a growing initial set of conditional coordinates uniformly close to true Fourier evaluations. A larger intermediate band spreads the changes of profiles over many neighboring frequencies. The correction of the remaining third moments costs only a polynomial in the intermediate cutoff times an exponential in the rescaled frequency, so Gaussian decay beyond the initial set absorbs it at any chosen positive tick.

**Further results.** Section 6 audits the earlier construction and the alternate all-time proof TU. For noncommuting controls start with §7. The directed two- and three-arm minimum is the affine growth degree plus one when the measured family includes its reverse controls, without imposing microscopic reversal or any stationary tail bound. The minimum can be 21 on a four-torus. Sections 12–16 remove every reverse control for a single virtually unipotent automorphism. The final result is TN in §16, which closes the intermediate two-block exceptions of TS and TM. One forward four-dimensional Jordan block has minimum 12. Section 17 gives the general forward result with one return word. These lower bounds use the common-root data. They leave the ordinary one-chain directed problem separate.

## 1. Result

Let \(\phi_i\) be the real orthonormal sines and cosines on a flat \(d\)-torus of probability volume, with both real indices for each nonzero frequency modulo sign. Write \(Q(i)\) for the positive definite energy of that frequency. Use a finite strictly positive trigonometric probability alphabet, and let each branch start with a positive scheduled wait. Thus the comparison is of all stationary common-root experiments with up to three independent branches conditional on that root.

**Theorem TA.** For every fixed \(s_*>0\), there is a single stationary countable placement in \(d+1\) separated Euclidean coordinates, with a common finite jump cap and strictly positive site likelihoods, realizing the comparison simultaneously for every schedule with gaps \(s\ge s_*\). Its steps are reversible, positive semidefinite, irreducible and commuting. The stationary law has stretched-exponential spatial tails. The separation may be prescribed. The family depends on the lower endpoint \(s_*\), and no equality under addition of microscopic elapsed times is claimed.

If the alphabet spans the coordinate quadratures, \(d+1\) is the minimum at **every nonempty** such set of gaps, even against directed competitors with arbitrary stationary tails. Two branches suffice for the lower bound. The same minimum holds for strictly positive affine encodings of the scalar backgrounds satisfying [G2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md). In these two cases four branches are impossible on any stationary countable hidden space, independently of the jump condition. In particular the three-branch minimum in dimension four is five, at every fixed positive heat tick.

The lower and four-branch statements use the single-tick tests of [triple-jumps §§3–7](triple-jumps.md), checked below. The rest of the proof constructs the upper model. Write \(|i|=\|i\|_\infty\) for the actual frequency size and \(d_0\) for the sup distance modulo opposite signs. A conditional slot is one local real variable for a specified real mode and one of its available channels.

### 1.1. Two frequency scales

Choose a large integer \(K\) containing the actual likelihood support. The **small** modes are \(0<|i|\le K\). They must remain close to their Fourier evaluations. Take
\[
                          M=K^{d+3}
\]
and call the modes \(0<|i|\le M\) central. They have a single slot with coefficient one at every cluster. The high modes \(|i|>M\) have three kinds of channels, as in the dyadic construction of triple-jumps. Their block size is \(l_i=\lceil |i|/M\rceil\). Real mode indices carry the same profiles for cosine and sine but independent slot names.

Constants in the estimates below are independent of \(K,M\) once \(K\) is large. They may depend on \(d\), the prescribed clock floor, the fixed alphabet and the metric. A bound by \(C M^C e^{C l_i}\) means fixed finite exponents, not constants chosen after the cutoff. This uniformity is essential.

## 2. Uniform geometry and weights

### 2.1. Coarse moving types and anchors

Use \(Y=\mathbb Z^d\times\mathbb Z\) with points denoted \(y=(v,m)\). The coarse label \(\bar i\) is obtained by rounding each coordinate of \(i/M\) away from zero, respecting zero and sign, then taking its opposite-pair class. Thus \(|\bar i|=l_i\). Each coarse class has at most \(C M^d\) fine labels. If \(d_0(i,j)\le M\), the coarse distance is at most two, the possibility of two accounting for a sign change across zero.

Use the fixed quotient lattice of coarse labels at distance \(d_0\), with unit sup increments and fixed core through size three. By [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) its moving types at height \(h=l-3\ge1\) have dyadic cells in \(Y\) of side \(2^{\lfloor\log_2 h\rfloor}\), assigned locations \(F_{\bar i}(C)\) with bounded occupancy, distance \(O(h)\) to every original cell point, and bounded distance between adjacent types' intersecting cells. The growth exponent \(d\) is strictly below the placement dimension \(d+1\). This application of S has **no dependence on** \(M\). Make one distinct cluster \((i,C)\) at that same location per fine label above \(\bar i\), and add a head at each lattice point. Occupancy is at most \(C M^d\) before conditional splitting.

For every high label \(i\), choose a representative with first nonzero coordinate positive and a period \(L_i=\lceil A l_i\rceil\) with a fixed large \(A\). For each residue \(r\) of \(\mathbb Z^d\) modulo \(L_i\), assign one positive layer \(m(i,r)\), in increasing order of block size. Separate successive layers by at least \(A\) times the sum of their block sizes, rounding up. Then
\[
                    m(i,r)\le C M^d l_i^{\,2d+1}.               \tag{TA1}
\]
Indeed each shell of block size \(l\) has \(O(M^d l^{d-1})\) fine labels, each using \(O(l^d)\) layers with successive gaps \(O(l)\).

For \(l_i\ge4\) all points \(y=(v,m(i,r))\) with \(v\equiv r\bmod L_i\) are targets. Move their associated initial locations \(y'=F_{\bar i}(C_{\bar i}(y))\) to \(y\) by one lattice permutation \(\Phi\). The bi-Lipschitz constants are uniform because \(|y'-y|\le C l_i\) and all balls of radius \(C' l_i\) about targets are disjoint for any required fixed \(C'\) on increasing \(A\). Here and below lattice Euclidean and sup distances are equivalent with fixed constants. Move every cluster by the permutation, including the heads.

The argument in triple-jumps §6.2 for this permutation is valid. In each ball rotate a two-plane containing the target chord through angle \(\pi\) about the midpoint and taper the angle radially to zero. The ambient dimension is at least two. Using inner and outer radii \(R=|y-y'|+2\sqrt{d+1}\) and \(2R\) about the midpoint gives uniform bi-Lipschitz estimates by the derivative bound \(C/R\) on the angle and the inverse rotation formula. Polar integration gives preservation of volume. The balls can be taken separated even after unit-cube thickening. Match the transported unit cubes to intersected unit cubes using the doubly stochastic intersection volumes and finite Hall matching separately in each enlarged region. All matched centers lie a bounded distance from the continuous image, so the matched permutation and inverse have uniform Lipschitz constants on the discrete lattice. Its image of each \(y'\) differs by a bounded amount from \(y\). Correct these by disjoint transpositions of outputs. No two targets demand different images of the same initial point by disjointness. This proves the uniform claim.

### 2.2. Layer channels

Let \(i_m=i\) on the layers assigned to \(i\), and \(i_m=0\) otherwise. Fix \(0<\beta<1\). Normalize separately the distributions
\[
   p(v)\propto\beta^{|v|/M},\qquad
   b_m\propto\exp[-(|m|/M^d)^{1/(2d+1)}],\qquad
   \theta_m\propto b_m\beta^{|i_m|/M}.
\]

The first two proportionality constants lie between \(c M^{-d}\) and \(C M^{-d}\) by summing or comparing to integrals after rescaling. The third is between one and two because nonpositive layers are unused. In particular \(\theta_m\ge c M^{-d} e^{-C l_i}\) on a layer assigned to \(i\), by (TA1). Put \(\mu(v,m)=p(v)b_m\). Ratios of \(\mu\) at lattice distance \(L\ge1\) are between \(e^{-CL}\) and \(e^{CL}\).

For each high real mode associated with the representative \(i\), take two oriented slots \(a=\pm i\) in each of the channels \(B,C\). Let
\[
       q(a)=\operatorname{round}\big[(1-2M/|a|)_+a\big],
       \qquad Q_a=q(a)+[-4M,4M]^d\cap\mathbb Z^d ,
\]
using coordinate rounding respecting signs and interpreting the last expression as an integer cube. The centers vanish on block two, satisfy \(|q(a)-a|\le2M+1\), and for \(|a-a'|\le M\) satisfy
\[
                      |q(a)-q(a')|\le 2|a-a'|+1 .
\]
Indeed the radial multiplier is at most one, and its change times the shorter radius is at most the radius difference, including across \(2M\). At location \((v,m)\), on every cluster there use
\[
\begin{aligned}
 f_{a,B}(v,m)&=\sqrt{\theta_m/(|Q_a|\mu(v,m))}\,
                                  \mathbf1_{\{v\in Q_a\}},\\
 f_{a,C}(v,m)&=\sqrt{\theta_m/(|Q_a|\mu(v,m))}\,
                                  \mathbf1_{\{v+i_m\in Q_a\}} .
\end{aligned}                                                    \tag{TA2}
\]
Each has unit norm after summing the cluster masses at every location to \(\mu\). Each slot projection is onto its profile separately on each layer. The profile values there have bounded ratios on their support. In either channel \(f_{a,r}\le C e^{C l_i}\) since \(\theta_m/b_m\) pays for the shift in channel \(C\). At most \(C M^d\) oriented slots occur at a location.

Use the actual coefficients \(\gamma f_{a,r}\) with \(\gamma=M^{-2}\). For any block-two label define
\[
       \rho(y)^2=1-\gamma^2\sum_{a=\pm i,\ r=B,C} f_{a,r}(y)^2,
          \qquad m'(u)=\rho(\Phi(u))^2\mu(\Phi(u)).
\]
The sum is identical for every such label, and \(\rho=1+O(M^{-4})\) uniformly. Thus \(\sum m'=1-4\gamma^2\), and \(m'\) has the same exponential ratio bound with a fixed changed constant by the Lipschitz permutation.

For high labels linked by a central mode, match orientations \(a,a'\) at distance at most \(M\). There is exactly one mate for each orientation since high labels have norm greater than \(M\), and a nonzero trigonometric triple supplies the required sign choice. The correction on matched slots of one layer channel is
\[
            \omega_{aa'}=\frac{\sqrt{|Q_a||Q_{a'}|}}
                                      {|Q_a\cap Q_{a'}|}.
\]
It is bounded by a constant and equals \(1+O(K/M)\) if \(|a-a'|\le K\), by the center bound and intersection size. On each layer the corrected inner product of the two actual profiles equals their common squared norm, namely \(\gamma^2\theta_m\). Thus projecting the corrected neighbor restores the given slot profile.

## 3. A slowly changing anchored channel

For each fine moving type \(j\) and its coarse dyadic cell \(C\), put the mass
\[
             r_j m'(C),\qquad r_j=M^{-d-2}\delta^{\,l_j-3},
\]
with fixed sufficiently small \(\delta>0\). This is placed at \(\Phi(F_{\bar j}(C))\). Fill out the total \(\mu(y)\) at each location by its head mass \(h(y)\). Then
\[
                     h(y)/\mu(y)=1+O(M^{-2}).                   \tag{TA3}
\]
Indeed at its assigned location the contribution of one cluster relative to \(\mu(y)\) is at most \(C r_j (1+l_j)^{d+1}e^{C l_j}\) by initial displacement and the ratio bound on \(m'\). There are at most \(C M^d\) such clusters at that location. This proves (TA3) with constants independent of \(M\). Denote the probability on all clusters by \(\pi\). There is no extra normalization.

For each real high mode \(i\) let its one channel \(A\) have profile \(g_i\). On block two put \(g_i=\rho\) on all clusters, with projection \(E_*\) averaging at each location, and on block three use the head type \(o\) only, with type vector \(w_i=e_o\). For \(|i|>3M\) let
\[
\begin{aligned}
   D_i&=\{j: |j|>3M,\ d_0(i,j)\le M\},\\
   \xi_i&=|D_i|^{-1/2}\mathbf1_{D_i},\\
   \vartheta_i&=\tfrac\pi2\min(1,(|i|-3M)/(2M)),\\
   w_i&=\cos\vartheta_i\,e_o+\sin\vartheta_i\,\xi_i .
\end{aligned}
\]
The set \(D_i\) is of frequency labels modulo sign, with one type for the sine-cosine pair. It has between \(c M^d\) and \(C M^d\) members. For the lower bound use the shifts outward in a maximal coordinate. The other coordinates have their full range of \(M\)-bounded increments.

For all modes of block three or higher define
\[
      g_i(j,C)=w_i(j)r_j^{-1/2},\qquad
      g_i(o,y)=w_i(o)\rho(y)\sqrt{\mu(y)/h(y)} .
\]
Every \(g_i\) has squared norm \(\sum m'=1-4\gamma^2\), including block two. Adding the four layer-slot norms gives total one for each mode. Moreover the block-two squared sum is exactly one pointwise.

Project onto \(g_i\) separately over each coarsest original dyadic cell of its active types, including the head partition into singletons when needed. The groups have bounded diameter independent of \(M\). For large block sizes the participating coarse labels are at most two graph steps from \(\bar i\). For a point of a finer cell, use that same original point and a path via \(\bar i\) to the type defining the coarsest cell, avoiding the core. This connects the locations in bounded length to one common location. A head or a cell near the core occurs only at bounded block size, where displacement alone gives the bound. The permutation preserves these bounds. The ratio between nonzero entries of \(g_i\) in one projection group is at most \(C M^C\). Indeed moving heights differ by at most two. If a head occurs, the heights are bounded and every nonzero angular coefficient is at least \(c/M\). Thus all row sums of the projections are at most \(C M^C\). At any cluster at most \(C M^d\) anchored slots are active, since a moving type sees at most its \(M\)-neighbors outside the core plus block two, and the heads see only a fixed number of blocks.

For two high labels \(i,j\) in a nonzero triple with central \(p\), the correction on common anchored slots is one on block two paired to itself. Between blocks two and three use \(\sqrt{\mu(y)/h(y)}\) on the head. This is exactly the correction for the change from all clusters to heads at a common location. For both sizes at least three use \(\omega_{ij}=\langle w_i,w_j\rangle^{-1}\). In a projection group for \(i\), summation of the product of the two profiles contributes \(w_i(l)w_j(l)\) times the mass \(m'\) of that original coarsest cell for each shared type \(l\), including the head if present. Thus the corrected neighbor projects to \(g_i\). The same argument applies in the opposite order.

All these corrections are uniformly bounded. For the type-vector overlap, if the larger actual size is at most \(9M/2\), both head entries have a fixed positive lower bound. Otherwise the smaller size exceeds \(7M/2\), the two moving coefficients are bounded below, and the cube about the larger representative lies entirely outside radius \(3M\). Align signs and intersect the two radius-\(M\) cubes. Their intersection has size at least \(c M^d\). This proves the bound. Moreover, whenever \(p\) is small, every such correction equals \(1+O(K/M)\). For two moving centers the symmetric difference of their sets \(D_i,D_j\) has size \(O(KM^{d-1})\) after the same sign alignment, by the boundary strips of the cubes. The moving unit vectors then have inner product \(1-O(K/M)\). The angle changes by \(O(K/M)\), including the passage from the head-only vector at \(3M\). The correction between blocks two and three uses (TA3).

In particular the channel transport has two properties simultaneously. It is exact after the displayed corrections for **every** central coupling, and the corrections are close to one for **every small** coupling.

## 4. The desired local tensors and their near-Fourier realization

Write \(\alpha_{i,r}\) for the actual coefficient of a nonzero slot of a real mode \(i\), with coefficient one for the central slot, \(g_i\) on channel \(A\) and \(\gamma f_{a,r}\) on the oriented layer slots. Write \(W_{i,r}\) for its projection, using \(E_*\) at every central mode. Let \(T_{ijk}=\int\phi_i\phi_j\phi_k\) on the torus. At each cluster prescribe centered orthonormal real variables \(A_\lambda\) indexed by its active slots \(\lambda=(i,r)\), and the following symmetric third tensor \(T^*_{\lambda\mu\nu}\).

1. With three central slots prescribe \(T_{ijk}\). With two central and a high slot prescribe \(T_{ijk}\alpha_{k,r}\), where \(k\) is the high index. A nonzero entry requires block two.
2. With one central and two high slots prescribe \(T_{ijk}\) times the channel correction in §§2–3 when matched, zero elsewhere. Both anchored slots count as matched. The two layer slots must have the same channel and the matched orientations.
3. For each unordered triple of high real indices with nonzero \(T_{ijk}\), fix a consistent ordering with \(i\) of smallest size. Choose signs so that \(v=\pm j\) and \(v+i=\pm k\), using the chosen representative for \(i\). At \(y=(v,m(i,v\bmod L_i))\) use the designated moving cluster \(z\) of type \(i\) or the head there for blocks two and three. Install just one unordered slot triple, on \(i\) at \(A\), \(j\) at \(B\) with orientation \(v\), and \(k\) at \(C\) with orientation \(v+i\). Its value is
\[
 \frac{T_{ijk}}
 {b_{ijk}\,\pi(z)\,g_i(z)\,
         \gamma f_{v,B}(y)\,\gamma f_{v+i,C}(y)} ,               \tag{TA4}
\]
where \(b_{ijk}\) is the product of the factorials of multiplicities of equal real indices. Use zero for all unspecified entries.

For a moving anchor, \(g_i(z)\ge c\) since \(w_i(i)\ge c M^{-1-d/2}\) and \(r_i^{-1/2}\ge M^{1+d/2}\). The ratio \(\pi(z)/\mu(y)\) is at least \(c M^{-d-2}e^{-C l_i}\). Indeed the original target \(y\) belongs to its cell, and \(\Phi^{-1}(y)\) is within \(C l_i\) of that original point. Use the single summand \(m'(y)\) of the original cell and the ratio estimate on \(m'\). At a head the analogous bounds follow from (TA3) and \(\rho\ge1/2\). Both layer slots are present by \(|q(a)-a|\le2M+1\). Their unscaled product is at least \(c M^{-d}\theta_m/\mu(y)\). Thus
\[
              |T^*_{\lambda\mu\nu}|
                  \le C M^C \exp(C\min(l_i,l_j,l_k)).           \tag{TA5}
\]
In the first two cases the bound follows directly, since all block-two coefficients and all corrections are bounded. The exponent in (TA5) is tied to the smallest mode.

### 4.1. Base variables at a common node

At each cluster use independent uniform torus coordinates \(x\in\mathbb T^d\), \(t_B,t_C\in\mathbb T\) in a finite quadrature exact for all products through order three of the active functions below. Such a finite positive quadrature exists by convexity with a uniform bound for the number of nodes at fixed \(M\). Only these moments are taken from this quadrature. Let \(B_\lambda=\phi_i(x)\) for the central and anchored slots. For a layer slot in \(r=B,C\) with orientation \(a=\varepsilon i\), use the real sine or cosine of
\[
                              i\cdot x+\varepsilon t_r ,
\]
with the original quadrature type and factor \(\sqrt2\). These variables are centered and orthonormal. The augmented frequencies of distinct slots are distinct modulo sign, except for the same-frequency sine and cosine pair, which is orthogonal too.

Put \(\Delta_{\lambda\mu\nu}=T^*_{\lambda\mu\nu}-\mathbb E B_\lambda B_\mu B_\nu\). Every entry with two or more small slots vanishes since \(2K\le M\). For one small slot \(p\), all entries obey
\[
      |\Delta_{p\lambda\mu}|\le C K/M,\qquad
      \max_{\lambda}\sum_{p\ {\rm small},\ \mu}
                  |\Delta_{p\lambda\mu}|\le C K^{d+1}/M .       \tag{TA6}
\]
To check the first bound, a central pair \(p,i\) can reach only block two among the high modes. The anchored coefficient there is \(\rho=1+O(M^{-4})\), while the layer coefficients are \(O(M^{-2})\) and their base moments vanish by the auxiliary phase. With two high slots the anchored moments are the ordinary \(T_{pij}\). For layer slots, expansion in characters shows that cancellation of the auxiliary phase and of the torus frequency occurs exactly on matched orientations of the same channel, with the same signed terms as for the original real modes. Indeed the two high frequencies in any contributing signed sum with \(p\) must cancel up to \(p\). Their relative sign is unique since both have size greater than \(M\). The orientation matching is exactly the requirement that these signs also cancel \(t_r\). Cross-channel terms vanish. Use the near-one corrections from §§2–3. Finally, for each \(p,\lambda\) there are boundedly many possible \(\mu\) by the trigonometric sum and difference rules, proving the second estimate.

### 4.2. Correcting all moments while keeping the small slots close

Fix \(0<\epsilon<1/2\), independently of \(M\), to be chosen below. Let
\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
 \kappa=\frac{\epsilon^3(1-c)^{3/2}}{(1+\epsilon^2)^{3/2}} .
\]
Here \(0<c<1\). We need a centered orthonormal vector \(V\), independent of the base variables, with third tensor \(\Delta/\kappa\), and with its small slots bounded by one.

On small slots take independent fair signs \(\xi_p\). On the remaining coordinates let
\[
     F_{\lambda\mu}=\kappa^{-1}\sum_{p\ {\rm small}}\xi_p
                                 \Delta_{p\lambda\mu}.
\]
For all sufficiently large \(K\), (TA6) makes the absolute row sums below \(1/4\). Let \(W\) be independent, centered with covariance \(I/2\) and prescribed third tensor \(\Delta/\kappa\) on the nonsmall coordinates only. Take independent fair signs \(\sigma\) there, independent also of \(W,\xi\), and put
\[
        V_p=\xi_p,\qquad
        V_{\rm rest}=W+(I/2+F)^{1/2}\sigma .
\]
Given the small signs, the remaining variables have mean zero and covariance \(I+F\). Hence the mixed third moments with one small index are exactly the desired ones. The entries with at least two such indices vanish. The remaining third moments are precisely those of \(W\), by centering and conditional symmetry of the added sign vector. Unconditional covariance is the identity.

For clarity, \(W\) can be made on finitely many atoms with the polynomial dependence on \(M\) required here. In a space of dimension \(D=O(M^d)\), polarize each coordinate entry of the symmetric tensor into a bounded number of cubes of bounded vectors supported on those same indices. The coefficients for entries involving \(\lambda\) are at most \(C_\epsilon M^C e^{C l_i}\) by (TA5), where \(i\) is its own frequency. There are \(O((1+D)^3)\) terms. For their vectors \(u_j\) take a common \(\eta=c_0(1+D)^{-2}\) with \(c_0\) sufficiently small so \(\eta^2\sum_j u_j u_j^T\le I/4\). For coefficient \(a_j\), use an independent centered variance-one variable \(Z_j\) with third moment \(a_j/\eta^3\), supported on the two roots of \(z^2-(a_j/\eta^3)z-1=0\) with the unique probabilities giving mean zero.

Use \(\eta\sum_j u_j Z_j\) and add independent symmetric signs transformed by the square root of the missing covariance. Since \(|Z_j|\le1+|a_j|/\eta^3\), the bound on each coordinate grows by only a polynomial factor. Both symmetric sign corrections above have Euclidean norm \(O(\sqrt D)\). The number of atoms is uniformly bounded over clusters for the fixed cutoff.

Finally with one further independent fair sign \(Z\) define
\[
       A_\lambda=
       \frac{(1+\epsilon\sqrt c\,Z) B_\lambda+
                      \epsilon\sqrt{1-c}\,V_\lambda}
                  {\sqrt{1+\epsilon^2}}.                       \tag{TA7}
\]
These variables are centered orthonormal. The pure base cubic coefficient is one by the choice of \(c\), all mixed terms have expectation zero, and the pure correction factor is \(\kappa\). The exact tensor is therefore \(T^*\). We have the uniform bounds
\[
        |A_p-\phi_p(x)|\le C\epsilon\quad(p\ {\rm small}),\qquad
        |A_\lambda|\le C_\epsilon M^C e^{C l_i}
                               \quad(\lambda=(i,r)).            \tag{TA8}
\]
The first constant is absolute and independent of the number of small modes. The second is independent of the cluster and of the cutoffs except for the displayed dependence.

## 5. Kernel positivity from the actual low-frequency heat kernel

Split each cluster into its finite conditional atoms with its cluster weight times the specified conditional probabilities. Drop zero-probability atoms. We use the same symbol \(\pi\) for the resulting stationary probability. Set
\[
        U1=1,\qquad U\phi_i=\sum_r\alpha_{i,r}A_{i,r},
\]
with zero convention for absent terms. Centering, slot orthogonality and the summed profile norms make \(U\) an isometry on the full heat space. Every \(U\phi_i\) is separately bounded, by (TA2), (TA8) and the profile formulas. Use \(U\ell\) as the actual site likelihoods. They sum to one, and (TA8) gives strict positivity for sufficiently small \(\epsilon\) because the given finite alphabet has a positive minimum and all its actual frequencies are small.

Take \(B_1\) as a common small multiple of the sum of the slot projections with the deficits added on the diagonal. The multiple can be taken at least \(c M^{-C}\), because each row has at most \(C M^d\) active slots and the projection row sums are bounded by \(C M^C\). The result is positive semidefinite and stochastic. Let \(B_2\) be the lift of a reversible positive semidefinite nearest-neighbor walk on locations with every neighbor edge present, using the conditional cluster distribution at the destination. One may take the half-lazy Metropolis walk for \(\mu\). For fixed small \(\eta_0>0\) let
\[
             B_0=(1-\eta_0)E_*+\tfrac{\eta_0}2(B_1+B_2).
\]
All the slot projections are entrywise dominated by \(C_{\eta_0} M^C B_0\). Crucially \(B_0\ge(1-\eta_0)E_*\) entrywise, close enough on this scale to retain the low-frequency heat lower bound.

For a function \(G\) on the sites denote its conditional cluster mean and slot coefficients by \(G_0,G_{i,r}\). Use
\[
        P_s G=B_0G_0+
                \sum_{i,r} e^{-s Q(i)} A_{i,r} W_{i,r}G_{i,r},
                               \qquad s\ge s_* .                \tag{TA9}
\]

This is the direct orthogonal sum of \(B_0\), the scaled orthogonal slot projections and zero on the unused conditional directions. The operators commute, are self-adjoint and positive semidefinite, and fix the constant.

Let \(c_*>0\) be the smaller of one and the minimum of the continuum probability heat kernel at \(s_*\). The same lower bound holds at all later times. Divide a transition entry on a scalar edge by the baseline probability and the conditional probability of the destination atom. The small-mode correction then equals
\[
               \frac{E_*(z,z')}{B_0(z,z')}
                     \sum_{0<|p|\le K}e^{-s Q(p)}A_p A'_p .
\]
The sum is bounded below by \(-1+c_*-C_{s_*}\epsilon-o_K(1)\), since the actual Fourier modes at the two conditional nodes give the truncated heat kernel minus one and \(\sum_p e^{-s_*Q(p)}<\infty\). The ratio lies between zero and \(1/(1-\eta_0)\). Choose \(\eta_0<c_*/8\), then \(\epsilon\) small enough for strict likelihood positivity and \(C_{s_*}\epsilon<c_*/8\), then \(K\) large. The baseline plus the small correction is now uniformly bounded below by a fixed positive constant.

By (TA8) the sum of the magnitudes of all remaining corrections relative to the same baseline is at most
\[
          C_{\epsilon,\eta_0}M^C
               \sum_{|i|>K}\exp(-s_* Q(i)+C l_i)
                     \ \longrightarrow\ 0 ,
\]
because \(M=K^{d+3}\), \(l_i\le1+|i|\) and \(Q\) is positive definite. Off a scalar edge all terms vanish. This proves positivity of all steps, including positive entries on all same-location and nearest-location edges. Hence the steps are irreducible and aperiodic. Their supports have a common finite jump bound. The fixed numbers of clusters and conditional atoms per location can be placed in enlarged lattice cells at any prescribed minimum separation. The original location distribution \(\mu\) gives stretched-exponential spatial tails after this fixed enlargement.

### 5.1. Word and branch identities

First \(P_s U=U K_s\) since each projection fixes its profile. For every small \(p\) and every \(i\),
\[
            P_s\big((U\phi_p)(U\phi_i)\big)
                                        =U K_s(\phi_p\phi_i).
\]
Indeed the conditional constant term is \(\mathbf1_{\{p=i\}}\). For two central inputs the remaining coefficients of a high output are \(T_{pij}\alpha_{j,r}\) by construction. For a high input and central output, the only possible nonzero coupling involves block two, whose summed squares are pointwise one. For a high input and high output the matching pairs are one-to-one in the layer channels and the corrected neighboring profiles project exactly by §§2–3. All other coefficients are killed by the unused-direction projection. The unit input uses the first identity.

Also
\[
               \int U\phi_i\,U\phi_j\,U\phi_k\,d\pi=T_{ijk}
\]
for all basis functions. With at least one central index this follows from the same profile calculations, or by pairing the preceding multiplication identity, valid for all central indices by the tensor rules, against an eigenmode and dividing by its nonzero heat factor. For three high modes the single anchor (TA4) contributes exactly the required value. Equal real indices yield precisely the \(b_{ijk}\) permutations of the same three named slots, which explains the factorials. The unit cases follow by isometry.

Each branch has finite frequency support at each finite stage. The displayed identities therefore intertwine every strict future column by induction, and the cubic equality gives every three-branch probability by conditional independence. This proves the upper assertion of TA. The large intermediate block was used only to control small-mode mixed third moments and to give uniform estimates for the remaining variables. It is a finite choice made once at the prescribed positive lower tick.

## 6. Audit of the single-time lower bound and the original geometry

### 6.1. Strict words and the oblique torus interpolation

The arguments of [triple-jumps §§3–5](triple-jumps.md) hold, including the lack of a stationary concentration assumption. For completeness, there is a shorter way to make the common-space deficit argument once the interpolation is available.

A strict future column starts with a transition and acts on the constant at its other end. Equality of two-branch probabilities gives the isometry \(J\) and the two equations (TJ1) on their closed span. For the generating alphabet that span contains every character by successive multiplications and positive heat multipliers. The bounded row functionals obtained by taking the adjoint of (TJ1) therefore do allow each operation \(M_{e_{\pm e_i}}K\) at cost one in successor spans. The two signs are exchanged by complex adjunction, which does not restrict their availability. For the circle, the two-step diagonal in TL is indeed \(q^{j^2+(j+1)^2}\). After division by a fixed exponential and differentiation, the polynomial degree bound in the Rolle argument is \(2l+1\), and differentiation conjugated by a nonconstant real quadratic or linear exponential has no nonzero polynomial kernel. That proof gives a genuinely uniform bound for fixed \(m\).

In any dimension the closed-loop argument of TT correctly uses the sum of the positions **before** the shifts. A unit walk to \(a\) and back has sum \(a^2\). The further waiting time to reach any integer \(j\in[a^2,(a+1)^2)\) is at most \(2a\), with the case \(a=0\) using only zero. Padding at the origin gives one common quadratic part. On a block \(x_0+D_m\) the exponential evaluation matrix differs by nonzero column factors from the positive definite Gaussian Gram matrix after diagonal scaling, independently of the cometric arithmetic.

The enlargement by one lattice layer suffices for an arbitrary one-point extension. A dependence of the extra evaluation on those in the block, tested on an interpolant \(F\) and on its products with the \(d\) unit exponential factors, forces every coefficient to vanish, since those factors separate any two points by invertibility of the polarized quadratic form. Multiplying one such interpolant per nontarget block and a cardinal function in the target block costs only indices in \(D_{m(m+1)}\). Their common extra heat multiplier is nonzero throughout. If the supports of the evaluation rows were unbounded, choosing \(m\) anchors at pairwise distance greater than \(2m\) in a single support is justified by the finite greedy exclusion count. A finite linear combination of short translates is nonzero on all desired labels, by avoiding the finitely many proper hyperplanes. The resulting \(m(2m+1)^d\) independent vectors in a ball span of radius \(O(m)\) contradict packing for \(n\le d\).

Thus under this contrary dimension hypothesis all rows have Fourier support bounded by some \(B\). The unit coefficient is nonzero by \(J1=1\). A polynomial in \(K\) of degree at most \(B\) extracts the unit, since no nonconstant energy equals zero. Multiplicity at nonzero energies is immaterial. Subsequent shifts give every character in \(D_l\) in every ball span of radius \(B+dl\). The nested-grid proof of [TG9 in review-tails §11.2](review-tails.md) now applies directly to these spans, replacing \(\sqrt m+l\) there by \(B+dl\). More explicitly, in separation units restrict to a ball of radius \(C m\) containing at least \(c m^d\) sites by the full list at its center. At every sufficiently large intermediate scale \(a\ll m\), a cell with an interior site a quarter side away from the boundary has all \(\gtrsim a^d\) common low characters in its span. On a uniform translate of nested grids of a sufficiently large fixed integer side ratio, the expected number of those cells is \(\gtrsim(m/a)^d\) by packing, and the parent count can be made less than half that bound.

Take rows in a larger concentric spatial ball to include the short paths from interior sites. Each parent with \(b\) marked children loses at least \((b-1)\) times the shared rank when their spans are added. The expected total loss per scale is thus \(\gtrsim m^d\), whereas all losses telescope to at most the \(O(m^d)\) rows in the larger ball. Letting the number of scales grow proves the strict lower bound. Forward jumps suffice throughout.

For the scalar variant, the only needed part of [G2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/generic-growth.md) is the finite collection of unit shifts with common padding \(H\). The background must have the stipulated finite support, only the two linear symmetries, and the nonreal coefficient product. In particular \(\cos x+\delta\cos(2x+\pi/4)\) for real nonzero \(\delta\) passes. The symmetric word columns become strict future columns after the exterior half heat, so the nonzero weighted shifts give full reach. For the evaluation rows \(K^{1/2}J^* e_x\), use the adjoint symmetric word before taking the row. The resulting operations have one common bounded cost and are the symmetric shifts \(K'^{1/2}M_{e_{\pm e_i}}K'^{1/2}\), \(K'=K^{2H+1}\), together with \(K'\). For a closed path the endpoint half weights combine into the one full input weight, so (TJ13) applies with the rescaled quadratic form. For open paths only nonvanishing of the weighted translate is needed. The same proof gives \(d+1\). This check uses G2 as an earlier lemma.

For four branches, signed strict preparations of every trigonometric polynomial give
\[
                   \|(Ju)^2-J(u^2)\|_2^2=0
\]
for real trigonometric \(u\) by expanding all three terms using the four-, three- and two-branch identities. Polarization gives multiplicativity at every positive-mass site. Evaluating a coordinate character there gives modulus one by conjugation and the unit. The whole evaluation is therefore a point on the torus, and the stationary law would express Haar probability as a countable atomic measure by Fourier uniqueness. This proves the four-branch exclusion in TA.

### 6.2. Dyadic geometry, moment assignments and the alternative all-time proof

The geometric arguments of triple-jumps §§6–7 are consistent. The displacement factor in (S5) is absolute. The spatial constants in the matching construction can therefore be fixed before the layer gaps. The assignment at a target uses the cell containing that target **in original coordinates**, while the mass uses \(m'\) after the permutation. This is exactly why the original summand \(m'(y)\) remains within a factor \(e^{C(1+|i|)}\) of the target mass. Permuting only the moving points while leaving the mass definition unchanged would not justify that estimate. The common cell in an anchored projection is a union of finitely many finer cells of every participating type. A path connecting locations through the center and a coarsest type can always use a single original point at a time. Bounded-height exceptions are covered by displacement.

For the finite-band enlargement, the signed quotient graph with moves of size at most \(k\) indeed gives distance \(\lceil d_0/k\rceil\). If the block-two and block-three layer cubes have different centers they still intersect in a required interaction, since the third-block norm is at most \(3k\). Distinct choices of real sine and cosine indices must be separated from the multiplicities of unsigned frequency labels. The factorial in (TJ18) is exactly the multiplicity in the cubic expansion. The corresponding circle convention for two different real modes at equal frequency installs both assignments and divides by two, whereas (TJ18) fixes one assignment and uses only equal-real-index multiplicities.

The independent [TU construction in triple-jumps §9](triple-jumps.md) also works. In particular the rare-sign scheme only needs an absolute row bound for **each** small index's covariance correction, since the contributions consume unconditional covariance \(\sum_p 1/r_p\) and have conditional mean zero. For a fixed \(p\), the event \(V_p\ne0\) has probability \(r_p^{-2}\), the conditional covariance carries a factor \(r_p\) and the paired sign value another factor \(r_p\), giving exactly the required tensor. The total of the resulting pointwise bounds on a large coordinate is polynomial in the cutoff at fixed dimension.

In TU the use of \(B_0\) on all low channels is legitimate because the block-two squared profiles sum to one **at each cluster**. These returning coefficients are constant before that scalar operator is applied. The low block operator need not be a projection. Its being a fixed positive semidefinite reversible operator suffices for commutation and the heat eigenvectors, whose scalar profiles are constant. For the high projections, dyadic side ratios over a fixed enlarged support radius \(L\) are bounded in terms of \(L\), even where the center is near the first moving level. The moving-type weights \(\delta_0 k^{-d}\) per unit height make the head compensation uniform by summing over the \(O_d(k^d(1+j)^{d-1})\) labels at height \(j\). Local occupancy for fixed \(k\) suffices. No bound on it enters the relative positivity comparison once the per-row slot count and projection ratios are bounded. Thus the order of choices in TU gives uniform kernel positivity for the prescribed ray. The independent proof in §§1–5 uses a second cutoff, ordinary small-slot signs and an enlarged scalar location average instead.

## 7. The exact directed three-branch minimum for noncommuting torus controls

The construction extends to all the affine groups of [review-tails, TG](review-tails.md). The directed minimum here is exact without any concentration condition. The new hypothesis on the data is the common-root comparison. It gives the isometry that one stationary chain alone need not supply.

On the \(d\)-torus take a finite nonempty family
\[
     K_i e_v=c_i(v)e_{B_i v},\qquad
     B_i\in GL_d(\mathbb Z),\quad
     |c_i(v)|=\exp(-Q_i(v)),
\]
with positive definite real quadratic forms \(Q_i\), and assume strictly positive continuous Markov kernels. Include their actual stationary adjoints among the measured controls. Let \(H=\langle B_i\rangle\), \(\Gamma=\mathbb Z^d\rtimes H\), and take a strictly positive finite trigonometric alphabet spanning the two coordinate quadratures in every direction.

**Theorem TB.** If \(\Gamma\) has polynomial growth of degree \(p\), then the exact minimum for common-root three-branch stationary placement with arbitrary directed steps is \(p+1\). It is already necessary with two branches and is attained with strict site likelihoods, irreducibility, stretched-exponential stationary tails and bounded jumps at any prescribed positive separation. If the linear group \(H\) is finite, one can also require actual microscopic adjoints at this minimum. If \(\Gamma\) does not have polynomial growth, no finite dimension works even with just two branches. Four branches are impossible on any countable stationary model. For the upper assertion the spanning requirement is unnecessary.

For example the two matrix pairs at the end of [TK §13.2](review-tails.md) in torus dimension four give a **directed** three-branch minimum of \(21\), with no tail assumption or hidden reversal requirement in the obstruction. Across all these four-dimensional families the finite minima are \(5,7,\ldots,19,21\), and the general dimension list is (TL1) there with one added to the growth degree.

**Lower bound.** The two-arm table gives the isometry \(J\) on strict columns, intertwining every padded measured list by prepending it, even for directed hidden steps. All characters are strict preparable columns by the coordinate shifts and \(K_i^*K_i\), an ordinary heat at a fixed positive form. This derived control has a two-jump hidden representative obtained by composition. Thus §6.1 gives \(d+1\) when \(H\) is finite and gives the four-arm impossibility in every case. For infinite \(H\) use [TG §§2–5 and 10](review-tails.md). All uses of microscopic adjunction there are to obtain \(J\) and prepending. The actual selectors are lists of observed controls, including the measured reverse controls. In particular the common positive multiplier, the Gaussian block determinant, the simultaneous interpolation on unions of translated balls, the support propagation and the inverse packing contradiction apply without changing the microscopic lists. The nonpolynomial alternative uses the same isometry with the exponential selectors. This proves the asserted lower bounds.

For the upper bound write \(n=p+1\). Retain the small and central cutoffs \(K,M=K^{d+3}\) of TA and the actual frequency norm \(|\cdot|\). The main new point is a spatial layout for the two layer channels. Each uses countably many disjoint copies of the **whole affine group graph**, all embedded in the same \(n\) coordinates. In each copy an ordered pair of frequency variables has the form
\[
                            u,\qquad u+h i,
             \qquad (u,h)\in\Gamma ,
\]
where \(i\) is fixed for this copy. Acting simultaneously by \(B\) on both frequencies simply changes \((u,h)\) to \((Bu,Bh)\), a single bounded-cost left move. We first give the placement details.

## 8. Disjoint group copies and a separated choice of anchors

### 8.1. Placement in one extra dimension

Let the right-invariant word metric of \(\Gamma\) use unit translations and the indicated finitely many linear generators and inverses. Write \(|g|_\Gamma\) for its length. For any prescribed large constant \(A\) there are injections
\[
                   \Psi_\nu:\Gamma\to Y=\mathbb Z^n,
                       \qquad \nu=1,2,\ldots ,
\]
with disjoint images, uniformly bounded edge lengths, and constants \(C,b\) such that
\[
\begin{aligned}
     |\Psi_\nu(g)|&\le C\big((1+\nu)^b+|g|_\Gamma\big),\\
     \operatorname{dist}\big(\Psi_\nu(\Gamma),\Psi_\lambda(\Gamma)\big)
             &\ge A\max(\nu,\lambda)\qquad(\nu\ne\lambda).
\end{aligned}                                                     \tag{TB1}
\]
To see this apply [the anchored placement theorem PA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/placement_anchored.md) to the disjoint copies of the group graph. Set \(b=4p+6\), \(J=\nu+1\), \(t=C_0 J^b+|g|_\Gamma\) and use seed and admission height
\[
          F(\nu,g)=(t,t/J,0,\ldots,0),\qquad
          m(\nu,g)=\lfloor t/(100J^2)\rfloor .
\]
The seeds are uniformly Lipschitz and heights are positive and 1-Lipschitz for large \(C_0\). The graph balls have growth \(O((1+R)^p)\). At heights from \(R\) through \(2R\), \(J\le C R^{1/(b-2)}\). Even without a spatial restriction each such copy contributes at most \(C(RJ^2)^p\) points. The total is \(O(R^{p+(2p+1)/(b-2)})\), with exponent strictly below \(n=p+1\). This verifies both hypotheses of PA in its power version.

Its integer output has bounded occupancy and displacement at most \(m/2\) in sup norm. The two seed coordinates make the separation quantitative. Every output from copy \(\nu\) has first coordinate at least \(t/2\) and slope (second over first coordinate) within \(1/(50J^2)\) of \(1/J\). For \(2\le J<J'\), the slope difference of the central rays is at least a fixed positive multiple of \(J^{-2}+(J')^{-2}\), larger than twice the two allowed errors combined. Thus the sup distance of two outputs from different copies is at least \(c C_0\max(J,J')^{b-2}\). Indeed if their first coordinates are not within a factor two use their difference, and otherwise use the slope separation and their comparable first coordinates. Choose \(C_0\) large in terms of \(A\). A fixed dilation followed by distinct bounded offsets in a quarter of each enlarged unit cell makes the assignments injective, preserving separation and a uniform edge bound. This proves (TB1).

### 8.2. Selecting targets without an additional layer coordinate

Choose an integer \(R_0>4+\max_i(\|B_i\|_\infty,\|B_i^{-1}\|_\infty)\) using induced sup operator norms. For the moving channels take the graph on unsigned frequency labels with core \(|i|\le R_0 M\) and edges for \(d_0(i,j)\le M\) or any linear move and its inverse. Use one moving type \(i\) outside the core, and let \(h_i\) denote distance to this core. We have \(h_i\le 1+|i|/M\), and the number of labels of height at most \(l\) is at most \(C M^p(1+l)^p\). Indeed start at zero, reach the core by \(O(M)\) translations, and every new edge costs \(O(M)\) generators in the affine group. Sign folding is harmless as in TG. The same argument gives a uniform polynomial ball bound for this fixed \(M\). Thus [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) supplies moving clusters and aligned dyadic cells with displacement at most \(5h_i\) in sup norm, independently of \(M\), and finite occupancy and edge lengths for each fixed \(M\). Add a head at every lattice location.

Give every nonzero unsigned frequency \(i\), with a fixed representative, a batch of
\[
                       N_i=\lceil C_1(1+|i|)^n\rceil
\]
consecutive copies in (TB1), in order of increasing \(|i|\). Write \(i_\nu=i\) in this batch. Then \(\nu\le C(1+|i|)^{d+n}\) there, and \(\nu\ge |i|\) after choosing \(C_1\ge1\). For every \(u\in\mathbb Z^d\) we need one target among
\[
                \{\Psi_\nu(u,I):i_\nu=i\}.
\]
All choices for this \(i\) can be made mutually separated by \(A(1+|i|)\), with \(A\) fixed as large as needed. Between different \(i\)'s this follows from (TB1) by increasing its separation constant.

For a fixed \(i\), choose independently and uniformly one candidate per \(u\). Each pair of conflicting candidate sites from distinct lists gives a bad event of probability \(N_i^{-2}\). Every candidate has at most \(C_A(1+|i|)^n\) conflicts by lattice packing and global injectivity. Hence each bad event shares variables with at most \(D=2N_i C_A(1+|i|)^n\) others. Choose \(C_1\) large enough that \(N_i^{-2}\le1/(4D)\) throughout. The elementary local lemma gives a simultaneous choice. For clarity, in a finite problem expose the conditioning on avoidance of any other events. Induct on the size of the conditioning list to bound the conditional probability by \(1/(2D)\). Remove first the at most \(D\) neighbors of the event being tested. It is independent of all remaining events together. Reinstating the neighbors costs at most \((1-1/(2D))^{-D}\le2\) by the induction bounds, proving the claim and positivity of the probability of total avoidance. The countable-choice statement follows by compactness of the product of the finite lists.

For every chosen target \(y=\Psi_\nu(u,I)\) of a moving label \(i\), the initial position of its type-\(i\) cluster whose original cell contains \(y\) is at distance at most \(5\sqrt n\,h_i\). The separation just obtained allows the simultaneous bi-Lipschitz permutation of §2.1. Use it on the moving clusters and heads. The injections \(\Psi_\nu\) specify final physical locations and are not moved. At each required target there is now a type-\(i\) cluster at that location, or a head when the label does not move. The permutation constants are independent of \(M\).

## 9. Profiles on the group layers

### 9.1. Uniform mass estimates

Choose a fixed \(0<\alpha<1\) so small that
\[
                b\alpha(d+n)<1/2,\qquad \alpha(d+3)<1 .
\]
On \(Y\) use \(\mu(y)\propto\exp(-|y|^\alpha)\) with sup norm, so ratios at distance \(l\) are bounded by \(\exp(l^\alpha)\) in either direction. On pairs of indices \((\nu,h)\), \(h\in H\), use a probability
\[
     \theta_{\nu,h}\ \propto\
         \exp[-C_2((1+\nu)^{b\alpha}+ |h|_H^\alpha)] ,
\]
where \(|h|_H\) uses just the linear generators, and \(C_2\) is a large fixed constant. These laws have finite normalizers by polynomial growth. For finite \(H\) instead omit the second term and take the uniform distribution over \(H\). In either case the ratio under \(h\mapsto B_i h\) is bounded above and below. Throughout the batch for \(i\) one has
\[
                   \theta_{\nu,I}\ge c\exp(-C|i|^{1/2}) .        \tag{TB2}
\]

As in TA use oriented slots \(a=\pm i\) of high frequencies \(|i|>M\) in both channels \(B,C\). Use cubes of radius \(2R_0 M\) with centers
\[
        q(a)=\operatorname{round}
                 \big[(1-(R_0-1)M/|a|)_+a\big].
\]
Thus every \(a\) is in its cube \(Q_a\). At \(y=\Psi_\nu(u,h)\), use the profiles
\[
\begin{aligned}
 f_{a,B}(y)&=\sqrt{\theta_{\nu,h}/(|Q_a|\mu(y))}
                                     \mathbf1_{\{u\in Q_a\}},\\
 f_{a,C}(y)&=\sqrt{\theta_{\nu,h}/(|Q_a|\mu(y))}
                                \mathbf1_{\{u+h i_\nu\in Q_a\}} .
\end{aligned}                                                     \tag{TB3}
\]

Set both to zero off the images of the injections. Use these profiles on all clusters at each included location. Both have total squared norm one, with mass \(\theta_{\nu,h}\) in each indicated group. Groups of a single profile for fixed \((\nu,h)\) have diameter \(O(M)\), by bounded unit-translation displacement. On their supports
\[
                   f_{a,r}(y)\le C\exp(C(|a|+M)^\alpha).
\]
Indeed \(|(u,h)|_\Gamma\le C(|a|+M+|h|_H+|i_\nu|)\). In channel \(C\) use the factorization
\[
                    (u,h)=(u+h i_\nu,I)(0,h)(-i_\nu,I).
\]
Now (TB1) and \(|i_\nu|\le\nu\) give the bound by choosing \(C_2\) large. Profile ratios within a group are at most \(\exp(CM^\alpha)\). The number of active oriented slots at a location is \(O(M^d)\) by the bounded displacement of the centers relative to the labels.

Take actual coefficients \(\gamma f_{a,r}\) with \(\gamma=\exp(-C_3 M^\alpha)\) for a sufficiently large fixed \(C_3\). For the shell
\[
                         M<|i|\le(R_0-1)M
\]
the cubes are identical, the actual layer coefficients are at most \(M^{-2}\) for large \(M\), and the definition of \(\rho\) from §2.2 works throughout this shell. Use the same \(m'=\rho^2\mu\) pulled back by the permutation. Its total is \(1-4\gamma^2\). Ratios at distance \(l\ge1\) are bounded by \(\exp(C l^\alpha)\). Project each oriented slot within each \((\nu,h)\) group as before. All central-to-high overlap calculations are unchanged, using the shifted cutoff in the center formula. In particular the layer correction is \(1+O(K/M)\) for small measured couplings.

### 9.2. Anchored profiles

Give a moving type \(j\) and original dyadic cell \(C\) mass \(r_j m'(C)\), with
\[
                    r_j=M^{-p-2}\exp(-C_4 h_j^\alpha).
\]
For a fixed height \(l\) and a fixed type, at most a constant number of cells can lie at one location, since each is within \(5l\) of that initial address and the cells have side comparable to \(l\). Relative mass of one such cell there is at most \(C r_j (1+l)^n e^{C l^\alpha}\). The height count in §8.2 therefore gives total relative moving mass \(O(M^{-2})\) after choosing \(C_4\) sufficiently large. Fill the rest by the head, giving (TA3).

Use \(g_i=\rho\) on all clusters of the shell, and the head-only profile of §3 from there up to radius \(R_0 M\). Beyond that radius use the type formulas of §3, with moving set
\[
          D_i=\{j:|j|>R_0 M,\ d_0(i,j)\le M\}
\]
and angle \((\pi/2)\min(1,(|i|-R_0 M)/(2M))\). The labels here are actual frequencies modulo sign. Keep their true multiplication neighborhoods for the taper, not dynamical neighbors. The same overlap estimates hold. Project in the shell by \(E_*\), in the other profiles by the coarsest original cells as in §3. Each moving type used by a given mode has height within one of its own, by graph adjacency. A head is included only at bounded graph height. All profile ratio estimates within one projection group are at most polynomial in \(M\). The spatial support diameters are bounded for fixed \(M\), by [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) in the enlarged graph. For neighboring labels crossing from the shell into the head-only region the correction is the head ratio of §3.

Install the conditional cubic tensor exactly as in §4. For an all-high triple \(i,j,k\) ordered with \(i\) smallest and \(u=\pm j,\ u+i=\pm k\), choose the selected target \(\Psi_\nu(u,I)\) for \(i,u\) from §8.2. Both oriented slots are present by (TB3). The anchor is the specified moving cluster or the head. For a moving anchor its mass relative to the location mass is bounded below by
\[
                     c M^{-p-2}\exp(-C h_i^\alpha)
\]
using the summand at the original target in \(m'(C)\). Its profile \(g_i\) there is bounded below by \(c M^{-1-d/2} M^{(p+2)/2}\ge c\), because \(p\ge d\). The head case is bounded below directly. Therefore (TB2) and (TB3) give the analogue of (TA5) with upper bound \(C M^C\exp(C\min(|i|,|j|,|k|)^{1/2})\). The bounds in (TA6) still hold. Exactly the correction scheme of §4.2 gives orthonormal conditional variables with the exact prescribed third moments, within \(C\epsilon\) of the true Fourier nodes for small modes, and
\[
                    |A_{i,r}|\le C_\epsilon M^C e^{C|i|^{1/2}}
                                                                  \tag{TB4}
\]
otherwise. The conditional atoms are uniformly finite for fixed \(M\). The resulting isometry \(U\) preserves the global cubic tensor by the same integrations as in TA.

## 10. Transporting the three slots through a noncommuting control

For a real mode \(i\) let \(\beta_i\) denote its full vector of coefficient functions on the clusters, extended by zero on inactive slots. It is the vector \(1\) on the single central slot, or the anchor \(g_i\) and four actual layer coefficients for a high mode. Let \(W_i\) be the orthogonal direct sum of its slot projections, using \(E_*\) for a central mode. We have \(W_i\beta_i=\beta_i\). The conditional coefficient vector of \((U\phi_p)(U\phi_j)\) in mode \(i\), projected by \(W_i\), is \(T_{pji}\beta_i\) whenever \(p\) is central. This uses only the cubic tensor and the corrected overlaps. In particular no equality of profiles on dynamic neighbors has been assumed.

Fix one control with linear action \(B\). For each pair of modes \(i,j\) linked by its real Fourier matrix, the output label \(j\) represents \(Bi\) modulo sign. We construct a nonnegative block \(T_{ji}\) from the slots of \(i\) to those of \(j\), with
\[
                         T_{ji}\beta_i=\beta_j .                 \tag{TB5}
\]
Use the block \(W_j T_{ji} W_i\) in the site transition. Its matrix entries and the entries of its adjoint are nonnegative. Their row sums are bounded by \(C M^C e^{C M^\alpha}\), and all nonzero entries join locations within a fixed distance for this \(M\). Here the Hilbert spaces of cluster coefficients are weighted by \(\pi\). We verify these assertions by cases.

**Central pairs.** With both central take \(T_{ji}=I\), so the block after projection is \(E_*\). If exactly one is central, the high mode belongs to the shell by choice of \(R_0\), using the bound on both \(B\) and \(B^{-1}\). Its coefficient vector has Euclidean norm one at each cluster by the definition of \(\rho\). Use pointwise multiplication by that vector from central to high, and its transpose the other way. This verifies (TB5) in both directions.

**High to high, anchored part.** Define an operator \(I_i\) from functions on the original lattice with weight \(m'\) to the cluster space of the anchor. For every active cluster \(z\) let \(C_{i,z}\) be its original cell if a moving type is used in the profile, and its original head singleton for a head. In the all-cluster shell use the singleton \(\Phi^{-1}(y)\) for **every** cluster at \(y\). Put
\[
              I_i u(z)=g_i(z)\,
                       \frac{\sum_{x\in C_{i,z}}m'(x)u(x)}
                            {m'(C_{i,z})} .
\]
Set the value zero on inactive clusters. This is a contraction by Jensen and the normalization of the type weights. More explicitly, on each active type the identity
\(\pi(z)g_i(z)^2=w_i(\text{type})^2 m'(C_{i,z})\)
holds outside the shell. In the shell the corresponding identity follows by summation over the clusters at the location. Therefore
\[
                        I_i 1=g_i,\qquad I_i^*g_i=1 .
\]
Take the anchored block \(I_j I_i^*\). Its entries join only intersecting original cells. In non-shell profiles, the moving types lie at most three graph steps from one another by the two multiplication edges and the dynamic edge. Their heights differ by at most three. At large heights a path of that length avoids the core, so S bounds the position displacement. At small heights use the initial displacement bound. If a shell is involved, the other mode has graph height at most one and the singletons in the shell are within bounded distance after the permutation as well.

On all these intersecting active pairs the ratios \(g_j(z')/g_i(z)\) and their inverses are bounded by a fixed power of \(M\). The moving weights have bounded ratios at bounded height differences, and every nonzero type weight or angular factor has inverse bounded polynomially. A head or shell can occur only with bounded heights. Since the block and its adjoint carry their respective positive profiles to each other, the ratio bound gives the asserted row bounds.

**High to high, layer parts.** Map an oriented slot \(a\) of the input to the slot \(Ba\) in the same channel at the output. Pair its group \((\nu,h)\) with \((\nu,Bh)\). Denote the two actual restricted profiles by \(u,v\), so
\(\|u\|^2=\gamma^2\theta_{\nu,h}\), \(\|v\|^2=\gamma^2\theta_{\nu,Bh}\). Use the rank-one block
\[
                          z\longmapsto v\,\langle u,z\rangle/
                                                         \|u\|^2 .
\]
This carries \(u\) to \(v\) as required. Every supporting input point \(\Psi_\nu(x,h)\) and output point \(\Psi_\nu(y,Bh)\) satisfy \(|y-Bx|\le C M\). In channel \(B\) this follows from \(|x-a|,|y-Ba|\le C M\). In channel \(C\) use instead \(|x+h i_\nu-a|,|y+Bh i_\nu-Ba|\le C M\), where the two possibly very large common shifts cancel. The two addresses are therefore within \(O(M)\) in \(Y\) by left multiplication in the affine group and (TB1). The ratio of their positive profile values is bounded in both directions by \(C e^{C M^\alpha}\), by the location weight ratio and the bounded ratio of the \(\theta\)'s. This bounds the row sums. For the adjoint the bound includes at most the factor \(\|v\|^2/\|u\|^2\), also bounded. For finite \(H\) these squared norms agree, and the reverse operation is the actual adjoint. For infinite \(H\) only the forward transport identity (TB5) is used.

All pre- and postprojections have the same polynomial-times-exponential upper bounds on row sums and adjoint row sums by §§2–3 and 9. Their supports have bounded spatial extent for each \(M\). This proves the assertions about the projected blocks.

### 10.1. Positive directed reconstruction

Make one reversible stochastic scalar baseline \(B_0\ge(1-\eta_0)E_*\), with \(0<\eta_0<1\) small and fixed, as in §5. For its correction part use the sum over the finitely many controls of all scalar component blocks of \(W_j T_{ji}W_i\) and their weighted adjoints, without the Fourier coefficients. This sum is nonnegative and self-adjoint. At each cluster at most \(C M^d\) output slots occur and each is paired with a bounded number of slots, since the dynamical actions are permutations of unsigned frequencies with at most two real quadratures. Thus the scalar sum has row sums at most \(C M^C e^{C M^\alpha}\). Scale to have row sums at most one and fill deficits on the diagonal. Include the positive nearest-neighbor lift \(B_2\) of §5 with a fixed share of the correction. This gives the stated scalar floor and entrywise domination of every scalar component up to \(C_{\eta_0}M^C e^{C M^\alpha}\).

For the control \(K\) with Fourier matrix \(c_{ji}\) on the nonconstant real basis define
\[
              P G=B_0 G_0+
                   \sum_{j,i}c_{ji}
                    A_j\cdot\big(W_j T_{ji} W_i G_i\big),        \tag{TB6}
\]
where \(A_j\) is the vector of local slot variables and \(G_i\) the corresponding vector of input coefficients. Terms with zero Fourier entry are omitted. Centering gives \(P1=P^*1=1\). For finite \(H\) the construction with its uniform group weights makes the operator for the reverse control exactly \(P^*\). If the control equals its own adjoint these choices give a self-adjoint operator. For the infinite group no such assertion is needed.

The positivity comparison is uniform over the fixed finite family. The real Fourier coefficients satisfy \(|c_{ji}|\le e^{-a|i|^2}\) for a common \(a>0\), and \(|j|\) is comparable to \(|i|\). For inputs \(|i|\le K/R_0\) both labels are small, the channel is exactly \(E_*\), and the node approximation compares their sum to the corresponding truncation of the actual strictly positive continuum kernel. The absolute error before the common location ratio is \(O(\epsilon)\) by summability. Choose \(\eta_0,\epsilon\) as in §5, using the smallest kernel and likelihood floors of the experiment. For the remaining input labels the total relative contribution on a baseline edge is bounded by
\[
          C_{\epsilon,\eta_0} M^C e^{C M^\alpha}
                   \sum_{|i|>K/R_0}
                         \exp(-a|i|^2+C|i|^{1/2}).
\]
It tends to zero by the choice \(\alpha(d+3)<1\). The omitted actual kernel tail tends to zero as well. Hence every baseline edge has a strictly positive transition between all its atoms, and other entries vanish. This proves stochasticity, common stationarity, irreducibility and finite jumps. The stretched-exponential location law gives the asserted tails.

By (TB5) and the multiplication identity at the beginning of §10,
\[
                 PU=UK,\qquad
                 P M_{U\phi_p} U= U K M_{\phi_p}
                          \quad(p\ \text{central}).
\]
The common cubic tensor already holds independently of the control. All words have finite frequency support. The strict future induction gives every three-arm probability, as claimed in TB. This establishes exact minima for directed three-arm data even in cases where the corresponding one-chain directed endpoint is unresolved. The extra information used in the lower bound is the common-root isometry.

## 11. An adjoint upper bound for infinite polynomial groups

There is also a finite-dimensional three-arm model with **actual microscopic adjoints** for every group of polynomial growth. The following upper bound uses a finite orientation index and an enlarged group of translations. It need not be sharp.

Take \(H_0\triangleleft H\) a unipotent subgroup of finite index as in [TG §1.1](review-tails.md). Write \(F=H/H_0\), choose integral representatives \(S_f\) with \(S_1=I\), and let
\[
 \begin{aligned}
   W_1&=\operatorname{span}_{\mathbb Q}
          \{h(h_0-I):h\in H,\ h_0\in H_0\}\subset M_d(\mathbb Q),\\
   W_{j+1}&=\sum_{h_0\in H_0}(h_0-I)W_j,\qquad
   r=\sum_{j\ge1}\dim W_j .
 \end{aligned}
\]
These spaces are invariant under the left action of \(H\) by normality, and the series terminates by simultaneous triangularity. The new upper dimension is
\[
                             p+r+1 .                            \tag{TB7}
\]
For example if \(H\) is the full upper unitriangular group in dimension four, then \(p=20\), \(W_1\) is the strictly upper triangular algebra and its successive dimensions are \(6,3,1\), giving the upper bound \(31\) with adjoints. The directed minimum stays \(21\). For a single unipotent four-block, \(p=11\) and the spaces spanned by the successive powers of its nilpotent part have dimensions \(3,2,1\), giving an adjoint upper bound \(18\) and a directed minimum of \(12\).

**Proof.** In copy \(\nu\) use labels \((u,f)\in\mathbb Z^d\times F\), carrying the frequency pair \(u,u+S_f i_\nu\). Join unit translations of \(u\) and use both of the following graph moves for each generator \(B\) and its inverse, with \(f'=\bar B f\):
\[
          (u,f)\mapsto(Bu,f'),\qquad
          (u,f)\mapsto(Bu+(B S_f-S_{f'})i_\nu,f').
\]
The first is used for channel \(B\) of (TB3) and the second for channel \(C\). The second move takes the second frequency exactly to \(B(u+S_f i_\nu)\). Both have the prescribed inverse given by the reverse linear control.

All these graphs have a common growth bound \(O((1+L)^{p+r})\). Indeed \(B S_f-S_{f'}=S_{f'}(h_0-I)\) for some \(h_0\in H_0\). Each move acts at that vertex by one of a fixed finite set of elements of
\[
         \Delta=\big(\mathbb Z^d\oplus(W_1\cap M_d(\mathbb Z))\big)
                                                            \rtimes H,
\]
with action \((z,T,h)(u,f)=(z+T i_\nu+h u,\bar h f)\). The use of a finite list depending on \(f\) does not change the ball bound. The indicated integral lattice spans \(W_1\) rationally. Over \(H_0\) this is a nilpotent group with commuting translation spaces. The same calculation as (TL2) in review-tails gives the extra lower central contributions \(\dim W_j\) at the respective levels. Hence its growth degree is \(p+r\). Each vertex has distance at most \(C(1+|u|)\) from the origin by moving first at zero to the desired finite index and then translating.

Apply §8 with these connected graph copies in place of the common group graph, using distance from the origin in the seed and height. Its proof used only uniform polynomial growth and the triangle inequality. Use the new ambient dimension (TB7), changing the layer counts, \(b,\alpha\) accordingly. Take \(\theta_{\nu,f}\) uniform in \(f\). The bound on physical radii needed in §9 follows from \(\|S_f i_\nu\|\le C|i_\nu|\), with \(F\) finite. The selected targets are still at the identity index, so the cubic construction is unchanged. In the layer transport of §10 the second move ensures that all paired points in channel \(C\) are within \(O(M)\) moves of one another. Both layer maps now have exactly matched squared masses \(\gamma^2\theta_{\nu,f}=\gamma^2\theta_{\nu,f'}\). The corresponding reverse blocks are their Hilbert adjoints. The anchored transport already has that property, and pre- and postprojections exchange under adjunction. Thus (TB6) gives the adjoint realization asserted in (TB7).

For finite \(H\) one may choose \(H_0=\{I\}\), so \(r=0\). For nonpolynomial groups the two-branch obstruction in TB already excludes every finite-dimensional adjoint placement. Consequently existence of some finite dimension is equivalent in the directed and adjoint classes for these three-branch experiments. Their sharp minima for infinite polynomial groups have only been identified here in the directed class.

## 12. A single forward shear, with no reverse control

The common-root comparison can force the affine group exponent even when no nonempty positive word returns the linear action, so formal reversal cannot be used in the experiment. Here is an exact class including a four-dimensional example.

**Theorem TS.** Let \(B=I+N\) be one integral unipotent matrix with a single Jordan block of size \(d\ge2\). On the torus use just the forward tick
\[
                  K e_v=e^{-Q(v)}e_{Bv}
\]
with any positive definite quadratic \(Q\) and the strictly positive trigonometric alphabet spanning the coordinate quadratures. Write \(p=1+d(d+1)/2\). For common-root two- or three-arm placement at positive separation and bounded jumps, against directed models without stationary tail restrictions, the minimum is **\(p+1\) whenever \(d\ge3\)**. For \(d=2\) the bounds here are \(p\) through \(p+1\). Thus one fixed forward tick on a single four-dimensional block forces and admits exactly **twelve** coordinates for three branches. All four-arm laws are impossible on countably many states.

The upper bound follows by adjoining the missing adjoint in TB and restricting its realization. The needed lower-bound argument differs from the adjoint proof in two ways. A formal diagonal calculation must be made observable by one common displacement. Support propagation is only in one direction, so we use balls of common predecessors in the selection argument.

### 12.1. Two uses of the positive-word lemma

Use the formal group \(\widehat G\) of [TF §9.1](review-tails.md) generated by positive lists \(K,\ K M_{e_{\pm a}} K\) for unit frequency vectors \(a\). On Fourier polynomials these are invertible, and the formal group is nilpotent by the simultaneous triangular representation there. It has the involution negating every inserted shift. By the positive-word lemma TP there is, for every integer \(s\ge1\), one list \(U_s\) of \(O(s)\) jumps with linear frequency action \(B^{m_s}\), \(0\le m_s\le C s\), such that
\[
             U_s W\quad\text{is a positive list of cost }O(s)
                           \quad(|W|_{\rm signed}\le s).          \tag{TS1}
\]
The same holds with the common list on the right, by applying TP to the opposite group. A fixed extra blank on the outside can be used to ensure the resulting positive lists are nonempty. The two common lists need not coincide. Positive here refers to the chosen group generators. The character multiplications are signed combinations of the probability letters.

In particular every character is exactly preparable on the starting constant by an actual padded list, up to nonzero normalization. A pure unit translation is available formally by canceling the two exterior \(K\)'s, and arbitrary integer translations follow. Multiply each on the right by the common list at its signed cost. That list sends the constant to a nonzero multiple of itself. The resulting positive word has the required action. This supplies full reach, the two-arm isometry \(J\) and four-arm impossibility.

The projection of the signed group to affine maps is
\[
         \Lambda=\mathbb Z\ltimes_B\mathbb Z^d,\qquad
         (a,z)(b,w)=(a+b,z+B^a w).
\]
Use the symmetric word length from the projected generators. Any affine word of that length can be lifted with the same signed length. Therefore the right-hand version of (TS1) gives positive lists of length \(O(s)\) implementing every affine action
\[
                       g(m'_s,0),\qquad |g|\le s,              \tag{TS2}
\]
with \(m'_s=O(s)\) nonnegative. The left-hand version gives \((m_s,0)g\) at that cost. These statements assert only the indicated frequency action up to nonzero multipliers, which is what support propagation uses.

### 12.2. A triangular family of higher-weight linear exponents

Take an integral Jordan chain \(w_1,\ldots,w_d\) over the rationals, clearing a common denominator, with \(Nw_{i+1}=w_i\). Coordinates of integer vectors in this basis have bounded denominators. In this basis write \(Q(v)=v^T A v\). In the translation-covector calculation (TF3), commutation with \(K\) acts after dropping scalar constants by
\[
       \mathcal N=
        \begin{pmatrix}
             N&0\\
             2B^{-T}A&B^{-T}-I
        \end{pmatrix}.
\]
Apply it \(d+i-1\) times to the pure translation \((w_d,0)\), for each \(1\le i\le d\). The resulting formal element belongs to the \((d+i)\)-th lower central term, has zero translation and has a real linear diagonal exponent \(\lambda_i\) up to a constant. In coordinates
\[
       \lambda_i=
        \sum_{j=0}^{d-1}
          (B^{-T}-I)^{d+i-2-j}\, 2 B^{-T} A N^j w_d.           \tag{TS3}
\]
The covector vanishes on \(w_1,\ldots,w_{i-1}\) and takes the nonzero value \(2(-1)^{i-1}A_{11}\) on \(w_i\). Indeed \(B^{-T}-I\) is strictly lower triangular in dual coordinates with first subdiagonal \(-1\), and only \(j=d-1\) can contribute at coordinate \(i\). By (TP2), any power of this fixed diagonal element of absolute exponent at most \(l^{d+i}\) has signed cost \(O(l)\).

If a finite list of target frequency vectors has at most \(D_i\) distinct \(i\)-th coordinates after fixing coordinates \(i+1,\ldots,d\), it therefore admits signed diagonal interpolation at cost
\[
                  O\left(1+\sum_{i=1}^d D_i^{1/(d+i)}\right).
                                                                  \tag{TS4}
\]

To isolate a point, proceed from \(i=d\) down to \(1\). Among vectors still sharing the target's higher-numbered coordinates, \(e^{-\lambda_i(v)}\) separates the possible values of coordinate \(i\). Take a univariate cardinal polynomial of degree at most \(D_i-1\) in this variable and multiply the successive filters. Expanding the product gives the stated cost per term. Constants from the formal diagonal words are absorbed in the coefficients. Left multiplying by one common \(U_l\) as in (TS1) makes every term an observed positive list at cost \(O(l)\), where \(l\) is a common bound in (TS4). The output of a selector is now moved by the **same** \(B^{m_l}\) in every case.

### 12.3. Conditional counts and the displacement correction

Fix a large scale \(L\). Use frequency labels
\[
                         v_g=g(Mw_d),\qquad g=(a,z)\in\Lambda ,
\]
where \(M\) here is an arbitrarily large positive integer chosen after \(L\). The labels are distinct in a prescribed radius \(C L\), and the coordinate \(v_{g,d-1}\) determines \(a\) in that whole ball. In fact
\[
              v_{g,d}=M+z_d,\qquad v_{g,d-1}=a M+z_{d-1}.
\]
Choose \(M\) larger than twice the maximum absolute \(z_{d-1}\) there. The radius constant can be increased before \(M\) is chosen.

Consider the labels in a union of \(k\) right-invariant balls of radius \(s\) within the region, with \(1\le s\le L\). Within one such ball about \(g_0\), the label has the form \(B^b v_{g_0}+u\), where \(|b|\le C s\) and \(|u_i|\le C s^{d+1-i}\). These bounds follow by expanding the powers of \(I+N\) in an affine word. Thus in (TS4) one can take
\[
     D_d\le Cks,\qquad D_{d-1}\le Cks^3,\qquad
     D_i\le C k s^{d+1-i}\quad (1\le i\le d-2).
\]

Indeed after fixing coordinate \(d-1\) the exponent \(a\) is fixed globally, so within each ball \(b\) is fixed too. The remaining count uses the bounded coordinate denominators. These counts are **unchanged** if every tested label is first acted upon by the same power of \(B\), of any sign or magnitude. Upper triangular unipotent changes preserve the successive conditional cardinalities exactly. For \(d\ge3\), each exponent of \(s\) in (TS4) is strictly below one. Hence for any fixed \(k\), as soon as \(s\ge s_0(k)\), the signed cost is at most \(s\) up to an absolute constant independent of \(k\). For \(d=2\) this last conclusion holds for one ball, without needing a uniform assertion for arbitrarily many balls.

Let \(X_g\) denote the nonzero evaluation sites of \(J e_{v_g}\). For centers \(g_j\) at distance greater than \(C_5s\) from one another, use the batches
\[
               h\in(-m'_s,0) B_\Lambda(s) g_j .
\]
Choose \(C_5\) large enough that all batches are disjoint, since each lies in a radius \(Cs\) of its own center. Each has at least \(c s^p\) labels. For every such \(h\), the action \(g_j h^{-1}\) has a positive word of length \(O(s)\) by (TS2). Thus a nonzero site of \(g_j\) gives a nonzero site of \(h\) within \(C_6s\) jumps **back along the support implication**. This uses intertwining with the observed positive list and no hidden reverse step.

There is no circular dependence between the length of the repaired interpolation and its output displacement. First take the common signed cost \(l=O(s)\) from the conditional counts, which is valid after **arbitrary** common shear. Compute the left center \(U_l\) of (TS1). Interpolate the labels \(B^{-m_l}v_h\) in place of \(v_h\). These are precisely the tested columns, and the repaired outputs are nonzero multiples of \(e_{v_h}\). Therefore evaluation at the selected nonzero sites of \(h\) gives the full diagonal-rank test. For \(k=1\) this proves \(n\ge p\) by packing in every \(d\ge2\). In \(d\ge3\), if \(n=p\), the same packing comparison as in §4.2 of review-tails excludes \(k\) sufficiently separated centers with supports meeting one spatial ball of radius \(s\), for a fixed sufficiently large \(k\) and all \(s\ge s_0(k)\) in the region. The length and volume constants are independent of this \(k\).

This proves the required inverse packing estimate. We next obtain a Lipschitz selection using one-sided positive propagation only.

## 13. Lipschitz selection from balls of common predecessors

For this one-block case use the real group
\[
        \mathcal G=\mathbb R\ltimes_{\exp(aD)}\mathbb R^d,
                        \qquad D=\log B ,
\]
with right-invariant horizontal distance \(d_{\mathcal G}\) from the time axis and translation by a Jordan head of \(D\), as in [T §14.2](tails.md). The weight on the time axis is one. Vector weights are \(d+1-i\) in a rational Jordan basis for \(D\) ordered as above. Dilations \(\delta_t\) of those weights are group automorphisms. The distance of \((a,z)\) to the identity is comparable to \(\max(|a|,\max_i |z_i|^{1/(d+1-i)})\), and the same box comparison holds in the original \(N\)-chain up to fixed factors at radii at least one. This follows from the common descending image filtration and the horizontal calculation of T §14.2. On \(\Lambda\) the symmetric word metric has the same comparison at these radii. Indeed the upper coordinate bounds were used in §12.3. For the reverse estimate, translation by \(w_i\) is in the \((d+1-i)\)-th lower central term by iterated commutation with \(B\) starting at \(w_d\). Use (TP2) for the integer coefficients, after subtracting one of finitely many coset representatives for the integral chain lattice. The time coordinate costs its ordinary length. Thus \(\delta_{1/L}\Lambda\) becomes dense on compact sets, with the scaled word distances and the continuous group distances comparable up to an additive \(O(1/L)\). Haar ball volumes are constant multiples of the radius to power \(p\).

Assume \(d\ge3\) and critical placement dimension \(p\). At scale \(L\) use the remote labels of §12.3 in a region large enough for all subsequent comparisons. Translate one site of \(X_{(m_{C L},0)}\) to the spatial origin, where \(C\) is fixed so that all points in the scaled group ball of radius two have word length at most \(CL\). Every such group point has a site within \(O(L)\) of the origin: its frequency label is taken to the central one by an observed positive list, by the left form of (TS1). Divide positions by \(L\), truncate to a large closed spatial ball of radius \(R\), and take a Hausdorff subsequential limit of the relations of these group points and their sites. The region for \(M\) is enlarged beforehand by fixed factors to cover the batches of §12.3. Write \(Z_g\) for the limiting fibers. Each fiber over the open group unit ball \(U\) meets the spatial ball of radius \(R/2\).

The inverse packing estimate of §12.3 passes to this limit for each fixed small spatial radius \(r>0\). The preimage in \(U\) of a spatial ball of radius \(r\), in the sense of the fibers meeting it, contains fewer than \(k\) points at mutual group distances exceeding \(C_7 r\). Indeed approximate those finitely many pairs and take \(s=\lceil2rL\rceil\), converting distances using the box estimates. Exactly as in [TG §4.3](review-tails.md), the inverse packing gives preimage volume \(O(r^p)\). Fatou applied to the number of spatial cubes of side \(r/\sqrt p\) meeting a fiber gives finite fibers almost everywhere. Choose a positive-measure set \(E\) in a smaller group ball and a spatial ball \(\overline B(a,b)\) with \(\overline B(a,3b)\subset B(0,R)\) such that each fiber over \(E\) meets the smaller spatial ball and has just one point in the doubled one. Write \(f(g)\) for that point.

**Common predecessor balls.** Take \(g,h\in E\) with sufficiently small \(r=d_{\mathcal G}(g,h)>0\). Simultaneously approximate their selected pairs by scaled lattice and site pairs along the subsequence, writing \(g_L,h_L\) for the unscaled lattice inputs. Choose \(s=\lceil C_8 rL\rceil\) so that \(|h_L g_L^{-1}|\le s/4\) for all large \(L\). Let \(u_L=(m'_s,0)\) be the common right center of (TS2). Pass to a further subsequence for which \(\delta_{1/L}u_L\to u\), with \(d_{\mathcal G}(u,1)\le C_9 r\).

There is a fixed \(c>0\), independent of \(g,h,r\), such that for every \(v\in B_{\mathcal G}(u^{-1}g,c r)\), and lattice approximants \(v_L\) to \(v\), one has
\[
                |u_L v_L g_L^{-1}|\le s/2
\]
for all sufficiently large \(L\). Indeed \(v=z u^{-1}g\) with \(d_{\mathcal G}(z,1)<cr\). After dilating by \(1/r\) the conjugating element \(u\) is in a fixed compact set. Continuity of conjugation there makes \(d_{\mathcal G}(u z u^{-1},1)\) smaller than any prescribed constant times \(r\) upon taking \(c\) small. Apply the word comparison with room for the approximation errors. Consequently
\[
       g_L v_L^{-1}=(u_L v_L g_L^{-1})^{-1} u_L,\qquad
       h_L v_L^{-1}=(h_L g_L^{-1})(u_L v_L g_L^{-1})^{-1} u_L
\]
both have positive implementations of cost \(O(s)\) by (TS2). Backward support propagation now gives in the limiting fiber \(Z_v\) one point within \(C_{10}r\) of \(f(g)\) and one within \(C_{10}r\) of \(f(h)\). For small \(r\) neither is lost at the truncation and both lie in the doubled spatial ball.

The predecessor ball just constructed lies in \(B_{\mathcal G}(g,C_{11}r)\) and has a fixed positive fraction \((c/C_{11})^p\) of its volume. By the density theorem for the doubling Haar balls, there is a positive-measure subset \(E'\subset E\) such that for every \(g\in E'\) and every sufficiently small radius, with a common threshold, the complementary fraction of \(E\) in the ball about \(g\) is less than half this number. One obtains the common threshold by a countable exhaustion of the density points. For \(g,h\in E'\) choose \(v\) in the predecessor ball and in \(E\). The two limiting points over \(v\) coincide by uniqueness in the doubled spatial ball. Therefore
\[
                         |f(g)-f(h)|\le 2C_{10}r .
\]
Boundedness extends the Lipschitz estimate to all pairs in \(E'\).

This contradicts the central-direction argument of [TG §4.4](review-tails.md). In detail, extend each real coordinate by the Lipschitz infimum formula. A fixed nontrivial last-layer translation is a finite horizontal product with zero total parameter in both horizontal directions. Dilating by \(r\) and telescoping ordinary line derivatives gives an \(o(r)\) displacement in local \(L^1\). Take \(k\) powers of a large enough such translation with mutual distances greater than \(C_7\). For small \(r\), translation continuity of the indicator of \(E'\) and the local \(L^1\) bound give \(k\) points in \(E'\) with input separations greater than \(C_7r\) and images in one ball of radius \(r\). This is the forbidden inverse packing. Thus critical dimension \(p\) is impossible for \(d\ge3\), proving TS.

The two-dimensional difficulty in this proof is numerical. In (TS4) the conditional count at \(i=d-1\) grows as \(ks^3\) and the available weight is \(2d-1\), exactly three when \(d=2\). Thus the selector cost for arbitrarily many separated balls is no longer uniformly \(O(s)\). The next section resolves this endpoint by a different argument.

## 14. The shear endpoint in dimension two by a semilinear determinant

The remaining case of TS can be settled by using the **evaluation rows themselves**, instead of interpolating arbitrary points on a union of boxes.

**Theorem TS2.** For one forward integral unipotent two-block with any positive definite Gaussian form, and the generating quadratures of TS, the exact minimum is five already for two common-root branches. Five also suffice for three. No microscopic adjoints or stationary concentration are assumed in the lower bound. In particular the formula \(n_{\min}=2+d(d+1)/2\) in TS now holds for every \(d\ge2\).

### 14.1. Signed actions on evaluation rows

Assume a critical placement in dimension four. Work in the integral chain basis \(w_1,w_2\) of §12 with \(Nw_2=w_1\). Write frequencies as \(xw_1+Lw_2\). The admissible pairs \((x,L)\) form a lattice containing \(\mathbb Z^2\) with finite index, and a nonempty line \(I_L\) means the set of admissible \(x\)'s for fixed \(L\). It is invariant under \(x\mapsto x+1\) and \(x\mapsto x+L\). The latter follows from integrality of \(B,B^{-1}\). Put
\[
               r_z(v)=(J e_v)(z)
\]
at each hidden site \(z\). Each \(r_z\) is square summable as a function of \(v\), since evaluation on that site has norm \(\pi_z^{-1/2}\) on the hidden Hilbert space.

For a signed group element \(W e_v=a_W(v)e_{\gamma_W v}\) from §12 define
\[
        (\mathcal R_W r)(v)=a_W(v)r(\gamma_W v)
\]
on the space of all functions on the frequency lattice. These actions are invertible there and \(\mathcal R_{W V}=\mathcal R_V\mathcal R_W\). They need not be bounded on a Hilbert space. Nevertheless
\[
       \dim\operatorname{span}\{\mathcal R_W r_z:
                                |W|_{\rm signed}\le s\}
                                 \le C(1+s)^4                    \tag{TS5}
\]
uniformly over sites.

Indeed apply the common right multiplier \(V\) of (TS1) to all such words. The resulting rows are the images under the same invertible map \(\mathcal R_V\). The actual positive-direction lists \(WV\) have length \(O(s)\), so their rows lie in the span of successor evaluations within that radius by the two-arm intertwining. Packing proves (TS5).

The diagonal of (TS3) with \(i=2\) now gives an exponent nonconstant linear in \(L\) alone, with its first \(s^4\) powers costing \(O(s)\). Suppose a row meets at least \(s^4\) different lines. Restrict its entries to exactly that many of the lines. Polynomial interpolation in the diagonal gives each line restriction separately on this set. Compose with the first \(s\) unit shifts of \(x\), which are available formally at cost \(O(s)\). The shifts of each nonzero square summable line sequence are independent. Indeed on any nonzero coset modulo unit translation a dependence would multiply its circle Fourier transform by a nonzero trigonometric polynomial to give zero, impossible in \(L^2\). The selected lines then give \(s^5\) independent restricted rows, contrary to (TS5) for large \(s\). Thus every site meets a uniformly bounded number of lines. We can now isolate any one occupied line in the **whole** row by interpolation of bounded signed cost.

### 14.2. The induced representation on a line

Write \(Q(x,L)=(x,L)^T A(x,L)\) in the chain basis and \(a=\exp(-2A_{11})\). On each isolated row \(w\) on the line \(I_L\), use
\[
    Xw(x)=a^x w(x),\qquad Yw(x)=w(x+1),\qquad
                      Zw(x)=e^{-Q(x,L)} w(x+L).
\]
The first \(s^3\) powers of \(X\) are available at signed cost \(O(s)\) up to scalar, by (TS3) with \(i=1\). The action of \(Y\) is a formal shift and \(Z\) is the row action of the one observed forward step. Their inverses also have bounded signed cost.

For all \(s\ge1\) we obtain
\[
   \dim_{\mathbb C}\operatorname{span}\{X^j U w:0\le j<s^3,\
       U\text{ a word in }Y^{\pm1},Z^{\pm1}
                   \text{ of length at most }s\}\le C_1s^3.     \tag{TS6}
\]
In fact after line isolation, translate this whole span independently by \(0,\ldots,s-1\) times \(w_2\) using pure signed shifts. The copies on the full lattice have disjoint lines and are all obtained from the original row at signed cost \(O(s)\). Divide (TS5) by \(s\). All constants in (TS6) are independent of \(L\), the site and the choice of isolated line.

Direct multiplication gives
\[
   YX=aXY,\qquad ZX=a^L XZ,\qquad
   YZ=c_L X ZY,\qquad c_L=\exp(-A_{11}-2A_{12}L).             \tag{TS7}
\]
The last nonconstant factor prevents finite-dimensionality over a field of rational functions of \(X\).

### 14.3. Uniform finite support

Suppose the support sizes of the isolated line vectors are unbounded, and choose a sequence \(w_n\) on lines \(I_{L_n}\) with at least \(n\) nonzero entries each. Fix a nonprincipal ultrafilter on the positive integers. We give the details of the algebraic argument, in particular to allow the coefficients in a possible linear dependence to vary with the site and with the line.

Take the field \(\mathbb F\) of complex scalar sequences modulo equality on a set in the ultrafilter. This is a field by taking pointwise inverses wherever nonzero. On sequences of functions on these lines, quotient out the subspace of sequences whose supports have some common finite bound on a set in the ultrafilter. The quotient is a vector space over \(\mathbb F\), and the class \(w\) of \(w_n\) is nonzero. All three operations \(X,Y,Z\) and their inverses descend, since multiplication by a nonzero function and permutation of the line preserve support sizes.

Every nonzero polynomial in \(X\) with coefficients in \(\mathbb F\) acts invertibly on this quotient. At a set of indices in the ultrafilter it is represented by a nonzero polynomial of the fixed degree, evaluated at the distinct numbers \(a^x\). At most that many points on each line are lost. Take the reciprocal on all other entries. This gives a two-sided inverse modulo the discarded subspace. Thus the space is a vector space over the rational function field \(\mathbb F(X)\). By (TS7), \(Y,Z\) act semilinearly, with coefficient automorphisms \(\sigma_Y:X\mapsto aX\) and \(\sigma_Z:X\mapsto bX\), where \(b\in\mathbb F^\times\) is the class of \(a^{L_n}\). Both fix \(\mathbb F\), and the class \(c\) of the \(c_{L_n}\) is nonzero. There is no numerical passage to a limit of these possibly very small or large scalars.

The \(\mathbb F(X)\)-span \(V\) of all \(U w\) for words in \(Y^{\pm1},Z^{\pm1}\) is nonzero and finite-dimensional. Indeed if \(m\) words of length at most \(s\) give independent vectors over \(\mathbb F(X)\), multiplying each by \(1,X,\ldots,X^{s^3-1}\) gives \(ms^3\) independent vectors over \(\mathbb F\). The bound (TS6) is valid over \(\mathbb F\) too: a finite collection larger than the bound has a dependence at each index, and one can choose dependence coefficients with some coefficient equal to one, with the same coefficient position on a set in the ultrafilter. Those relations survive the quotient. Hence \(m\le C_1\) at every \(s\).

In a basis of \(V\) write \(Y=D_Y\sigma_Y\), \(Z=D_Z\sigma_Z\), with invertible matrices over \(\mathbb F(X)\). The coefficient automorphisms commute. By the last identity of (TS7), for \(m=\dim V>0\),
\[
       \det D_Y\,\sigma_Y(\det D_Z)
            =(cX)^m\,\det D_Z\,\sigma_Z(\det D_Y).
\]

Order at the indeterminate \(X=0\) is unchanged by either coefficient automorphism. The displayed identity changes the order by \(m\), a contradiction. This proves uniformly bounded support on each isolated line, and by §14.1 on the entire row.

### 14.4. Critical packing without simultaneous interpolation

Fix a hidden site \(z\). For each frequency \(v\) with \(r_z(v)\ne0\), the bounded-support result and the two triangular diagonal operations now isolate the coordinate row at \(v\) using signed length at most a fixed \(b\). Use **one common right multiplier** \(V\) from (TS1) for the whole ball of radius \(b\), independently of \(z,v\). Then \(\mathcal R_V\) takes all these pure coordinate rows to distinct pure coordinate rows up to nonzero scalars. Each lies in the span of the actual evaluation rows within a fixed jump radius of the corresponding site.

In the inverse packing argument of §12.3, the batches \(h\in(-m'_s,0)B_\Lambda(s)g_j\) still have a nonzero site of \(J e_{v_h}\) within \(O(s)\) jumps of a selected site for \(g_j\). The bounded-cost row isolation now supplies all the distinct pure directions of these batches simultaneously in the enlarged spatial ball, using the common right multiplier. Thus the rank lower bound \(c k s^4\) holds with uniform length constant for arbitrarily many batches. This is exactly the estimate needed in §13. The one-sided predecessor argument and central contradiction there apply unchanged to the two-block group, proving TS2.

## 15. Simultaneous Jordan chains, with arbitrary couplings in the cometric

The one-block choice in TS is unnecessary whenever one block has length at least three. The issue is that a real nonrational cometric can mix many chains in one exponential coordinate. Separate all coordinates of a fixed chain position together, using a positive Gram matrix.

**Theorem TM.** Let \(B\in GL_d(\mathbb Z)\) have all eigenvalues on the unit circle, and take a positive integer \(m\) such that \(C=B^m\) is unipotent. If its Jordan block lengths \(b_a\) include one of length at least three, the exact directed two- and three-arm minimum for the single forward control \(K e_v=e^{-Q(v)}e_{Bv}\), with the generating alphabet of TS, is
\[
                              2+\sum_a b_a(b_a+1)/2 .
\]
If \(C=I\), the minimum is \(d+1\). In the case of several blocks with maximum length two, the argument here gives the lower bound one less than the displayed number. Section 14 resolves the individual two-dimensional case.

It suffices for the lower bound to use the control \(K^m\), since it is available by blank insertion and costs \(m\) original jumps. Its positive definite quadratic form is the sum along that finite orbit. Use the notation \(B=I+N\) again for this unipotent linear part, with matrix of the new form denoted by \(A\). The upper bound is TB, including for the original finite extension. In the finite-order case the blank power itself is ordinary heat and §6.1 applies.

Use integral chains \(w_{a,1},\ldots,w_{a,b_a}\) with \(Nw_{a,i}=w_{a,i-1}\), \(w_{a,0}=0\). The translation weight of coordinate \(x_{a,i}\) is \(l_{a,i}=b_a-i+1\). The same word metric and cone comparisons of §13 hold for the direct list of chains. At each position \(i\) take all chains \(a\) with \(b_a\ge i\). Commuting \(b_a+i-1\) times from the translation by \(w_{a,b_a}\) as in (TS3) gives a pure covector \(\lambda_{a,i}\) at lower-central weight \(b_a+i=l_{a,i}+2i-1\). It vanishes on all \(w_{c,j}\) with \(j<i\), and
\[
          \lambda_{a,i}(w_{c,i})
                    =2(-1)^{i-1} w_{a,1}^{\,T} A w_{c,1}.
                                                                  \tag{TM1}
\]
Here \(A\) in the pairing denotes the quadratic matrix in the common ambient coordinates. Indeed in (TS3) the minimal dual difference exponent \(i-1\) occurs only from the terminal term \(N^{b_a-1}w_{a,b_a}\), and \((B^{-1}-I)^{i-1}w_{c,i}=(-1)^{i-1}w_{c,1}\). After removing the common sign the matrix is positive definite on that list of chains.

Proceed from the largest position \(i\) down to one, conditioning on all previously fixed larger positions. On these conditioned labels, the exponent vectors of (TM1) have constant offsets plus an invertible symmetric definite matrix applied to the current coordinates. The offsets are irrelevant column factors in the evaluation matrix. On a translated block of current coordinates with widths \(O(s^{l_{a,i}})\) in their bounded-denominator rational grid, monomials in the corresponding exponential functions with signed indices \(|m_a|\le C s^{l_{a,i}}\) interpolate exactly. Subtract one row point as center, clear the common denominator to get integer indices from the row displacements, and use the positive exponential Gram matrix as in §6.1, reversing the common sign as needed.

One outside point can be adjoined by increasing all degree bounds by one, by the same one-point extension argument and separation of coordinates. Consequently a union of \(D\) such blocks admits interpolation with bounds \(O(D s^{l_{a,i}})\) per coordinate. For any target take one cardinal interpolant on its own block and a function equal to one at the target and zero on each noncontaining block. Alternatively, partition the points into disjoint subsets of the stated blocks before applying the one-point extension. The factors are signed group diagonals whose powers satisfy (TP2).

Start at a sufficiently large integral multiple of the head \(w_{a,b_a}\) of a longest chain, as in §12.3. In each of \(k\) balls of radius \(s\), there are \(O(s)\) possible time coordinates and at each fixed time the translation bounds give one block of the indicated widths. For \(i\ge2\) it therefore suffices to use exponents \(O(k s^{l_{a,i}+1})\), at signed cost \(O(s)\) uniformly for sufficiently large \(s\) in terms of \(k\), since \(l_{a,i}+2i-1>l_{a,i}+1\). Before reaching \(i=1\) the time is fixed by the second-to-last coordinate in a longest chain, exactly as in §12.3, provided its length is at least three. There are now just \(k\) blocks at that time, with required indices \(O(k s^{l_{a,1}})\), still within the available weight \(l_{a,1}+1\). Multiplying these conditional selectors over positions gives the full point selector at uniform signed cost \(O(s)\).

A common power of \(B\) preserves this argument because on each position it merely translates all coordinates by a vector fixed by the already conditioned higher positions. Thus the output displacement correction and the preceding-balls proof of §§12–13 apply with no change. When the longest length equals two the \(i=1\) calculation without fixing the time is still \(O(s)\) for \(k=1\), giving the stated noncritical bound. This proves TM.

## 16. All square-zero shears by a multivariate row argument

The one-line determinant in §14 extends to arbitrarily many two-blocks and arbitrarily many fixed coordinates. An extra issue is that a row might occupy a large set lying on a low-dimensional relation between its exponential coordinates. The support of such a relation can be shifted. Either many independent translates occur or there is a nontrivial stabilizer, which supplies the valuation in the determinant contradiction.

**Theorem TN.** For any single forward integral torus automorphism \(B\) followed in the operator convention of TS by one fixed positive definite Gaussian multiplier, with the two generating quadratures of every lattice direction, suppose all eigenvalues have unit modulus and choose \(m\ge1\) with \(C=B^m\) unipotent. If \(C\ne I\), let \(b_a\) be its block lengths. Then in this unit-modulus case the directed two- and three-arm minima coincide and are exactly
\[
                       1+\sum_a t_{b_a}
                             +\mathbf1_{\{C\ne I\}},
                  \qquad t_b=b(b+1)/2.                          \tag{TN1}
\]
When \(C=I\) all blocks in the sum have length one. No reverse experiment or tail restriction is used. The upper bounds follow from TB and the lower bounds outside the remaining square-zero case follow from TM. We now prove that last case.

### 16.1. Uniform isolation of the second coordinates

Pass to the blank power as in TM and write \(B=I+N\), \(N^2=0\), \(\operatorname{rank}N=r\ge1\), in integral Jordan chains. There are \(r\) two-blocks and \(a\ge0\) one-blocks. Write the coordinates as \((x,z,y)\), with \(x,y\) the first and second positions in the two-blocks and \(z\) the fixed one-block positions. Thus \(B(x,z,y)=(x+y,z,y)\). The translation exponent is \(q=3r+a\), and the group degree is \(p=q+1\). Suppose there is a placement in dimension \(p\), including any smaller placement by padding. The signed row rank bound (TS5) holds with exponent \(p\).

We first show that each row has nonzero entries at only uniformly boundedly many \(y\) values. Otherwise at each sufficiently large \(s\) one could find a single row with \(s^2\) occupied \(y\)-values mutually separated by more than \(3s\) in sup norm, since the coordinate denominators are bounded. Choose one occupied point for each. Around these points take translated integer boxes in the chain coordinates of widths \(s^2,s,s\) in \(x,z,y\) respectively, meaning the increments in each coordinate range independently between the negative and positive bound. There are \(\gtrsim s^{q+2}\) points.

Each increment is available as a signed affine shift up to a nonzero multiplier in cost \(O(s)\). In the \(x\) directions use powers through \(s^2\) of the commutator shifting by the first member of a two-block, by (TP2). The remaining directions use unit translations. The row-action convention may reverse the desired direction, for which inverse words work. A generic linear combination of such shifts of the row is nonzero at every tested box point, by avoiding finitely many hyperplanes. Now the joint \(y\)-coordinate interpolation of (TM1) works on their union at degree \(O(s^3)\) per variable: use the \(s^2\) translated \(y\)-boxes and multiply their cardinal or one-point extension tests. The available weight is four. Conditional on a selected \(y\), just one box remains, so the first-position interpolation uses degrees \(O(s^2)\) in the \(x\) variables and \(O(s)\) in the \(z\) variables, below their weights three and two. In all applications (TM1) gives the same positive Gram pairing after the harmless sign and offset corrections. This would give \(s^{q+2}\) independent row directions up to fixed factors at cost \(O(s)\), a contradiction. Thus one can isolate any one occupied \(y\) in the full row at uniformly bounded cost using the jointly separating diagonal functions.

### 16.2. A prime ideal attached to unbounded support

Write \(u=(x,z)\), \(m_0=r+a\), and let \(G\) be the positive definite Gram matrix of the form on these first positions. Give the coordinates weights \(l_i=2\) on \(x\), \(l_i=1\) on \(z\), and put \(b=\sum l_i=2r+a\). On an isolated \(y\)-slice use the diagonal variables
\[
          X_i(u)=\exp(-2 e_i^T G u),\qquad 1\le i\le m_0 .
\]
Their integer powers through \(s^{l_i+1}\) in absolute value have signed cost \(O(s)\) by (TM1), up to a scalar depending on \(y\). Here \(e_i\) denotes a coordinate vector. The available signed actions on the slice also include all fixed integer translations \(Y_v w(u)=w(u+v)\) and
\[
                   Z w(u)=e^{-Q(u,y)}w(u+\bar y),
                        \qquad \bar y=(y,0),
\]
with inverses, where \(Q\) is expressed in these coordinates. They preserve the admissible slice lattice. For any fixed constant \(C\), the rank of all slice-preserving signed words of length at most \(Cs\) applied to the isolated row is at most
\[
                              C' s^{b+1}.                       \tag{TN2}
\]
Indeed translate the entire resulting span into \(s^r\) distinct \(y\)-slices by pure translations costing \(O(s)\), and divide the original row bound \(O(s^{3r+a+1})\) by this number.

Assume some sequence of isolated rows has support sizes tending to infinity. Use the field \(\mathbb F\) and quotient by uniformly bounded supports from §14.3, now with the whole \(u\)-lattice of each slice and possibly varying \(y\). The row sequence defines a nonzero vector \(w\). Work over the Laurent polynomial ring
\[
                      R=\mathbb F[X_1^{\pm1},\ldots,X_{m_0}^{\pm1}]
\]
acting by multiplication. The actions \(Y_v,Z\) are invertible and semilinear on this module. On coefficients their automorphisms scale the indeterminates by nonzero constants of \(\mathbb F\).

Among nonzero vectors of the form \(f w\), \(f\in R\), take one \(w_0\) with maximal annihilator \(P\), possible since \(R\) is Noetherian. This proper ideal is prime. If a product kills \(w_0\) but the first factor does not, then multiplying by the first factor cannot strictly enlarge the annihilator and therefore the second factor belongs to it. At least one indeterminate is transcendental modulo \(P\) over \(\mathbb F\). Otherwise a nonzero univariate polynomial for each coordinate would restrict the support of \(w_0\), modulo the discarded sets, to a uniformly bounded number of possible values of the coordinate tuple. These tuples separate \(u\) by invertibility of \(G\), contradicting nonzero \(w_0\). All linear rank bounds for fixed finite lists at a given \(s\) pass to \(\mathbb F\) exactly as in §14.3. Replacing \(w\) by \(w_0\) costs only a fixed additive amount before allowing the \(O(s)\) words.

### 16.3. Growth forces a one-dimensional stabilizer

Write \(S\subset\mathbb Z^{m_0}\) for the stabilizer of \(P\) under the coordinate scalings induced by translations \(Y_v\). Write \(t=\operatorname{rank}S\) and \(t_2\) for the rank of its intersection with the \(x\)-space. Among the translations
\[
              |v_i|\le s^{l_i},\qquad v_i\in\mathbb Z ,
\]
there are at least \(c s^{b-t-t_2}\) distinct translates of \(P\). Indeed each coset uses at most \(C s^{t-t_2}\) distinct \(z\)-projections, and for each such projection at most \(C s^{2t_2}\) distinct \(x\)'s, by lattice rank. Use for each chosen translation its signed lift of cost \(O(s)\) from §16.1. The extra nonvanishing weight does not change its action on the ring.

Submodules arising from different translates of \(P\) here give independent contributions. Different translated prime ideals are incomparable, since a strict inclusion would iterate to a strictly increasing chain under a scaling automorphism. For a finite set of distinct such ideals, to isolate one in a putative dependence multiply by a product of polynomials lying in each of the others and outside the chosen one. This kills the other terms and cannot kill a nonzero vector with exactly the chosen annihilator. For a cyclic submodule generated by a vector with prime annihilator, every nonzero element has that same annihilator, by primality.

If \(t=0\), one transcendental coordinate supplies at least \(s^2\) independent monomials at cost \(O(s)\) on each of the \(\gtrsim s^b\) translates. Their independence on all translates follows from the scaling actions. This contradicts (TN2). If \(t>0\), choose \(t\) coordinates whose linear forms \(e_i^T G\) on the real span of \(S\) are independent, including \(t_2\) of the \(x\) coordinates. The latter choice is possible since the \(x\)-principal block of \(G\) is positive definite on the \(x\)-space. Extend these forms to a basis of the restricted dual by using the whole matrix.

Distinct monomials in these selected coordinates are independent modulo \(P\). In fact the \(S\)-action preserves \(P\) and gives distinct multiplicative characters on the different monomials, by linear independence of the restricted forms. On every finite set of distinct monomials choose one \(v\in S\) separating the finitely many weights by avoiding proper linear hyperplanes. Powers of its action give the Vandermonde separation. Each monomial is a unit, so no nonzero coefficient can survive a relation modulo \(P\). The same proof applies on every translate. Powers up to \(s^{l_i+1}\) therefore give at least \(s^{2t+t_2}\) independent directions per translate. Multiplying by the count of translates gives a lower bound \(c s^{b+t}\), so (TN2) forces \(t=1\). The same bound with an additional factor of order \(s\) would hold if no positive power of the scaling of \(Z\) sent \(P\) to a translate by a fixed integer vector.

Indeed one could then take all powers \(Z^j,\ 0\le j<s\), together with the chosen translations, and all the resulting annihilators would be distinct, since the coordinate scalings commute. Thus for some fixed \(k>0\) and \(u_0\in\mathbb Z^{m_0}\), the operator \(T=Y_{u_0}Z^k\) preserves \(P\) on coefficients.

### 16.4. The determinant contradiction

Fix nonzero \(v\in S\) and write \(Y=Y_v\). Take the \(R\)-module spanned by words in \(Y^{\pm1},T^{\pm1}\) applied to \(w_0\). All these vectors are killed by \(P\). Localize over \(R/P\) to its fraction field \(K_0\). The resulting vector space is nonzero since the annihilator of \(w_0\) is exactly \(P\), and is finite-dimensional. To see finiteness, take any \(m\) word vectors independent after localization. On the original module the span of these vectors over \(R/P\) is then free of rank \(m\). Repeat §16.3 using these vectors in place of \(w_0\) and then their images under each chosen translation lift. The extra multiplier in a lift is harmless because the action is semilinear and invertible. Each translated free submodule has every nonzero element with its own exact prime annihilator. The multiplicity count acquires a factor \(m\), giving \(c m s^{b+1}\) independent vectors over \(\mathbb F\) at cost \(O(s)\). Choose \(s\) larger than the lengths of this finite list of words and their fixed preparation. The cost constant and \(c>0\) are independent of \(m\), so (TN2) bounds \(m\).

On \(K_0\) use the real grading of Laurent monomials
\[
                      \deg X^\lambda=v^T G\lambda .
\]
Since \(Y\) preserves \(P\), the same Vandermonde separation by powers of \(Y\) shows that every homogeneous part of every polynomial in \(P\) lies in \(P\). Thus the quotient is graded. Least occupied degree is additive on nonzero products by the domain property and defines an order on fractions by subtraction.

Both coefficient automorphisms preserve this order because they scale indeterminates. Directly from the Gaussian formula \(YZ=c X^v ZY\) for a nonzero scalar \(c\in\mathbb F\), using \(X^v=\prod_i X_i^{v_i}\). Hence
\[
                         YT=c' X^{kv}TY
\]
for another such scalar. On the finite nonzero localized space the two semilinear actions have invertible matrices and commuting coefficient automorphisms. Taking the determinant as in §14.3 and applying the homogeneous order would give zero equal to the positive number
\[
                   (\dim_{K_0} V)\,k\,v^T Gv ,
\]
where \(V\) is that localized space. This is impossible. We have proved a uniform finite bound on the support size on each isolated \(y\)-slice, hence on the entire evaluation row.

As in §14.4, a uniformly finite row admits bounded-cost diagonal isolation of each frequency, since the exponent coordinates of (TM1) jointly separate all the points. The common right multiplier of (TS1) turns this into a uniform rank estimate on all the disjoint batches. The predecessor-ball and central-direction proof of §13 applies to this nonabelian one-time group with any number of chains. This proves TN.

## 17. General noncommuting forward semigroups with one return word

The extra control needed to make all-group interpolation easy in the directed common-root problem can be just **one** ordinary heat blank. In particular the individual dynamical generators need never be observed in reverse. More generally the return can have finite linear order.

**Theorem TRF.** Take the finite family of forward positive definite Gaussian controls of [TF](review-tails.md), the generating alphabet, and assume \(H\) virtually unipotent as in that theorem. If a nonempty positive word of the linear parts has finite order, then the exact directed two- and three-arm minimum is \(p+1\), with \(p\) the growth degree of \(\Gamma=\mathbb Z^d\rtimes H\). The lower bound has no tail restriction. This applies, for instance, to arbitrary forward elementary upper shears together with one ordinary heat control at a fixed width. In dimension four the three forward simple shears and that one heat control force and admit \(21\) coordinates. No inverse shear and no variable widths are needed.

**Proof.** Power the indicated word to obtain a blank with identity linear action, hence an ordinary heat with some positive definite form \(Q\). Denote that list by \(D\). Pass to the finite positive unipotent generating family of TF §9, retaining \(D\). This change preserves the affine degree by finite index, and every new command has bounded cost in the original experiment. If \(H\) is finite the ordinary heat alone gives the lower bound, by §6.1. Otherwise the affine group of the reduced family is nonabelian torsion-free nilpotent. Work in the formal signed group of monomial operators as in §12.1. The signed group is nilpotent by the same triangular representation, now with all the generators at once. The projections to the affine group are onto, and the positive clearing lemma applies on either side. There is full reach by the right-hand version, as in §12.1.

On any \(k\) right-invariant affine balls of radius \(s\ge2k\) the signed group supplies diagonal interpolation at cost \(C s\), with the constants independent of the centers and of \(k\), at the remote starting frequencies of [TG-B](review-tails.md). In fact the proof of TG-A may use \(W^{-1}\) instead of the unavailable \(W^*\) to conjugate each pair of diagonal lists. The difference is again pulled back by the affine action. All lists at this point have signed length. The original determinant and low-degree interpolation proof of TG-B uses only the resulting multipliers and is unchanged.

Write \(w_s\) for the projected linear action of a common **left** clearing word for all these selectors. It has length \(O(s)\). The repaired lists output the selected input labels moved by \(w_s\). To use them at \(k\) centers \(g_j\) with a selected nonzero site for each center, take another left clearing word with projected action \(v_s\) at a radius sufficient for every affine word \(b^{-1}w_s^{-1}\), \(|b|\le s\). This is still \(O(s)\), by the fixed generator lifts. Use as input batches exactly
\[
                     B_\Lambda(s)\,v_s^{-1}g_j .
\]
For a batch element \(h=b v_s^{-1}g_j\) one has
\[
              g_j(w_s h)^{-1}=v_s b^{-1}w_s^{-1}.
\]
It therefore has a positive implementation of cost \(O(s)\). By support propagation, the output \(w_sh\) of the repaired selector has a nonzero site within that many jumps of the site for \(g_j\). There is no circular choice of the centers: the signed cost was uniform in them. At fixed largest scale only finitely many batches and displacements need be considered when choosing the common remote frequency. The batches are disjoint for center separations above a fixed multiple of \(s\). This gives the diagonal rank test and \(n\ge p\), and in the critical case the same inverse packing bound as §12.3.

For the critical selection use the Pansu limit of [TG §4.3](review-tails.md), anchoring at one common **successor** by left clearing as in §13. The only change needed in §13 is that an arbitrary Gromov–Hausdorff approximation need not preserve multiplication. Here is a purely metric replacement for its common predecessor balls. Take scaled lifts \(g_L,h_L\) of a pair of selected points at limit distance \(r>0\). Put \(s=\lceil C rL\rceil\), with \(|h_L g_L^{-1}|\le s/4\) for large \(L\). Let \(u_s\) be a common **right** clearing action for all affine words of length at most \(s\), with fixed cost adjustment for the chosen lifts. Then the set
\[
                 u_s^{-1} B_\Lambda(\lfloor s/2\rfloor)g_L
\]
has cardinality at least \(c s^p\) and is contained within \(C's\) of \(g_L\). Each member is a common predecessor of \(g_L,h_L\) by positive lists of cost \(O(s)\), as seen by multiplying its inverse on the left by either point. The limit compact set along a further Hausdorff subsequence lies in a ball of radius \(C''r\) about the first limit point and has Haar measure at least \(c' r^p\).

Indeed for each fixed \(\delta>0\) any cover of the limit set by finitely many radius-\(\delta\) balls gives a cover of the corresponding large finite sets by the same number of balls of radius \(O(\delta L)\) in the original group, by vanishing metric distortion. Each covers at most \(C(\delta L)^p\) vertices. Thus the limit requires at least \(c(r/\delta)^p\) balls. A maximal separated subset and disjoint half-radius balls give a lower bound \(c'r^p\) on the measure of the \(\delta\)-neighborhood for all small \(\delta\). Compactness gives the same bound on the set.

This positive fraction is all the density argument in §13 requires. Each point of the limiting predecessor set has a support fiber containing a site near each selected value by approximation with the common predecessors. Intersecting the set with \(E\) as in §13 gives the Lipschitz estimate on \(E'\). Central collapse now excludes \(p\), since the graded group is nonabelian. Restriction of the three-arm upper model in TB proves the asserted minimum. The same proof works if the ordinary heat blank exists only as a **signed-group** element with positive definite quadratic multiplier after the unipotent reduction. In that case use right clearing for full reach, and, for finite linear group, the actual positive finite-order return already available.
