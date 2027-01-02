# Two separated coordinates suffice for three arms

**Theorem BA.** For the analytic binary family of [BH](branches.md), after one sufficiently small fixed positive contrast choice, there is an irreducible reversible countable model on **two** separated Euclidean coordinates matching every star through order three, with arbitrarily long branch records and all waiting gaps in a common ray \([s_*,\infty)\). The steps are positive semidefinite and commute. They have common stationary probability with exponential position tails, fixed finite jump cap and any prescribed positive minimum separation. Nonempty compositions are allowed. On a nondegenerate common late interval the minimum reversible dimension is exactly two, already for ordinary words. The first impossible countable star order is four without any placement or reversibility requirement on that obstruction.

The improvement over BS is to give each frequency several locally supported slots. Their transport couplings handle the designated likelihood. Three additional families of paths place all other required triples in the same two coordinates, with no extra coordinate indexed by the first frequency.

## 1. Hypotheses and a bounded-occupancy placement of centers

We use the smooth reached space \(H\) with orthonormal basis \(1,\phi_i\) from BH §8, chosen in the rotating frequency blocks. Write \(n_i\in\mathbb Z_{\ge0}\) for folded frequencies and \(E_i>0\) for the nonconstant energies. There are boundedly many basis vectors per frequency, the functions are uniformly bounded, \(E_i=n_i^2+O(n_i+1)\), and the nonconstant part of the binary likelihood is in the span of the indices \(J_0=\{i:n_i\le2\}\). For
\[
                         T_{ijk}=\int\phi_i\phi_j\phi_k
\]
the entries are uniformly bounded. A nonzero entry with frequencies sorted as \(a\le b\le c\) requires \(c=a+b\). This follows by integrating the signed frequency products in \(x\) after using the rotating fiber coordinates, in which both volume density and common denominator are independent of \(x\). In particular \(T_{mij}\ne0\) with \(m\in J_0\) implies \(|n_i-n_j|\le2\). The choice within equal-energy eigenspaces must respect the designated frequencies.

Use locations \(z\in\mathbb Z^2\) with probability \(\mu_z=c_\beta\beta^{\|z\|_1}\), \(0<\beta<1\). We construct random paths \(X_n\in\mathbb Z^2\) with the following properties:
\[
 \begin{gathered}
  X_0=X_1=X_2,\qquad \mathbb P(X_0=z)=\mu_z,\qquad
  \|X_{n+1}-X_n\|_\infty\le C,\\
  p_n(v)=\mathbb P(X_n=v),\qquad
                  \sup_v\#\{n:p_n(v)>0\}<\infty .
 \end{gathered}                                                      \tag{BA1}
\]
The extra requirement is that for integers \(3\le a\le b\) at \(z=(a,b)\),
\[
     p_a(z)\ge c\,\beta^b,\qquad p_b(z)\ge c\,\beta^a,\qquad
                         p_{a+b}(z)\ge c\,2^{-a}.
 \tag{BA2}
\]

**Background paths.** These are the only geometric input needed from [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). For the half-line graph on \(n=0,1,\ldots\) with edges of length at most two and core \(0,1,2\), take its anchored placement in dimension two. This graph has uniform linear ball growth, satisfying the stated growth restriction with room to spare. From each starting location \(z\), use \(X_n=F_n(z)\) there for \(n>2\), with \(X_n=z\) for the first three labels. The anchored placement has bounded total occupancy of pairs (label, cell) at each rounded location. It has bounded displacement on successive labels for the same starting point, including the first noncore step by (S5). These are exactly the two uniform bounds of (BA1).

**Additional paths.** After sampling \(X_0\), reserve the following disjoint choices conditionally on the starting point, assigning all leftover mass to the background path. Keep \(X_n=X_0\) through \(n=2\), and for \(n\ge3\) use the listed positions.

* If \(X_0=(0,b)\), \(b\ge3\), use the path \(X_n=(n,b)\) with conditional probability \(1/4\).
* If \(X_0=(a,0)\), \(a\ge3\), use the path \(X_n=(a,n)\) with conditional probability \(1/4\).
* If \(X_0=(0,0)\), for each \(a\ge3\) use the path \(X_n=(\min(n,a),n-\min(n,a))\) with conditional probability \(2^{-a}\).

The first exceptional step has length at most three. Each location sees at most one new label per additional family, since the labels respectively equal the first coordinate, the second coordinate and their sum. These paths give (BA2). For \(|n-k|\le2\) let \(\lambda_{nk}(v,w)=\mathbb P(X_n=v,X_k=w)\). These are couplings of \(p_n,p_k\) of uniformly bounded displacement. In particular their definition is independent of which of the labels \(0,1,2\) is used for a low argument, since the first three positions agree exactly.

The paths here are a device for specifying static spatial weights. They do not describe microscopic trajectories or additional times in the word experiment.

## 2. Local moments on each cluster

Take a fixed integer \(R\ge 2C+1\) for (BA1). For \(p_n(v)>0\) let \(B_{nv}\) be the singleton \(\{v\}\) for \(n\le2\), and otherwise the lattice cube of sup radius \(R\) centered at \(v\). Write \(L_{nv}=|B_{nv}|\) and
\[
    b_{nv}(z)=\frac{\mathbf1_{B_{nv}}(z)}{\sqrt{L_{nv}\mu_z}},
       \qquad u_{nv}(z)=\sqrt{p_n(v)}\,b_{nv}(z).
 \tag{BA3}
\]
Then \(\sum_z\mu_z b_{nv}(z)^2=1\). For a low label \(u_{nv}(z)=\mathbf1_{\{v\}}(z)\). Every pair with \(\lambda_{nk}(v,w)>0\) has intersecting cubes, including when one cube is a singleton.

For every index \(i\) create one slot \((i,v)\) for each \(v\) with \(p_{n_i}(v)>0\), present at \(z\) precisely for \(z\in B_{n_i v}\). By (BA1) and bounded frequency multiplicities, at most a fixed number of slots occur at any \(z\). We will use, conditionally on \(z\), centered orthonormal random variables \(A_{iv}\) for the present slots, with absent variables zero. The desired lifting of basis vectors is
\[
              U1=1,\qquad
              U\phi_i(z,\cdot)=\sum_v u_{n_i v}(z) A_{iv}.
 \tag{BA4}
\]
The slot variables on different clusters need not belong to a common probability space. The full probability space is the disjoint union with outer probability \(\mu\). Thus \(U\) is isometric by (BA3), and for \(m\in J_0\) the lifted value at \(z\) is exactly \(A_{mz}\).

Prescribe the following symmetric conditional third moments, setting all unlisted entries to zero.

**At least one designated index.** For \(m\in J_0\) and \(T_{mij}\ne0\) abbreviate \(n=n_i,k=n_j\). For each pair \(v,w\) with \(\lambda_{nk}(v,w)>0\) select a single location \(z\in B_{nv}\cap B_{kw}\), using the same symmetric rule throughout, for instance the lexicographically least location of the finite intersection. Only at this location prescribe
\[
 \mathbb E_z[A_{mz} A_{iv} A_{jw}]
               =\frac{T_{mij}\lambda_{nk}(v,w)}
                         {\mu_z\,u_{nv}(z)u_{kw}(z)} .
 \tag{BA5}
\]
If another index in the triple is low its center must also be \(z\), and exchanging the designated index makes no change since low positions are identical. For all three low arguments the formula simply gives \(T_{mij}\). This prescription is uniformly bounded: the denominator is \(\sqrt{p_n(v)p_k(w)/(L_{nv}L_{kw})}\), whereas the coupling weight is at most the geometric mean of its two marginals.

**No designated index.** Sort the three underlying indices with a fixed tie break, writing \(n_i=a\le n_j=b\le n_k=a+b\), since only nonzero \(T_{ijk}\) are needed. At the single location \(z=(a,b)\), use precisely the center \(z\) for all three slots. Prescribe
\[
 \mathbb E_z[A_{iz} A_{jz} A_{kz}]
                =\frac{T_{ijk}}
                  {\mu_z u_{a z}(z)u_{b z}(z)u_{a+b,z}(z)} .
 \tag{BA6}
\]
All three slots exist by (BA2). The denominator is
\[
       \frac{\sqrt{p_a(z)p_b(z)p_{a+b}(z)}}
                         {\sqrt{\mu_z}\,(2R+1)^3}
                   \ \ge\ c'\,2^{-a/2}.
\]
This uses the product form of \(\mu_z\), canceling the two axis costs exactly. If \(i=j\), (BA6) uses the same slot twice, so in expanding (BA4) this term occurs once.

**Realizing the moments.** Every prescribed entry \(D\) is at most \(C_1 2^{n_{\min}/2}\) in magnitude for the least frequency among its three slots. Here is a direct check of the conditional packet argument of BS. For each nonzero entry modulo permutations let \(m\) be the product of factorials of repeated slots, and set \(L=C_2 2^{n_{\min}/2}\). Allocate a separate packet of mass \(|D|/(m L^3)\). In it put \(L\epsilon,L\eta,L\operatorname{sgn}(D)\epsilon\eta\) in the three slots with independent symmetric signs \(\epsilon,\eta\), summing contributions if slots coincide. The only nonzero cubic sign average uses each of the three sign types once, producing the factor \(m\) for repeated slots. This gives exactly the prescribed entry, zero other cubic entries and diagonal covariance with cost \(|D|/(mL)\) per occurrence. Since the number of active slots is uniformly bounded, a fixed large \(C_2\) leaves at least half of every variance and of the probability mass unused. Fill each remaining variance by its own symmetric single-slot packet of fixed large amplitude, with remaining mass at zero. This gives uniformly bounded cluster cardinality and
\[
                              |A_{iv}|\le C_3 2^{n_i/2}.
 \tag{BA7}
\]

Averaging the products (BA4) over all clusters proves
\[
                \mathbb E[(U\phi_i)(U\phi_j)(U\phi_k)]=T_{ijk}.
 \tag{BA8}
\]
In (BA5) the sum is the total mass of the coupling times \(T_{mij}\). In (BA6) the entire contribution occurs at one location and one ordered choice of slots in (BA4). Products involving \(1\) follow from isometry.

## 3. Propagation, positivity and sharp dimension

Take a lazy Metropolis kernel \(B\) on the locations with stationary law \(\mu\), for instance
\[
       B(z,z')=\epsilon_0\min(1,\mu_{z'}/\mu_z)
               \quad (0<\|z-z'\|_\infty\le2R)
\]
with zero beyond this radius and diagonal chosen to give row sum one. Fix \(\epsilon_0>0\) small enough that the diagonal is at least one half. This kernel is reversible, positive semidefinite and bounded below by a fixed positive constant on all pairs within range by the two-sided bound on local mass ratios. On \(L^2(\mu)\) use the rank-one projection \(W_{nv}\) onto \(b_{nv}\). Its matrix has entries \(\mu_{z'} b_{nv}(z)b_{nv}(z')\), vanishing outside the same range and uniformly bounded there by (BA3). Thus
\[
                         0\le W_{nv}(z,z')\le C_4 B(z,z')
 \tag{BA9}
\]
entrywise. Use the scalar carrier \(B\) on within-cluster constants and independent channels \(e^{-s E_i} W_{n_i v}\) on the indicated slot coefficients. More explicitly, for a site function \(G\) write \(G_0(z)=\mathbb E_z G\), \(G_{iv}(z)=\mathbb E_z(A_{iv}G)\), and set
\[
              P_s G=B G_0+\sum_{i,v}e^{-sE_i} A_{iv}
                                             W_{n_i v} G_{iv}.
 \tag{BA10}
\]
Inside a missing slot all the corresponding functions are zero. The scalar and slot spaces are mutually orthogonal by construction, and on the orthogonal remainder the operator vanishes. Hence these steps commute, are self-adjoint and positive semidefinite and fix \(1\).

For a transition from an atom in cluster \(z\) to an atom in \(z'\), divide the kernel by the terminal conditional mass. The result is \(B(z,z')\) plus the signed sum in (BA10) with two factors \(A_{iv}\), one at each end. Its correction has absolute value at most
\[
         C_4 C_3^2\, B(z,z')\!
          \sum_{\text{slots active at } z} e^{-sE_i}2^{n_i}.
\]
The number of slots is uniformly bounded and the supremum of the summands tends to zero by the energy growth. Thus for all \(s\ge s_*\) the steps are stochastic and strictly positive on every pair of atoms within the prescribed carrier connections. This proves irreducibility and stationarity. Use bounded distinct offsets for the uniformly bounded number of atoms in each enlarged lattice cell, then scale the whole placement once. This gives arbitrary prescribed positive separation, a common finite jump cap and exponential position tails.

Write \(K_s\) for the smooth heat on \(H\). By (BA3) and (BA10), \(P_s U=U K_s\). The crucial second identity is
\[
             P_s M_{U\phi_m}U=U K_s\,\operatorname{proj}_H M_{\phi_m}|_H,
                       \qquad m\in J_0 .
 \tag{BA11}
\]
On input \(1\) this follows from the first identity. For input \(\phi_i\) the scalar term of the product is \(\delta_{mi}\) in **every** cluster since \(m\) is low. For the \(j,w\) output channel before applying its heat scalar, the coefficient of \(b_{kw}\), \(k=n_j\), is
\[
 \begin{aligned}
  \sum_{z,v}\mu_z b_{kw}(z)u_{n_i v}(z)
                   \mathbb E_z[A_{mz} A_{iv} A_{jw}]
      &= \frac{T_{mij}}{\sqrt{p_k(w)}}
                        \sum_v\lambda_{n_i,k}(v,w)\\
      &= T_{mij}\sqrt{p_k(w)} .
 \end{aligned}
\]
For \(T_{mij}=0\) the coefficient is simply zero. No entry from (BA6) involves \(m\). Multiplying by \(b_{kw}\) and the heat scalar gives precisely the component of the right side. Thus (BA11) holds on finite inputs and extends by boundedness since the lifted low variables are uniformly bounded.

For sufficiently small fixed positive contrast the binary letter \(b_\epsilon=1/2+\epsilon(b-1/2)\) has a strictly positive realization \(U b_\epsilon\) with strictly positive complement. Its multiplication preserves the smooth reached space, so (BA11) gives the full uncompressed propagation for this letter. Induction over the conditional records starting with positive waits shows that all site columns are \(U\)-images of the smooth columns. Products of late steps are allowed by the same identities, without claiming a semigroup identity for the entire complementary channel. Finally
\[
                       \|U\phi_i\|_\infty\le C e^{C n_i}.
\]
Indeed a path reaching \(v\) at frequency \(n_i\) started within \(C n_i\) of it by (BA1). For \(z\) in the slot cube, summing the possible initial masses gives \(p_{n_i}(v)\le C(1+n_i)^2 e^{C n_i}\mu_z\), and (BA3), (BA7) and bounded occupancy suffice. The first positive heat gap in each branch defeats this growth. Thus the moment identity (BA8) extends to every triple of conditional columns by uniform convergence. Two and one follow by including the constant. This proves the upper bound of BA.

### 3.1. The two independent lower bounds

The ordinary mixed-wait reversible lower bound of BH §8.1 applies to the same binary contrast because the measured linear span is unchanged. For clarity, the unital isometry \(J\) from the reached space to the reversible stationary site space, on columns beginning with heat, satisfies
\(P_s J=J K_s\) and \(P_s M_{\tilde b} J=J K_s M_b\) with the common chosen contrast. At each positive-mass site \(x\) its evaluation row \(v_x\) has mean one. The vectors \(K_s v_x\) lie in the span of the boundedly many neighboring rows, so distinct-exponential independence across a nondegenerate wait interval bounds the number of numerical energies in \(v_x\) by a uniform integer \(B'\). Finite positive-power interpolation on this set gives \(1\) and \(v_x\) in the span of rows within \(B'\) jumps. Taking adjoints of the letter relation and using the same interpolation puts \(b v_x\) within \(B'\) jumps as well. Thus all \(1,b,\ldots,b^j\) lie within \(B'(j+1)\) jumps of every center. Their independence follows from the nonconstant interval of values. The nested-cell loss in [S, §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) excludes dimension one. The lower bound is for a common mixed-wait interval, not for a single isolated clock.

The countable-root exclusion at order four is verified in §5 below. Thus adding the full third star order costs **no extra reversible dimension** over the ordinary late law, and the next order is impossible even after removal of all spacing restrictions.

## 4. The general triangle condition costs only one more placement coordinate

**Theorem BAG.** Under (BH24) and the remaining hypotheses in [branches §10](branches.md), the same late-ray three-arm construction works in **\(r+1\)** separated coordinates. Position tails can be taken stretched exponential. In particular the ordinary and three-arm reversible minima coincide at \(r+1\) on a common late interval for the fully separating examples with sharp ordinary lower bound, such as a flat \(r\)-torus with the first Fourier pairs or a round \(r\)-sphere with the coordinate tuple. The positive contrast is fixed sufficiently small as in BA. The sharper exponential position tails for the exact one-dimensional resonance of BA are proved separately above.

We give the general route construction. Write \(n_i\in\mathbb N_0^r\) for labels, use the sup norm, and designate all modes with \(|n_i|\le D_0\) for a fixed \(D_0\) large enough to include the finite expansions of the measured letters. There are boundedly many indices per label. A nonzero triple involving a designated index forces the other two labels to be within a fixed distance \(L\) by (BH24). Indeed if the designated index is not the smallest then both other labels are bounded by the triangle condition and the size ordering. Our centers are in \(\mathbb Z^{r+1}\), written \(x=(x',s)\). Use
\[
      \mu_x=Z^{-1}\exp\big(-\|x'\|_1-|s|^{1/(2r+1)}\big).
\]
Mass ratios at bounded distances are uniformly bounded above and below. The auxiliary graph of labels with unit sup-norm edges has uniform ball growth of degree \(r\), so [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) supplies a background map \(F_h(x)\) using core \(\{0\}\), with \(F_0(x)=x\). It satisfies
\[
    |F_h(x)-x|\le C_* |h|,\qquad
    |F_h(x)-F_g(x)|\le C_*|h-g|,\qquad
    \sup_v\#\{h:F_h(x)=v\text{ for some }x\}<\infty .
 \tag{BA12}
\]
The second bound follows along graph paths, including the first step from zero. We can increase \(C_*\ge1\) throughout.

For each pair \((a,d)\), \(a\in\mathbb N_0^r\), \(A=|a|>D_0\), \(d\in\mathbb Z^r\), \(|d|\le C(1+A)\) with the constant in (BH24), select a positive integer \(s=s(a,d)\). Require
\[
   s\le C'(1+A)^{2r+1},\qquad
   [s-6C_*A,s+6C_*A]\ \text{pairwise disjoint over all pairs}.
 \tag{BA13}
\]
This is possible by listing in nondecreasing \(A\), since at most \(O((1+A)^{2r})\) pairs occur through radius \(A\). These gaps are essential for bounded occupancy.

We need a fold on label space for each \(a\). Choose an index \(j\) with \(a_j=A\), and for real \(n\in\mathbb R_+^r\) put
\[
   \eta=\min\big(1,\ 2n_j/A,\ \max(0,(4A-|n|)/(2A))\big),
   \qquad h_a(n)=\operatorname{round}\big(|n-\eta a|_{\rm coord}\big).
 \tag{BA14}
\]
Here the final absolute value is coordinatewise, and rounding has any fixed tie rule. On integer labels the map is uniformly Lipschitz and bounded-to-one, sends \(0,a\) to zero, and equals \(n\) for \(|n|\ge4A\). Indeed the unrounded map before absolute values has only a bounded number of affine pieces. Its linear parts are identity, \(I-2a e_j^\top/A\) and \(I+a e_k^\top/(2A)\) for some maximizing coordinate \(k\) of \(n\). The second is an involution; the last has inverse \(I-a e_k^\top/(2A+a_k)\). All these maps and inverses are uniformly bounded in sup norm. Coordinate reflections and rounding give only a bounded number of lattice preimages. In the modified region the output norm is at most \(5A+1/2\le6A\).

Start with \(x\) distributed according to \(\mu\), and let \(X_n=x\) on all designated labels. At higher labels proceed as follows.

* Off the specified levels \(s(a,d)\), take \(X_n=F_n(x)\).
* On level \(s=s(a,d)\), reserve probability \(1/4\) at \(x=(0,s)\) for the path \(X_n=(n,s)\), and probability \(1/4\) at \(x=(-d,s)\) for \(X_n=(n-d,s)\). These choices are disjoint even when the two starting points agree.
* For all remaining probability on this level take \(X_n=F_{h_a(n)}(x)\).

Every path is uniformly Lipschitz as a function of the label, with a constant depending on \(D_0\) to cover the initial plateau. The additional two special paths supply at most two labels at a given location, because the last coordinate determines \((a,d)\). The background and all folded paths supply boundedly many \(h\) at each location by (BA12). If a label was changed by (BA14), its contributing starting level \(s(a,d)\) lies within \(6C_*A\) of the location's last coordinate, by (BA12). Hence by (BA13) there is at most one such pair. The uniform preimage bound for (BA14) proves the required total occupancy. It is harmless that the folds used by **different** paths differ, since the couplings of nearby labels are always taken along a common path.

For any remaining nonzero triple, sort its label norms and write the labels \(a,b,c\) with \(|a|\le|b|\le|c|\), \(d=c-b\). At \(z=(b,s(a,d))\) we have
\[
           p_a(z)\ge\mu_z/2,\quad
           p_b(z)\ge\mu_{(0,s)}/4,\quad
           p_c(z)\ge\mu_{(-d,s)}/4.
\]
The first inequality uses the residual path, since \(h_a(a)=0\). The others use the two distinguished origins on this level. Consequently
\[
                    \sqrt{p_a(z)p_b(z)p_c(z)/\mu_z}
                                 \ \ge\ c_1 e^{-C_1(1+A)} .
 \tag{BA15}
\]
This estimate is independent of the size of \(b,c\). The possibility of coincidences of labels or indices causes no ambiguity. Use a fixed ordering of underlying indices to select the location for each unordered triple. At that location use only the common center \(z\) for the three slots. Even for three coincident indices their product then has one ordered slot term in (BA4).

Now use §§2–3 with these paths, radius large enough for the displacement at label distance \(L\), and the same rank-one averaging. Formula (BA5) is unchanged for triples meeting a designated argument. For all other triples (BA15) bounds the cost of (BA6) by \(C e^{C(1+A)}\), using \(|T_{ijk}|\le\|\phi_i\|_\infty\) for the smallest index and its assumed polynomial sup norm. Choose the packet amplitude a fixed large multiple of \(e^{C(1+A)}\) instead of the power of two in §2. This still gives at most exponential growth in each involved label, and bounded amplitudes for all designated indices. The growth of the profile ratios is likewise at most exponential by uniform path displacement and the local mass ratios. All positivity, uniform convergence and intertwining calculations go through verbatim using \(E_i\ge c|n_i|^2-C\) and polynomial label counts. The common stationary tails are bounded by \(C e^{-c R^{1/(2r+1)}}\) beyond radius \(R\), so (AC2) holds. This proves BAG. For the quoted sharp examples, the ordinary lower bound is [chain-cut §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md) or the mixed-time rank bound, and the triangle condition follows from signed frequencies or nested spherical degree labels as in [branches §10](branches.md). \(\square\)

The four-coordinate label (EC4) for the cubic quotient of [EC](extremal.md) also fits BAG. In fact multiplication by a degree-\(d\) invariant harmonic shifts the normal order by at most \(8d\), independently of the input degree, and the other three shifts are bounded by \(d\). The sup norm of any label is comparable to its harmonic degree since all other labels are at most twice that degree. Self-adjoint pairings then give (BH24). Hence on the cubic quotient the exact minimum reversible placement dimension **five** survives all three-arm tests at sufficiently late common clocks and suitable fixed positive contrast. The least smooth realization remains seven. The same conclusion holds for its products in dimension \(r+1\) on the reversible side, using the bounded-by-degree shift argument in each factor.

## 5. Independent checks of BH, BT and BS

**The four-dimensional hierarchy.** In (BH2), the round trace-free correction contributes its divergence on \(q_i\) and no Hessian term. Integrating by parts against the six conformal Killing generators leaves polynomials of degree at most two, so (BH1) supplies every compatibility condition. On a harmonic gradient or its right-angle rotation the rough Laplacian eigenvalue is \(1-l(l+1)\), giving \(\operatorname{div}C=(2-l(l+1))/2\) on that field. The denominator in the correction never vanishes on the retained degrees. The determinant of the last circle factor cancels the vertical area factor in (BH3), producing the exact density \(w f^2\). With \(\alpha=1/10\) we have \(c=\alpha^2(5+2c)/3=5/298\), so the stated conjugation cancels the quadratic terms. In particular the operator in (BH5) is self-adjoint on the fixed four-dimensional fiber inner product. The base commutators are legitimate on smooth vectors by the heat power domains. The gradient algebra separates the circle: on the two monotone arcs equality of all tested derivatives gives identical analytic germs of the speed as a function of the mark. Integrating the inverse speed gives a local circle isometry, hence a global mark symmetry by analyticity. The two Fourier phases exclude all nonidentity symmetries. At the two extrema distinct values suffice.

**Arithmetic and probes.** In the basis using \(i q_\varphi\) the two off-diagonal entries are \(2n\), and \((D_n+n^2I)F\) is exactly \(2n\alpha\) times the third coordinate. The next two applications recover the second and then first coordinate, and \(F\) supplies the last. I independently computed the characteristic polynomials of these real matrices modulo seven. For \(n=1,2\) I obtain \(z^4+3z^3-3z^2+z\) and \(z^4+z^3+3z^2+z-1\), with gcd one. The real interpolation with eight positive waits is therefore valid at every tick. I also independently expanded \(e^{sD_n}F\) through degree nine by exact rational matrix powers and substituted in the cubic numerator of §6.2. Terms below six vanish. The four coefficient rows modulo 101 in increasing powers of \(t\) are
\[
       (32,84,69,17),\quad(2,34,9,23),\quad
       (72,28,15,91),\quad(84,67,48,0)
\]
with determinant \(75\bmod 101\). These check the separate algebraic-clock comparison. At higher order the first correction to the complex residue has nonzero imaginary part relative to the leading term, since \(C(\zeta)\) is nonreal, giving the asserted two real directions.

**Moment count.** After eliminating odd azimuth terms the coefficient of \(f^{-m}\) has degree at most \(m+2\). At odd branch order \(l\ge3\) the balanced product with \(l-1\) first frequencies and one second frequency has nonzero average by the coefficient of \(\cos(2x)\) in \(\cos^{l-1}x\). Thus all numerator degrees in (BH9) are really tested. At each new order the old common numerator space is divisible by \(\Delta\), and the derivative recurrence gives \(m H_m\equiv(2m-1)C H_{m-1}\pmod{\Delta}\). The roots are simple and \(C\) nonvanishing there. The quotient therefore gains two real dimensions at every step after order three. Polynomial perturbations detect every nonzero functional by uniform approximation, so the stated unbounded hierarchy uses one fixed reference and keeps the metric positive after scaling each finite perturbation. All finite orders together recover \(w\) by the two bounded variables \(1/f,t/f\), with the stated density correction.

**Four leaves and a connecting edge.** The positive internal moments (BH12) with \(n\ge2\) suffice: multiplying the signed spectral difference by the square of the spectral parameter makes every nonnegative moment zero, and injectivity excludes an atom at zero. Thus the common smooth domain gives the derivative identities by spectral calculus. Smooth convergence on both models follows by approximating an inverse on a finite spectral window and then applying a fixed heat smoothing. In the conformal change, \(v\) is a smooth reached vector and every base multiple of an affine expression in \(v\) is again reached. The cost of each horizontal squared error is four. In (BH13) the identity \(Cv=0\) removes the quadratic component of \(b_v\) when paired with \(C\), and \(|b_v|^2=|\ell+Rv|^2-(\ell\cdot v)^2\) is quadratic. Thus the trace and trace-free squared errors use only four reached factors. No variable base coefficient multiplies two gradient pairings there. The transfer gives cometric equality on spanning coordinates and the chain rule gives the entire weighted operator identity. Its positive nonconstant density excludes equal-dimensional local isometry. This validates BT.

**Countable tests.** In §8.2 four arms transfer the squared multiplication error on uniformly approximable columns. At each positive-mass site evaluation is bounded on site \(L^2\). The resulting multiplicative functionals on the distance algebra are unital real characters, hence point evaluations by compactness. For a distance to a proper nonempty quotient fiber every positive level is null by the unit gradient property and differentiation at density points. Since the positive-distance open set has positive volume, a countable evaluation mixture is impossible. This verifies the lower obstruction used in BA. In §8.3 the repeated-index packet factor is the product of the multiplicity factorials. The variance costs are exactly \(t^2 e h,e,e\), and bounded multiplicity plus the resonance make each of the three slot sums finite uniformly in the tested index. The cubic compression in §8.4 is sufficient because a wait follows every multiplication in the branch recursion. In §§9.1–9.3 the reflected label is 1-Lipschitz, and at slab \(a=n_i\) the three profile labels for an undesignated triple are \(0,n_j,n_j\). Thus there is no loss in integrating the other two identical profiles against each other. When \(i=j\), two distinct slots of that same index occur and there are precisely two ordered contributions, as in (BH19). The carrier domination and local propagation identities agree with [S §§3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). Construction BA supplies an independent, lower-dimensional version.

## 6. Four arms of one star already force dimension four

**Theorem BD.** For any member of BH, a closed connected ordinary smooth heat realization with continuous likelihoods and the same ordinary words has dimension at least three. If all root tests through order four agree, then the least smooth dimension is **four**, even without the internal heat edge of BT. It suffices to use common integer waits. Therefore a four-leaf star fixes the minimum dimension here although **no finite star order** identifies the reference against the other BH metrics. The four-leaf tree in BT with its internal edge does provide that stronger identification.

### 6.1. The circle coordinate and a transported four-dimensional space

Use \(q_i\) for the source sphere coordinates and the constants \(\alpha,a(x),\beta(x),c,b_r,b_z\) of BH. Write \(N\) for a competitor with the same ordinary words. The base-gradient argument of BT gives a Riemannian submersion \(N\to S^1\) and a unital isometric word embedding \(J\) intertwining all base multipliers and all powers of the generators. Work on the pullback to the real line in the base. Use horizontal transport to trivialize it as \(\mathbb R\times L\), with metric \(dx^2+g_x\), \(L\) the compact possibly disconnected fiber. This is valid on the whole line by lifting the complete unit circle field. Fix any smooth positive density \(d\eta\) on \(L\) and write the induced area or volume there as \(F_x^2 d\eta\), \(F_x>0\). Subscripts on \(F_x,g_x\) specify the parameter, and \(x\)-derivatives below are denoted by primes.

With \(P\) in the fixed vector space of affine functions of \(q\), there are smooth functions \(\chi(P)\) on \(L\), linear in \(P\) and independent of \(x\), such that
\[
              F_x J(P/f)=\chi(P),\qquad
              F_x=\chi_0+\sum_i a_i(x)\chi_i,
 \tag{BA16}
\]
where \(\chi_0=\chi(1)\), \(\chi_i=\chi(q_i)\). Indeed the commutator with any smooth base multiplier \(h\), after conjugating the two generators by \(f,F_x\) respectively, is \(2h'\partial_x+h''\). Apply it to the input independent of \(x\) after conjugation, and use sine and cosine for \(h\). The second formula follows from \(J1=1\). These formulas hold for all lifted \(x\). Linear independence of the four \(\chi_i\)'s follows from the isometry. In particular \(|\chi_1|+|\chi_2|\) is nonzero somewhere.

Write \(G_x=g_x^{-1}\), \(L_x^\eta=\operatorname{div}_\eta(G_x d\,\cdot\,)\) for the fiber operator. Conjugating the ordinary competitor Laplacian gives
\[
  F_x\Delta_N F_x^{-1}=\partial_x^2+L_x^\eta-
                              (F_x''+L_x^\eta F_x)/F_x .
 \tag{BA17}
\]
This follows directly by taking divergences with measure \(dx\,F_x^2d\eta\). The action of the vertical part of (BA17) on \(\chi_0,\ldots,\chi_3\) must be the fixed-basis action (BH5).

Already a one-dimensional fiber is impossible. To see it, first change \(d\eta\) by the square of \(d=\chi_0+\alpha\chi_3\) and divide \(F_x,\chi_i\) by \(d\), so that in the new notation
\[
          \chi_0+\alpha\chi_3=1,\qquad
          F_x=1+\alpha u,\qquad
          u=\chi_1\cos x+\chi_2\sin x .
\]
This is legitimate since the old \(F_x\) is positive for every \(x\), hence \(d>\alpha\sqrt{\chi_1^2+\chi_2^2}\). Applying (BH5) to \(1+\alpha q_3\) gives the potential
\[
               -(F_x''+L_x^\eta F_x)/F_x
                         =-\alpha b_r\chi_0+3b_r u .
 \tag{BA18}
\]
When the fiber has dimension one choose a local coordinate \(y\) making \(d\eta=dy\). Then \(G_x=F_x^{-4}\), so (BA18) becomes
\[
       -F_x''F_x^5+4(\partial_y F_x)^2-F_x\partial_y^2 F_x
                          =(-\alpha b_r\chi_0+3b_r u)F_x^6.
\]
The left has Fourier degree at most six in \(x\); the right has nonzero seventh-frequency term wherever \(\chi_1^2+\chi_2^2>0\). This is impossible. For zero-dimensional fibers just omit the \(y\)-derivatives in the same argument, or note that \(F_x^2 d\eta\) must be the fixed counting measure. Thus the ordinary minimum is at least three.

### 6.2. The star identity and the normal equation

Assume now equality through star order four. Equality of all products of at most four smooth reached functions transfers as in §7.1 of BT without any internal heat. Approximate a smooth reached input by finite spectral cuts and each cut by smoothing word columns approximating its inverse heat preimage. Smooth convergence on both sides follows by the fixed smoothing step and generator intertwining. In particular the squared error of
\[
                  (1/f)^2=\sum_{i=1}^3(q_i/f)^2
\]
transfers, so (BA16) gives \(\chi_0^2=\sum_i\chi_i^2\). As \(F_x>0\) and \(|a|<1\), \(\chi_0>0\). This time use the density change by \(\chi_0^2\) and divide the four functions and \(F_x\) by \(\chi_0\). In these new coordinates the zeroth function is \(1\), the remaining three give a smooth map \(q:L\to S^2\) independent of \(x\), and \(F_x=f=1+a(x)\cdot q\). Evaluating (BA17) on \(1,q_i\) using (BH5) yields
\[
        L_x^\eta q_i=\beta_i-2q_i-3(\beta\cdot q)q_i .
 \tag{BA19}
\]
No cometric identity has yet been transferred. The forthcoming restriction uses the ordinary volume condition on \(N\).

Taking the scalar product of (BA19) with \(q\) shows the gradient trace of \(q\) in the fiber is \(2(1+\beta\cdot q)>0\). Suppose \(q\) has rank at most one everywhere. It then has rank exactly one. Locally write its image as a unit-speed curve on the round sphere, with unit tangent normal \(n\) in that sphere and signed geodesic curvature \(\kappa\). The scalar parameter has fiber gradient squared \(2(1+\beta\cdot q)\). Taking the \(n\)-component of (BA19) by the chain rule gives
\[
                2(1+\beta(x)\cdot q)\kappa=\beta(x)\cdot n .
\]
Since \(\beta(x)=(b_r\cos x,b_r\sin x,b_z)\) and both constants are nonzero, this implies \(n-2\kappa q=(0,0,2\kappa/b_z)\). Thus \(\kappa\ne0\) and orthogonality gives \(q_3=-b_z\) everywhere. This contradicts the independence in (BA16). Hence \(q\) has a rank-two patch.

### 6.3. A local determinant obstruction to two-dimensional fibers

Suppose \(\dim N=3\). On a rank-two patch identify a piece of \(L\) with a sphere chart by \(q\). Write \(g_0=e^{2\lambda}(ds^2+dt^2)\) for the round metric in conformal coordinates, \(d\eta=\rho\,d\operatorname{vol}_0\) with \(\rho>0\) independent of \(x\), and \(B=1+\beta(x)\cdot q\). From (BA19) and \(\operatorname{Hess}_0 q_i=-q_i g_0\), the normal and tangential parts give
\[
    G_x=B g_0^{-1}+T_x/\rho,\qquad
    \operatorname{tr}_0 T_x=0,\qquad
    \operatorname{div}_0 T_x=-B\nabla_0\rho .
 \tag{BA20}
\]
Indeed the tangential part requires \(\rho^{-1}\operatorname{div}_0(\rho G_x)=\nabla_0 B\), and the normal part fixes the trace. Unlike an arbitrary weighted realization, the ordinary fiber area imposes
\[
                         \det\nolimits_0 G_x=\rho^{-2} f^{-4}.
 \tag{BA21}
\]
We will show that (BA20) and (BA21) cannot hold on any such patch.

Set \(z=s+i t\), \(\partial=(\partial_s-i\partial_t)/2\), \(\bar\partial=(\partial_s+i\partial_t)/2\), and
\[
     T=e^{4\lambda}(T_x^{11}-iT_x^{12}),\qquad
     A=-B e^{2\lambda}\partial\rho,\qquad
     D=e^{4\lambda}(\rho^2 B^2-f^{-4}).
\]
For real \(x\) put \(\widetilde T=\overline T,\ \widetilde A=\overline A\). The divergence and determinant equations become
\[
            \bar\partial T=A,\qquad \partial\widetilde T=\widetilde A,
                       \qquad T\widetilde T=D .
 \tag{BA22}
\]
Indeed for a trace-free symmetric contravariant matrix its round divergence in these coordinates is \(e^{-4\lambda}\partial_i(e^{4\lambda}T_x^{ij})\). Its trace-free part in the determinant has squared coefficient \(e^{4\lambda}((T_x^{11})^2+(T_x^{12})^2)\).

Here \(D,A,\widetilde A\), and all their spatial derivatives, are rational in the parameter \(\xi=e^{ix}\). We will use only rational identities obtained for real \(x\), so need no complex continuation of the competitor metric. At a fixed point off the poles of \(q_3\), \(f=1+\alpha(q_1\cos x+q_2\sin x+q_3)\) has two simple nonzero roots in \(\xi\), since its real constant part exceeds the amplitude of its nonzero first harmonic. At either root,
\[
       4 e^{-2\lambda}(\partial f)(\bar\partial f)
           = a\cdot a-(a\cdot q)^2=2\alpha^2-1\ne0 ,
 \tag{BA23}
\]
using complex bilinear extension. In particular both spatial derivatives are nonzero there. Also \(B=1-b_r/\alpha+(b_z-b_r)q_3=-(c+\alpha q_3)/3\) at a root. We can avoid its one exceptional latitude on an open patch.

On the set where \(D\ne0\), twice differentiating the last equation in (BA22) and eliminating the other first derivatives gives
\[
 \begin{aligned}
  R&=\partial\bar\partial D-\frac{\partial D\,\bar\partial D}{D}
                              -2 A\widetilde A
                         =P\widetilde T+Q T,\\
  P&=\partial A-A\,\frac{\partial D}{D},\qquad
  Q=\bar\partial\widetilde A-\widetilde A\,\frac{\bar\partial D}{D}.
 \end{aligned}                                                     \tag{BA24}
\]
For example the product \((\partial T)(\bar\partial\widetilde T)\) equals \((\partial D-T\widetilde A)(\bar\partial D-A\widetilde T)/D\), giving this identity. At a root of \(f\) the rational function \(R\) has a pole of order exactly six with leading term
\[
                     -4 e^{4\lambda}(\partial f)(\bar\partial f)f^{-6}.
\]
If \(\rho\) is constant on the patch then \(P=Q=0\), immediately impossible. Otherwise choose a point where \(d\rho\ne0\), off the excluded poles and latitude. Both \(P,Q\) have simple poles there in the parameter, with leading terms \(4A(\partial f)/f,\ 4\widetilde A(\bar\partial f)/f\).

Multiply (BA24) by \(T\) to obtain \(Q T^2-R T+P D=0\). Differentiate in \(\bar z\) and eliminate \(T^2\) by this same relation, using \(\bar\partial T=A\). The result is linear:
\[
 \left(2Q A-\bar\partial R+R\frac{\bar\partial Q}{Q}\right)T
        +\bar\partial(PD)-R A-PD\frac{\bar\partial Q}{Q}=0 .
 \tag{BA25}
\]
The coefficient of \(T\) has a pole of order seven at the chosen root. Indeed the leading part of the last two terms in its parentheses is \(5R(\bar\partial f)/f\), by the orders six and one and (BA23). The term independent of \(T\) has pole order at most six. Therefore (BA25) expresses \(T\) for generic real \(x\) by a rational function of \(\xi\) vanishing at the chosen root. Interchanging \(T,\widetilde T\), \(A,\widetilde A\), \(P,Q\) and \(\partial,\bar\partial\) gives the same conclusion for \(\widetilde T\). These calculations use only nonvanishing real denominators on open intervals before rational comparison. All leading coefficients used for the derivative orders are smooth and nonzero near the chosen spatial point. Consequently the two rational expressions have product \(D\) identically, by agreement for generic real \(x\). This is impossible since \(D\) has a pole of order four there.

Thus dimension three is excluded by the four-arm identity, without the internal derivative tests of BT. The original four-dimensional metric realizes the data. This proves BD. \(\square\)
