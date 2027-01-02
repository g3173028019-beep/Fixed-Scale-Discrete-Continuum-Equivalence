# Three branches under noncommuting Gaussian controls

**The strongest precision result is HF in §9.** For the four-dimensional elementary shears the optimal spatial dimension is 21 for both two and three branches. The best one-chain stationary count without a jump restriction is of order \(u^{142/81}\) at error \(e^{-u}\). Three branches at the optimal dimension force at least order \(u^{284/81}\), without any tail assumption. Section 10 attains the latter count under uniformly finite Fourier supports without a spatial jump bound. Attaining both controlled optima in the very same graph remains open here.

Sections 1–4 give an independent proof of the two- and three-arm dimension result, also obtained in [TB](check-triple-jumps.md). The two constructions differ. Sections 5–7 concern the controlled prediction operator and a countable realization with the same cardinality order. Section 11 gives a strict precision exponent gain for every infinite linear group of polynomial growth.

Use the fixed experiment of [TG](review-tails.md). It has finitely many linear automorphisms and their stationary adjoint controls, with
\[
        K_i e_v=\exp(-Q_i(v))e_{B_i v},\qquad
        H=\langle B_i\rangle,\quad
        \Gamma=\mathbb Z^d\rtimes H .
\]
All \(Q_i\) are fixed positive definite forms. The common finite alphabet consists of strictly positive trigonometric probabilities whose linear span contains both quadratures of each basis direction. Branches have a common stationary root, then independent controls and records with arbitrary strictly positive initial waits. The site controls in the directed class are required to share their stationary measure but do not have to realize the adjoint identities on unobserved coordinates.

**Theorem HG.** In the polynomial case let \(p\) be the growth degree of \(\Gamma\). The exact minimum placement dimension for directed stationary **two-branch or three-branch** agreement is \(p+1\), without any stationary tail assumption in the lower bound. There is one irreducible solution for the three-branch experiment with a polynomial stationary tail count in negative log error. In the exponential case every such model has at least exponential jump-ball growth, excluding all separated finite-dimensional bounded-jump placements. Four branches admit no countable model even without a bound on jumps.

Thus a fourth arm changes the answer for every group of polynomial growth, even if a three-arm comparison is required simultaneously across noncommuting schedules. In the lower bound it is enough to have the named inverse linear actions available as positive lists. The site adjoint condition is stronger than what the two-branch lower bound uses. The upper construction here is directed.

## 1. Audit and strengthening of the lower bound

Let \(J\) be the unital isometry obtained by sending strict future columns in the continuum to the corresponding site columns. Their Gram matrix is exactly the two-arm table. Every character is a finite signed column. Indeed insert coordinate increments followed by any fixed blank loop with identity linear part, e.g. the pair \(K_i^*K_i\); undoing the nonzero scalar on each Fourier label costs no additional transitions. Consequently \(J\) is defined on the entire torus \(L^2\), and for each padded observed list \(W\) with site implementation \(C_W\) one has \(C_W J=JW\). This is simply prefixing, with **no hidden adjoint** required.

The proof of TG §§2–5 can now use its adjoint argument verbatim on the continuum side. Here are the specific checks on the hypotheses that matter.

* The paired loops computing a difference \((\sigma_{h^m}-I)P\) have identical attenuation on the empty slots. The common propagation to \(h^m v\) and back changes the difference only by evaluating it at the displaced label. A formal inverse-action return therefore works as well as a true continuum adjoint return for these loops. Simultaneous upper triangular unipotence in homogeneous coordinates makes the difference algebra nilpotent, so compensating the binary coefficients terminates at fixed depth. This gives the common positive factor in TG-A at cost \(O(s)\), uniformly over the number of batches in TG-B.
* The trace-minimizing matrix terms in the remote Gaussian determinant match equal linear parts. A relative unipotent matrix that is simultaneously orthogonal for a positive form must be identity. Equal-part blocks have strictly positive Gaussian Gram determinants. Their sum of contributions cannot be canceled by a permutation with another quadratic part, and avoiding finitely many polynomial directions supplies one distant start for the whole finite list of scales. Across \(k\) balls, the interpolation product has degree at most \(2k\), so the cost constant in TG-B remains independent of \(k\) for \(s\ge2k\).
* At a site where the starting column does not vanish, (TG5) is a full-rank diagonal array factoring through a ball of the asserted radius, by the displayed intertwining. For a fixed finite patch of the affine orbit, the support sets of its lifted characters propagate in both directions because every required inverse action is an observable list. The local inverse-packing bound of TG §4.2 is therefore valid. Excluding the critical Euclidean exponent for nonabelian nilpotent finite-index subgroup uses only this bound and support propagation. The positive-measure Lipschitz selection and central collapse in TG §§4.3–4.4 pass through unchanged. The same starting-vector argument on the binary shifts of TG §5.1 proves the exponential alternative.
* For finite \(H\), the two-control blank loop \(K_i^*K_i\) is ordinary flat heat. Its corresponding site loop need not be reversible, but its two-arm words are part of the experiment. [TT](triple-jumps.md) gives \(d+1=p+1\) immediately. This also works with an arbitrary positive inverse-action return.

For the upper construction of TG under genuine microscopic adjunction, the coefficient transports in [T9 §§10.1–10.4](tails.md) meet the common graph requirement. The key check is that every incoming multiplication neighbor has the needed conditional overlap before the outgoing dynamic permutation, while the cell transport between the two different profile supports does not require overlap. When exactly one endpoint is outside the low core, the input has norm at least the core radius divided by a fixed matrix norm. The Gaussian therefore dominates the bounded-height correction or the polynomially many cell weights uniformly. The location-average half of the scalar baseline avoids any dependence on the total occupancy of newly placed clusters. This checks the two-branch upper argument, since the adjoint isometry also identifies all two-branch inner products. Actual high-only conditional triples are additional requirements addressed below.

Finally four branches give all fourth moments of finite Fourier combinations, by the same exact preparation. The squared difference between the site square of a polynomial and the lifted square of that polynomial is zero by the moments through order four. Polarizing and evaluating on a countable basis of characters makes every positive-mass site an evaluation character. Its countable mixture cannot be Haar probability on the torus. This proves the lower and exclusion assertions.

## 2. Simultaneous transport of the three Fourier slots

We give the three-arm upper construction at the **original** Gaussian widths. The extra coordinates used below are finite slots at each location. They do not increase the Euclidean placement dimension.

Use the finite symmetric generating set on \(\Gamma\) consisting of the control linear actions, their inverses, and the signed coordinate shifts. Put
\[
 r(v)=|(v,I)|_\Gamma,\qquad |h|_H=\text{linear word length of }h\in H .
\]
Then \(r(v)\le C|v|\) for Euclidean norm \(|v|\), and \(r\) is symmetric and subadditive. A generator \(B_i\) changes \(r(v)\) by at most two, by conjugation. Balls for \(r\) and for \(|\cdot|_H\) have polynomial size in the polynomial-growth case. In fact their growth degrees are \(q\) and \(p-q\), where \(q\) is the translation contribution to (TG3), but the construction only needs polynomial bounds.

For each \(\delta\in\mathbb Z^d\), take a disjoint copy of the Cayley graph of \(\Gamma\), with edges by left multiplication. At a vertex \(z=(\delta,v,h)\), \(g=(v,h)\in\Gamma\), the basic three frequencies are
\[
                 a=v,\qquad b=v+h\delta,\qquad c=2v+h\delta .
                                                                    \tag{HG1}
\]
Allow in channel \(C\) the further offsets \(c+e\), \(e\in\{0,1\}^d\), using \(c\) itself when \(e=0\). For fixed \(h,\delta\), each signed frequency has exactly one position in each of channels \(A,B,C\), with the offset in the last channel prescribed by parity. Simultaneous left multiplication by a generator \(B_i\) takes the three basic frequencies to their linear images. For the extra offsets only a bounded correction by translation is needed, since the list of matrices and offsets is fixed. A further bounded change to a signed frequency also costs boundedly many edges, independently of the vertex. Thus one can route a slot to the same channel at the inverse linear image of its frequency, with any of the finitely many additive shifts.

This uses only the growth degree \(p\) of a **single** affine group. The second vector \(\delta\) chooses a component; it is not a separate translation direction of the component graph. The disjoint union has uniform ball growth \(O((1+R)^p)\). Apply [the polynomial placement theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/placement.md) in dimension \(p+1\) to obtain a map to \(\mathbb Z^{p+1}\) of bounded occupancy and bounded edge distances. The constants of this placement are fixed before the low-frequency cutoff is chosen. Denote the location of a vertex by \(F(z)\).

### 2.1. Weights on the components

Let \(M(z)=\min(r(a),r(b),r(c))\). Take primary cluster weights
\[
        \rho_z=Z^{-1}\exp[-\lambda(r(\delta)^2+M(z)^2)-|h|_H],
                                                                    \tag{HG2}
\]
where \(\lambda>0\) is a small fixed constant. These weights are summable before normalization. Indeed for fixed \(\delta,h\) the sum over \(v\) of \(e^{-\lambda M^2}\) is bounded by three copies of the translation Gaussian sum, since each basic frequency is injective as a function of \(v\). The remaining sums converge by polynomial growth. The bound \(Z\le C(1+\lambda^{-1})^C\) follows similarly. The number of weights at log cost at most \(u\) is polynomial in \(1+u\), and the mass outside this set is \(O(e^{-u/2})\) since the square roots are summable. Thus the tail count is polynomial in negative log error.

Take one primary cluster of mass \(\rho_0\rho_z\) at \(F(z)\), where \(\rho_0>0\) will be a small fixed fraction. The low cutoff will be an integer \(k\) in sup norm. Whenever an active signed frequency \(n\) in (HG1) or its allowed offsets has \(\|n\|_\infty>k\), put a slot for each real quadrature at that cluster with amplitude
\[
       \alpha_{n,l}(z)=
       \frac{\gamma}{\sqrt{\rho_0\rho_z}}
          \exp\left[-\tfrac12\left(|h|_H+
                \lambda(r(\delta)^2-4r(n)^2)_+\right)-\eta M(z)^2\right].
                                                                    \tag{HG3}
\]
Use the fixed representative for the real pair \(\{n,-n\}\); the slot keeps its signed orientation separately. Take \(0<\eta<\lambda/6\) and \(\gamma>0\) small. Here \(l\) includes the channel and offset. We will need the following properties.

1. The total squared mass \(P_j\) of the primary slots of each actual high real mode \(j\) is \(O(\gamma^2)\), uniformly in its frequency. For fixed channel, signed \(n\), \(h\) and offset, the other two basic frequencies are injective affine functions of \(\delta\) on the allowed parity class. For instance if \(c+e=n\), these are \((n-e-h\delta)/2,(n-e+h\delta)/2\). Thus in bounding \(e^{-2\eta M^2}\) by the sum of the three individual Gaussians, the other two terms have bounded sum over \(\delta\). The term of the fixed frequency is at most \(C e^{-\eta r(n)^2}\), and summing the truncated exponential in (HG3) over \(\delta\) costs only a polynomial in \(1+r(n)\). Sum \(e^{-|h|_H}\) last.
2. Along any of the bounded-length routes between slots described above, both cluster weight ratios and profile ratios are bounded in either direction by \(C e^{C r(n)}\). Indeed the copy \(\delta\) remains fixed, while \(r(n),M(z),|h|_H\) each change by a bounded amount. Also \(M(z)\le r(n)+C\). The common large \(r(\delta)^2\) cancels before taking differences. Individually,
\[
                      \alpha_{n,l}\le C e^{C_1\lambda |n|^2}
                                                                    \tag{HG4}
\]
with a fixed \(C_1\) independent of small \(\lambda\). This follows from \(r(n)\le C|n|\) and cancellation of \(|h|_H\) and the positive part in (HG3), using \(\eta\le\lambda/6\).
3. For every ordered additive relation \(a+b=c\) with \(r(a)\le r(b)\le r(c)\), take \(h=I,\ \delta=b-a,\ v=a\). Then \(r(\delta)\le2r(b)\). If the three labels are high, the product of their three unshifted amplitudes times the primary mass is bounded below uniformly. Indeed the two truncated penalties at \(b,c\) are zero. The remaining exponential in the product is
\[
     \exp\left[\tfrac{\lambda}{2}
          \big(\min(r(\delta)^2,4r(a)^2)+r(a)^2\big)
                                           -3\eta r(a)^2\right]\ge1 .
\]
This is the reason for sorting the three labels by translation word length rather than Euclidean size. Every nonzero trigonometric triple admits such a signed ordering.

### 2.2. Completing the location masses

Let \(b(y)=c e^{-|y|_1}\) be a probability on \(\mathbb Z^{p+1}\). Prescribe total location masses
\[
                    \mu(y)=\sum_z \rho_z b(y-F(z)).
\]
They are strictly positive, have ratios bounded by \(e^{|y-y'|_1}\), and have polynomial tail count. For the last assertion retain the product of the two sets carrying \(1-e^{-u}/2\) of the two probabilities and map to the sum of their positions. This requires no displacement estimate from the origins of the countably many component graphs. The total primary mass at each location is at most \(\rho_0\mu(y)/b(0)\). Thus taking \(\rho_0\) small leaves an arbitrarily large fixed fraction of the mass for the head of the auxiliary construction.

## 3. The auxiliary slots

Take one representative of each opposite nonzero frequency pair, with two real modes. Let \(E\) consist of zero and the labels of sup norm at most \(k\). The prescribed alphabet uses only frequencies in a fixed box of radius \(k_0\), and we will take \(k>2k_0\). Join real labels by all sup-norm shifts through \(k\) up to sign, and add every dynamic permutation and its inverse. Equivalently use just the opposite pairs for geometry and separate their real slots. Write \(h(i)\) for the distance of a label to \(E\) in this graph. A ball of radius \(R\) has size \(O((1+kR)^p)\) uniformly in its center, by the affine action with shifts paid for by at most \(dk\) generators. Consequently the height-\(l\) annulus has at most \(C(1+k)^{d+p}(1+l)^p\) labels, and \(h(i)\le C(1+|i|/k)\). The height changes by at most one along any controlled edge or required multiplication edge.

Use moving types of height \(h\ge4\), taking dyadic cell side \(2^{\lfloor\log_2(h-3)\rfloor}\) and [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) placement in ambient dimension \(p+1\), with the enlarged core through height three. Each cluster \((i,C)\) is placed within \(5(h(i)-3)\) in sup norm of all points of its original cell. The displacement coefficient does not depend on \(k\). Give the cluster mass
\[
                 w_{h(i)}\mu(C),\qquad
                 w_l=\delta_0(1+k)^{-d-p}e^{-A l},
\]
where \(A\) is a sufficiently large fixed constant and \(\delta_0>0\) sufficiently small. For a given location and type only boundedly many cells can be placed there by the displacement bound. The ratio condition on \(\mu\), the cell sizes and the annulus count show that total moving mass at any location is at most an arbitrarily small fixed fraction of its mass, uniformly in \(k\). Explicitly the relative sum is at most
\(\delta_0 C\sum_{l\ge4}(1+l)^{2p+1}e^{-(A-C')l}\).
Fill the rest after primary and moving masses by a head at each location. Write \(m_z\) for the probability of a cluster, now allowing all three kinds of clusters, and \(H_y\) for the head mass at \(y\).

At low modes take one global slot of amplitude one on every cluster. For every high mode \(j\), take the preceding primary slots and one auxiliary profile of amplitude \(D_j g_j\) where \(D_j=\sqrt{1-P_j}\). Make \(P_j\) uniformly as small as desired by reducing \(\gamma\). The profiles below have norm one.

* For \(h(j)=1,2\), put \(g_j=1\) at every cluster.
* For height three, use the head only, \(g_j(o,y)=\sqrt{\mu(y)/H_y}\).
* For height \(h\ge4\), let \(\xi_j\) be the normalized indicator over moving types at signed sup distance at most \(L k\) from \(j\). Use the type vector
\[
       u_j=\cos\theta_j\, e_o+\sin\theta_j\,\xi_j,\qquad
       \theta_j=\frac{\pi}{2}\min(1,(h-3)/L).
\]
On the head multiply the type coefficient by \(\sqrt{\mu(y)/H_y}\), on a moving type \(i\) divide the coefficient by \(\sqrt{w_{h(i)}}\).

For the last definition, a uniform near-unit overlap on neighboring labels requires a minor choice of the cutoff near small heights. Use instead the following taper if the core removes too much of a small-height ball. Keep the pure head through height \(L+4\), and then replace \(h-3\) in \(\theta_j\) by \(h-L-4\) for \(h>L+4\). We use this latter convention throughout. Every ball where \(\xi_j\) is used now consists entirely of moving types, since \(L\) low shifts cover that signed box. For labels related by a shift of size at most \(k\), these type indicators have squared norm difference \(O_d(1/L)\), by the annulus-to-ball ratio on the signed double cover. The angular change is \(O(1/L)\). Thus their normalized type vectors have overlap arbitrarily close to one by increasing the fixed \(L\). For height two to three the same conclusion follows from \(H_y/\mu(y)\) being uniformly close to one. The ordinary conditional sums of masses over cells show \(\|g_j\|=1\) and the relevant profile overlaps equal the type overlaps whenever both use moving types or only the head.

At each cluster only polynomially many slots in \(k\) are present. At a primary or buffer-free head this follows from the height counts through \(2L+4\). At a moving cluster, the additional frequencies are within signed radius \(L k\) of its type. All slot occurrences are separate, including simultaneous occurrences of one high index in an auxiliary slot and a primary slot.

### 3.1. The conditional cubature

Retain the notation of [CA §§4.2–4.4](triple-tail.md), writing \(X_l\) for centered orthonormal real variables on each cluster's finite probability space, one per active slot, with actual amplitudes \(\alpha_l\) from §§2–3. Require
\[
             U1=1,\qquad U\phi_j=\sum_{l:i(l)=j}\alpha_l X_l .
\]
This is isometric. Let \(T_{ijk}=\int\phi_i\phi_j\phi_k\). Prescribe the following conditional symmetric third tensor.

* Three low slots get \(T_{ijk}\).
* With two low indices and one high \(j\), give the auxiliary slot the target divided by \(D_j\). A nonzero triple requires \(h(j)=1\) because a pair of low frequencies sums to within one low shift of the core. This profile is constant.
* With one low and two high slots \(i,j\), assign to the auxiliary pair the target divided by \(D_iD_j\langle g_i,g_j\rangle\).
* A nonzero all-high triple is installed only in the three primary slots of one location given in property 3 of §2.1. Choose an order, signs and ties for each unordered triple once. Give those slots the target divided by the cluster mass, the product of their amplitudes and the product of factorials of multiplicities of identical real indices. This is uniformly bounded by property 3, independently of \(k\) and the frequencies.
* All other entries vanish.

These prescriptions give \(\int(U\phi_i)(U\phi_j)(U\phi_k)=T_{ijk}\) by conditional integration. In the all-high case only permutations among identical actual indices repeat the prescribed slot triple. Signs in actual torus products refer to the real cosine and sine representatives, regardless of the routing orientations. In particular, for \(p,j\) low, the coefficient of \((U\phi_p)(U\phi_n)\) against \(X_j\) is the constant \(T_{p n j}\) separately at every cluster for every positive-frequency \(n\).

Here is why the bounded cubature of [TU §9.2](triple-jumps.md) applies. Use the same preliminary torus coordinates for all low and auxiliary slots and independent fair signs for the primary slots. For any small low slot \(p\) of sup norm at most \(k/2\), its nonzero third-tensor errors involve only the two larger slots, by the triangle inequality and exact low-only triples. Each row for fixed \(p\) and a fixed larger slot has only a bounded number of nonzero errors since the other frequency is determined up to signed shifts by \(p\) and finitely many quadrature choices. Their coefficient sizes are as small as desired by the choices of \(L\), the head fraction and \(\gamma\). The remaining entries are uniformly bounded. Thus the graded covariance correction and the independent cube correction there give conditional variables of polynomial size in \(k\), uniformly in the location and high frequencies, and
\[
             |X_p-\phi_p(x)|\le C_d\varepsilon(1+|p|)^{d+2}
                      \qquad(\|p\|_\infty\le k/2)                \tag{HG5}
\]
at a common torus cubature point \(x\). This order of choices permits fixing \(\varepsilon>0\) first, then requiring a sufficiently small overlap error. The number of sites per cluster is uniformly finite after \(k\) is fixed.

### 3.2. Routing all the controlled edges

Write \(K_i\phi_j=c_{i,j}\phi_{\tau_i j}\) on positive modes, where \(|c_{i,j}|\le e^{-c_*|j|^2}\) uniformly and \(\tau_i\) permutes real modes with possible signs absorbed into the coefficients. For a current slot \(l\) of mode \(a=\tau_i j\), and an input mode \(n\) equal to \(j\) or with \(T_{p n j}\ne0\) for a prescribed nonconstant measurement component \(p\), choose a finite probability route \(r(l,n;l')\) to slots of index \(n\). We need these routes only when at least one of \(a,j\) is outside the low box. Then \(|j|\ge c k\) with fixed \(c>0\), and \(h(a),h(n)\) differ by at most two. For any prescribed small \(\sigma>0\) one has
\[
    r(l,n;l')\frac{\alpha_l}{\alpha_{l'}}
              \max(1,m_{z(l)}/m_{z(l')})\le \exp(\sigma |j|^2)
                                                                    \tag{HG6}
\]
by taking \(\lambda\) sufficiently small in (HG2) and finally \(k\) sufficiently large. The distances of these routes are bounded independently of the slots for fixed \(k\).

* A current primary slot with high input uses the bounded group route to the same channel in §2, oriented by the inverse action and the prescribed shift if there is one. Property 2 of §2.1 gives (HG6). For a low input, read the global slot at the current cluster; (HG4) suffices since \(|a|\le C|j|\).
* From any nonprimary slot to an input of height at most two, take the corresponding low or auxiliary slot at the current cluster. For a target with the head active and height at least three, take the local head. The head weight is bounded below by a positive fraction of the location probability. Both heights are bounded here, so the amplitude ratio is at most polynomial in \(k\).
* Otherwise the target auxiliary profile includes its own moving type \(n\) with nonzero weight. From a moving cluster of type \(u\) and cell \(C\), use each original cell \(C'\) of type \(n\) with probability \(\mu(C\cap C')/\mu(C)\). This pays the possible large spatial mass ratio, leaving at most \(w_{h(u)}/w_{h(n)}\). The two heights differ by at most \(L+2\), and the amplitudes have ratio at most polynomial in \(k\). The distance is bounded by the chain of boundedly many label edges from \(u\) to \(a\), then \(j\), then \(n\), using the same common original point. If this chain approaches the core, use the bounded-height displacement estimate instead. From a head take the target cell containing that head's location. The starting and target heights are then bounded in terms of \(L\). This cell mass is at least its type weight times the original location probability. The case of output heights at most two cannot require this last rule, since the target would have height at most four and a head active.

Distances in these statements are in the placement, with bounded jumps per measured step. Except for self transitions and routes to local heads, the two-sided incidence count is polynomial in \(k\). In the primary graph each used move is a fixed generator followed by a bounded translation, with bounded incoming degree as well as outgoing degree. In the auxiliary graph the type distance and height difference are bounded, each label ball of that fixed radius has polynomial size in \(k\), and the coarsest intersecting cells have comparable sides. The head-only routes into moving cells use bounded heights. These statements are about routing incidences, so they require no polynomial dependence of total occupancy on the cutoff.

## 4. Exact stationary Markov transitions

Add independent fair signs \(H_p\) at each cluster for the prescribed finite set of measured nonconstant Fourier components. The site version of \(\phi_p\) is \(Y_p=X_p+\eta_0 H_p\); the observed letter probabilities are their original affine combinations. Take \(\varepsilon,\eta_0\) small enough to retain strict positivity by (HG5) and the positive probability margins. The linear relations preserve the sum of the probabilities. Write \(R_{p,l}=H_p X_l\), and let \(G_{X_l},G_{R_{p,l}},\bar G\) denote the corresponding conditional coefficients and the conditional mean of an input. Define corrected coefficients
\[
    G_l^\circ=G_{X_l}-\eta_0^{-1}
            \sum_{p,b}\mathbb E_z[X_l X_p X_b]G_{R_{p,b}},
\]
where \(b\) ranges over all local active slots. For the input \(G=U\phi_n\), the correction is zero. The same holds for \(G=Y_p\). For \(G=Y_p U\phi_n\) with \(n\ne0\), it cancels the entire \(X_l\)-coefficient because
\[
         G_{R_{p',b}}=\eta_0\mathbf1_{\{p=p',\,i(b)=n\}}\alpha_b .
\]
For a specified current slot \(l\) of positive mode \(a=\tau_i j\), if at least one of \(a,j\) is high put
\[
 \begin{split}
      L_{i,l}G={}&
        \sum_{l'} r(l,j;l')\frac{\alpha_l}{\alpha_{l'}}G_{l'}^\circ\\
      &+\eta_0^{-1}\sum_{p,n\ne0} T_{p n j}
              \sum_{l'} r(l,n;l')\frac{\alpha_l}{\alpha_{l'}}
                                                G_{R_{p,l'}} .
 \end{split}                                                       \tag{HG7}
\]
Each destination coefficient is evaluated at its own cluster. If both \(a,j\) are low, the unique output slot instead uses \(L_{i,l}G=B_0 G_{X_j}\), with \(B_0\) the common scalar kernel specified below.

Define for every control
\[
               P_i G=B_0\bar G+
                   \sum_{l\ {\rm active}} c_{i,\tau_i^{-1}i(l)}
                                                X_l L_{i,l}G .
                                                                    \tag{HG8}
\]
The direct substitution for the three kinds of inputs gives
\[
       P_i U=UK_i,\qquad P_i M_{Y_p}U=U K_i M_{\phi_p}.
\]
For the second identity on the unit use \(G=Y_p\), and on positive modes use the cancellation above and the constant coefficient \(\delta_{pn}\). In the low-low case use the pointwise conditional coefficient verified in §3.1. Every branch word has finite trigonometric support, so the global tensor identity in §3.1 gives agreement of all three-arm laws, for every schedule.

Choose \(B_0\) as the average of identity, location averaging, the conditional lift of a lazy nearest-neighbor Metropolis walk on the location masses \(\mu\), and a lazy Metropolis kernel on all remaining routed edges using an inverse-polynomial common prefactor. These four kernels are reversible with the cluster probabilities. The inverse-polynomial prefactor suffices by §3.2. Entries at the same cluster and from any cluster to its local head are uniformly bounded below, and other routed entries dominate \(k^{-C}\min(1,m_{z'}/m_z)\) times a fixed constant. This gives the requisite common bounded jump cap and irreducibility on clusters.

Divide a transition between atoms by its scalar kernel entry and the conditional probability of the destination atom. Where the scalar entry is zero all terms vanish. The scalar and low-low terms now give the truncated actual control kernel up to the errors in (HG5). More precisely the terms for which both endpoint sizes are at most \(k/2\) cost an error at most
\[
              C\varepsilon\sum_j (1+|j|)^{2d+4}e^{-c_* |j|^2}.
\]
When an endpoint exceeds \(k/2\), the input has norm at least \(c k\) with fixed \(c>0\). The true tail, the low terms beyond that threshold and every term using (HG7) have total absolute error at most
\[
                     C k^C \sum_{|j|\ge ck}
                                    e^{-(c_*-\sigma)|j|^2}.
\]
Here the slot counts, correction coefficients and conditional variables cost at most polynomial factors, while the weighted routing cost is (HG6). The estimates are simultaneous for all finitely many controls. The actual kernels have a common strictly positive minimum. First choose \(\varepsilon,\eta_0\) for the letter margins and the first error, fix \(\sigma<c_*\), choose \(\lambda,\eta,\gamma\), the head fractions and profile tolerance accordingly, and finally take \(k\) sufficiently large for the second error. Thus every probability ratio is positive, and every scalar edge is retained. The zero-mean factors \(X_l\) show stationary balance by integration over the current cluster, and the same formula on constants proves stochasticity.

Bounded occupancy at fixed \(k\) and the finite conditional splits give a separated placement at any fixed positive spacing after one rescaling. The location masses have polynomial tail count by §2.2, unchanged up to constants on splitting. This completes HG. \(\square\)

No imposed relation between two site controls has been used in the new three-arm construction. On the entire image \(U L^2\) they implement the named operators, including the continuum adjoints. On the orthogonal complement the correction terms are generally directed.

## 5. The cost of predicting a controlled label

The dimension \(p+1\) concerns spatial jumps. A different invariant governs the **number of stationary sites at a given precision**. The following results apply already to one chain with no hidden adjunction, locality or tail assumption. The three-arm lower bound at the end will need a separate row condition.

Take a finite probability alphabet whose complex span supplies every character in its Fourier support \(S\), including the unit shifts. Controls include the stated adjoint pairs. Combine them into an observed random schedule by selecting each with a fixed positive probability, equal on adjoint partners, independently at every transition. Record each edge control, and reverse its name when reading a past edge backwards. Then the two strict halves, observed outward from a stationary root, have the same marginal \(\nu\) and are conditionally independent given the root. Here a first observation occurs at the end of the initial controlled transition. Define the label cost
\[
 \begin{split}
   A(v)&=\inf\sum_{j=1}^m Q_{i_j}(u_{j-1}+a_j),\\
        &\quad u_0=0,\quad u_j=B_{i_j}(u_{j-1}+a_j),\quad
               a_j\in S,\quad u_m=v .                            \tag{HG9}
 \end{split}
\]
Thus the steps are exactly the signed one-symbol strict-column operators. Enlarging \(S\) by the zero shift is understood. Every label is reached by the pure shifts and an inverse-action return, so \(A(v)\le C(1+|v|)^3\). Every nontrivial incoming edge costs at least \(c|v|^2\) at its target. The cost is symmetric under \(v\mapsto-v\). Put \(M(u)=\#\{v:A(v)\le u\}\).

**Theorem HC.** For every fixed \(\varepsilon\in(0,1)\), all sufficiently large \(u\), the number of eigenvalues at least \(e^{-u}\) of the two-half density operator lies between
\[
                          M((1-\varepsilon)u/2)
                       \quad\text{and}\quad
                          M((1+\varepsilon)u/2).                  \tag{HG10}
\]
The same bounds hold for the signed separated rank within \(e^{-u}\) in total variation or essential uniform norm. In particular every countable stationary realization of these controls satisfies \(N_\pi(e^{-u})\ge M((1-\varepsilon)u/2)\), independently of jumps.

**Proof.** Let \(D\) send a function of the outward record to its conditional expectation given the torus root. The bounded, strictly positive first heat kernels give upper and lower uniform bounds on the conditional density relative to \(\nu\) by cylinder approximation. The two-half kernel is \(D^*D\); write \(\beta_v=D^*e_v\). As in [PC](predict.md), the normalized Fourier coefficient of a cylinder conditional function is multiplied at a reverse stripping step by at most a fixed absolute coefficient factor times \(e^{-Q_i(B_i^{-1}v)}\), with following labels \(B_i^{-1}v-a\). The fixed factor can be chosen to bound the entire absolute coefficient sum. Indeed each nonzero letter has a fixed lower bound on its conditional probability after any of the finitely many positive kernels, and the control probability cancels in the normalization. Write \(b(v)\) for the supremum of these absolute normalized coefficients. It is at most one. Allow padding the terminal record by a fixed blank to apply the recursion also to the empty remainder. Thus for \(v\ne0\)
\[
             b(v)\le C e^{-Q_i(B_i^{-1}v)}
                              \max_{a\in S}b(B_i^{-1}v-a)
\]
with the maximum also taken over \(i\).

Choose a fixed large core radius \(R_\delta\) so that \(C\le e^{\delta Q_i(B_i^{-1}v)/2}\) outside it and the net contraction factor there is at most \(1/2\). Follow maximizing predecessors until reaching the core. If no such entry occurs the bound forces \(b(v)=0\). If it occurs, append any path to the core label from zero, costing a fixed constant, to get
\[
                   \|\beta_v\|_\infty
                       \le C_\delta e^{-(1-\delta)A(v)} .        \tag{HG11}
\]
The passage to infinite records follows by the martingale convergence of cylinder averages. The uniform Fourier tail beyond \(A(v)>(1+\varepsilon)u/2\) in the kernel
\(\sum_v\beta_v\otimes\overline{\beta_v}\)
is \(o(e^{-u})\) by (HG11), taking \(\delta\) sufficiently small, since \(M(u)=O((1+u)^{d/2})\). This gives the upper bounds.

For the reverse estimate a minimum-cost path exists and may be taken simple. Indeed delete all repeated-state excursions with nonnegative cost; bounded-cost paths visit a finite ball. Its length is \(o(A(v))\) uniformly as \(A(v)\to\infty\), since a simple path visits any fixed ball boundedly often, and the minimum cost outside that ball tends to infinity with its radius. Force its control list in the recorded schedule, divide by the probability of the list and use the signed letter realizing each increment in reverse order. Dividing by its attenuation supplies a bounded test \(g_v\) with
\[
                      Dg_v=e_v,\qquad
                      \|g_v\|_\infty\le C_\delta e^{(1+\delta)A(v)} .
                                                                    \tag{HG12}
\]
The controls and letter coefficients cost only a constant per step. The matrix of the two-half law on these tests is the identity, using conjugation on one side. On the labels of cost at most \((1-\varepsilon)u/2\), an error of \(e^{-u}\) in total variation or operator norm gives a perturbation bounded by \(C M(u)e^{-u+(1+\delta)(1-\varepsilon)u}=o(1)\) for suitable \(\delta\). This proves the rank and spectral lower bounds. Truncating the site mixture at the root gives the stationary count, even when the two hidden halves have different conditional laws. \(\square\)

## 6. Matching stationary cardinality when jumps are free

**Theorem HM.** In the class with actual stationary adjoints but no jump bound, the complete controlled one-chain experiment has an irreducible countable model with strictly positive letters and
\[
                          N_\pi(e^{-u})\le C M(Cu)                \tag{HG13}
\]
for all sufficiently large \(u\). Thus whenever \(M(u)\asymp u^\alpha\) the least possible growth order of the count is \(u^\alpha\), even against arbitrary directed one-chain competitors. This is a chain construction, not a cutwise choice of a different finite-rank approximation at each tolerance.

**Proof.** A useful property of (HG9) is that along a bounded number of unit shifts and forward or reverse linear generators the absolute cost difference is bounded by \(C_L(1+|v|)^2\), with \(v\) the initial label and \(L\) a bound for the number of operations. Indeed each move and its reverse can be implemented by boundedly many allowed edges, with intermediate norms bounded by \(C_L(1+|v|)\). Append either path to a near optimizer at the appropriate endpoint.

Use [T9 §10](tails.md) on just **one base point**. Here are the changes and checks. Enlarge the label graph by all dynamic edges, using the fixed finite set of observed modes for the multiplication edges as there, with unit shifts added if needed. The core \(E\) is a ball of actual frequency radius \(R\), including the measured modes. For each label outside the core use one moving type of mass
\[
                      p_j=\delta |E|^{-1} e^{-\lambda A(j)} .
\]
Here \(A(j)\) means the cost of its signed label, independent of orientation, and the real pair slots can be duplicated as in T9. Give a single head mass \(1/2\) and a single buffer the remaining mass. It is greater than \(1/4\) when \(\delta\) is small, by the quadratic lower bound. The singleton base has one cell at every height. The scalar probability is exactly the type measure. Give all types in the first two profile stages the profiles of T9 §10.1, beginning with the global square-root mass vector and then the head, before passing to the finite short profiles. The reciprocal-overlap tolerance depends only on the pure multiplication graph, fixed independently of \(R,\lambda,\delta\).

Use the conditional variables of T9 §10.4. Its measured triple corrections and cubature use only neighboring profile inner products, so they apply unchanged. There are uniformly at most \(C|E|\) active labels at each type since the bounded-height neighborhoods have bounded degree independent of \(R\). Each nonzero dynamic permutation between two core modes uses the same reversible scalar kernel \(S\). Between every other ordered pair \(a,b\) use
\[
                    W_{ab}=\alpha_a\otimes\alpha_b
                   \quad\text{in the type probability space}.
\]
Here \(\alpha_j(l)=w_j(l)/\sqrt{p_l}\) in T9's notation. These are exactly the conditional average transports when there is just one base point. They have the adjoint and overlap identities (T28). A core input for a core-core pair has profile one, as do all its multiplication neighbors of height at most one.

For positivity take \(S\) to be half global averaging and half the reversible Metropolis baseline on the finite-profile dynamic edges and diagonal as in T9. Early two-class transports have entries dominated by twice global averaging. When one transport endpoint has passed the two-class stage the other is also on the finite-support side or at its head-only joining level. The row degree for those finite-support edges is \(O(|E|)\). For \(W_{ab}\) between such slots the entry from type \(l\) to type \(j\), divided by the Metropolis minimum, is bounded by
\[
                  \max(\sqrt{p_l/p_j},\sqrt{p_j/p_l}).
\]
Any two moving types occurring in this comparison are within bounded graph distance of their corresponding dynamic labels. The cost comparison above gives a bound \(C\exp(C_L\lambda(1+|b|)^2)\). When the head occurs, the dynamic labels have bounded graph distance to the core but their costs can still be large. For this reason replace \(A(j)\) in the definition of \(p_j\) by the least path cost \(A_E(j)\) **from the core** instead of from zero. This is also symmetric and differs from \(A(j)\) by at most \(\max_{v\in E}A(v)\). Outside \(E\) it still has the same lower bound \(c|j|^2\) from the last step. The same difference estimate holds, with constants independent of \(R\). The head comparison now costs at most \(C |E|^{1/2}\exp(C_L\lambda(1+|b|)^2)\), since a bounded path from the core gives a quadratic upper bound at these slots. These modified weights are used in the global mass vector from the outset.

Choose the cubature tolerance first from the common kernel and letter margins. Fix the short-profile parameters accordingly. Then take \(\lambda\) small compared with the common Gaussian lower exponent divided by the resulting comparison constant, and take \(\delta\) as above. The remaining high and crossing terms relative to the scalar kernel cost at most a fixed polynomial in \(|E|\) times a summable Gaussian tail starting beyond radius \(R/C\), as in T9. Thus large \(R\) gives stochastic positivity. All pairs of scalar states have positive transition by the global averaging component. The T9 formula proves the stationary adjoints and the full word identities, hence also the two-arm comparisons.

Finally \(A_E\) differs from \(A\) by a fixed constant once the model is chosen. The mass of types of cost above \(C u\) is below \(e^{-u}\) for large \(C\) by the summable half-weight estimate, and each type is split into boundedly many atoms. This proves HM. \(\square\)

## 7. A noncommuting exponent beyond the flat cubic count

Take \(H=UT_d(\mathbb Z)\), the full upper unitriangular group, or any finite-index subgroup, with a finite set of generating controls and their adjoints. Put
\[
         a_d=\tfrac13,\qquad a_i=\frac{1+a_{i+1}}3,\qquad
         \alpha_d=\sum_i a_i
             =\frac d2-\frac{1-3^{-d}}4 .
\]
Thus \(a_{d-j+1}=(1-3^{-j})/2\).

**Theorem HU.** The controlled prediction count of (HG10) and the optimal countable stationary cardinality without jump restriction are both of order
\[
                                  u^{\alpha_d}.                 \tag{HG14}
\]
The lower bound holds for every exact stationary model. For the rank-four experiment with the three elementary shear pairs, the exponent is \(142/81\), strictly larger than \(4/3\), while the spatial minimum for two or three branches is 21. These are different invariants.

**Upper bound on the cost ball.** Put \(R_i=u^{a_i}\) for \(u\ge1\). On any path of cost at most \(u\) starting at zero, the sum of squared position norms is \(O(u)\), because each edge pays at least a constant times the squared target norm. If any coordinate changes by at most \(D\) per step, its maximum magnitude \(L\) obeys \(L^3\le C D u\). Indeed at the first attainment the preceding segment of length comparable with \(L/D\) stays above \(L/2\) in magnitude when \(L\ge2D\); for smaller \(L\) use the single largest square. The last coordinate changes by bounded increments, giving \(|v_d|\le C R_d\). In coordinate \(i\) the increments are bounded by a fixed constant times one plus the maximum size of the later coordinates, by triangularity of the generators. Induction gives \(|v_i|\le C R_i\). Thus \(M(u)\le C u^{\alpha_d}\).

**Lower bound by a mixed-radix path.** There is a fixed \(L_0\ge1\) such that each elementary shear adding \(L_0\) times coordinate \(j\) to \(i<j\) is available as a bounded control word. For the finite-index case intersect with each cyclic subgroup and take a common multiple. Pure shifts by signed unit vectors are available by bounded positive lists. We claim that every integer vector with \(R_i\le v_i\le2R_i\) has cost at most \(C u\). For each \(i<d\) perform integer division in succession by \(L_0v_{i+1},L_0v_{i+2},\ldots,L_0 v_d\). This gives
\[
         v_i=b_i+L_0\sum_{j>i} n_{ij}v_j,\qquad
           0\le b_i\le C R_d,\quad
           0\le n_{ij}\le C R_{j-1}/R_j .
\]
Put \(b_d=v_d\). Build the remainder vector by \(O(R_d)\) unit shifts, of total cost \(O(R_d^3)=O(u)\). For \(j=d,d-1,\ldots,2\) add the indicated multiples of the now completed \(v_j\) to all earlier coordinates. At stage \(j\) each yet incomplete coordinate is at most \(C R_{j-1}\). This follows either by summing the digit bounds from the already processed levels or by the remainders in the division procedure. The same bound holds up to a fixed factor in the intermediate controls of each shear. The stage costs at most
\[
                   C (R_{j-1}/R_j) R_{j-1}^2=C u.
\]
There are only \(d-1\) stages. Counting the box proves \(M(Cu)\ge c u^{\alpha_d}\) and finishes HU by HC and HM. The identical construction also works on any fixed positive dilation of the displayed box, with a different constant.

**Three arms with finite local Fourier support.** If the normalized site evaluations on the strict-future space have uniformly bounded Fourier support, then the stationary count satisfies
\[
                           N_\pi(e^{-u})\ge c u^{2\alpha_d}.      \tag{HG15}
\]
Indeed take any two frequencies in the lower box just constructed. Their sum lies in its dilation by two. The three exact character preparations each cost at most \(e^{C u}\), including the absolute coefficient costs by the explicit bounded words. They have third moment one on the two frequencies and the conjugate of their sum. At accuracy \(e^{-C' u}\), \(C'>3C\), all these pairs require simultaneous nonzero site evaluations. The uniformly bounded support count gives (HG15) as in [CT](triple-tail.md). This extra hypothesis follows, for instance, with bounded jump degree and enough distinct widths of a pure Gaussian control in the same experiment. It does not follow from the proof of HG alone. In dimension four the resulting conditional lower exponent is \(284/81\).

## 8. A stronger three-branch count at the optimal jump dimension

For the unitriangular experiments HU, one can force an additional power of the precision parameter **without any finite-support assumption on the individual rows**. This part uses only the finite collection of fixed controls. Put
\[
 \begin{split}
    p&=\binom{d+2}{3},\qquad
    L_j=\tfrac12(d+1-j)(d+2-j),\qquad
    U_j=d+3j-1,\\
    \mathcal J_n&=\{j\in\{2,\ldots,d\}:p-L_j+U_j>n\}.
 \end{split}                                                      \tag{HG16}
\]
Here \(n\) is the placement dimension. The degree \(p\) counts the superdiagonal weights of \(UT_{d+1}\), using homogeneous coordinates for translations.

**Theorem HT.** Every three-branch stationary realization under the unitriangular controls of HU at positive separation in \(n\) dimensions with bounded jumps satisfies
\[
                N_\pi(e^{-u})\ \ge\
                   c\,u^{\,\alpha_d+\sum_{j\in\mathcal J_n}a_j}.
                                                                    \tag{HG17}
\]
The hidden steps may be directed. The conclusion holds without any preliminary tail condition. For \(d=4\) at the optimal \(n=21\), all \(j=2,3,4\) qualify. The resulting lower exponent is \(244/81\), strictly larger than the ordinary controlled value \(142/81\) and even the static three-branch exponent \(8/3\) of [CT](triple-tail.md). At this dimension the hypothesis of (HG15) has not been presumed.

### 8.1. Many exact powers of one coordinate

Fix \(j\ge2\), and let the Gaussian of the fixed blank control \(D=K_1^* K_1\) have exponent \(Q\) with matrix \(A\). The following diagonal tests are available up to a **single common strictly positive multiplier**, at cost \(O(m)\) jumps:
\[
            \exp(-c_1 k v_j^2-c_2 l v_j),\qquad
       0\le k<m^{2j-1},\quad 0\le l<m^{d+j},                     \tag{HG18}
\]
where \(c_1,c_2>0\) are fixed and the indices are integers.

Use the paired loop calculation in TG-A. A power \(a\) of the elementary shear \(S=I+L_0 E_{1j}\) costs \(O(1+|a|^{1/(j-1)})\) by the nilpotent collection estimate, and translation by \(b e_1\) costs \(O(1+|b|^{1/d})\). One can also see these estimates directly by nested commutators through consecutive superdiagonals. Powers of the elementary steps of size at most \(R\) generate a pure top entry which is their product, up to a fixed common multiplier. Writing an integer through \(R^l\) in \(l\) base-\(R\) digits thus realizes the weight-\(l\) power in \(O(R)\) steps; the bounded residue for the common multiplier is implemented separately. Taking \(L_0\) a common available multiple works for every finite-index subgroup considered here.

For positive integer \(b_0,b_1,b_2\), the exact second differences
\[
 \begin{split}
 b_0(\sigma_{S^{b_1}}-I)(\sigma_{S^{b_2}}-I)Q
                       &=2 A_{11}L_0^2 b_0 b_1 b_2 v_j^2,\\
 b_0(\sigma_{S^{b_1}}-I)(\sigma_{\tau_{b_2e_1}}-I)Q
                       &=2 A_{11}L_0 b_0 b_1 b_2 v_j
 \end{split}
\]
are differences of genuine diagonal loop exponents. Here \(\tau\) denotes translation. Only the \(v_1\) variable is being changed. To supply a binary digit \(2^l\), distribute its exponent among the three powers of two in the proportions \(1,j-1,j-1\) or \(1,j-1,d\), respectively, up to integer rounding. The corresponding costs are \(O(2^{l/(2j-1)})\) and \(O(2^{l/(d+j)})\). Summing over the required digits costs \(O(m)\). Use the baseline product of both members of every pair, replacing it by two copies of the appropriate one for each selected digit. This proves (HG18). All constants are independent of how far out the tested frequencies lie.

### 8.2. The omitted row and the generic good set

Fix a large integer \(m\). Inside the affine group take a set \(E_j(m)\) of at least \(c m^{p-L_j}\) elements of length at most \(C m\) fixing the coordinate \(v_j\) identically. To obtain it use a product in fixed order of elementary integral shears in the \((d+1)\)-by-\((d+1)\) homogeneous matrix, omitting the entire row \(j\). Each available power at position \((a,b)\) may range over \(m^{b-a}\) consecutive nonnegative choices times a fixed admissible multiple, with cost \(O(m)\) as above. The entries with \(b=d+1\) are translations. These products are distinct by recovering the chosen powers in order of increasing superdiagonal, since every cross term at a given weight uses strictly lower weights. The omitted weights sum to \(L_j\).

Call a frequency \(v\) good at this stage if the labels \(g v\) for \(g\in E_j(m)\) are distinct and the Gaussian matrix
\[
                  \big[\exp(-Q(g^{-1}h v))\big]_{h,g\in E_j(m)}
\]
is nonsingular. Its determinant is a nonzero sum of exponentials of quadratic polynomials by the trace-pairing calculation of [TG §3](review-tails.md). The exceptional labels have asymptotic density zero in every sequence of coordinate boxes all of whose side lengths go to infinity, uniformly over translations of the boxes. Here is the useful elementary count. For a fixed nonzero sum of polynomial multiples of exponentials of real quadratic polynomials in one variable, the number of distinct zeros has a uniform bound in terms of the number of terms and the degree bound. Combine equal exponents up to constants, then divide by one exponential and differentiate enough times to kill its polynomial coefficient. The other degrees remain bounded, and Rolle's theorem gives induction as in [TL](triple-jumps.md). For several variables, a coordinate line not carrying the zero function therefore contributes only boundedly many zeros. The exceptional lines lie in the zero set of a nonzero lower-dimensional such function, obtained by fixing that coordinate to one real value with a nonzero restriction. Induction proves the density claim. Apply also to the finitely many affine collisions. All these exclusions are fixed once \(m\) is chosen.

### 8.3. Bounded coordinate supports

Let \(r_x=J^* e_x\) be the site row, using the normalized singleton indicator \(e_x\). For \(j\in\mathcal J_n\) there is a fixed choice of \(m\) and a bound \(C_0\) such that among all good frequencies in the support of any \(r_x\) there are at most \(C_0\) distinct values of \(v_j\). To see it, the list (HG18) has length \(m^{U_j}\). Its scalar functions of \(v_j\) are linearly independent with a uniform bound on the number of real zeros of any nontrivial linear combination, by the one-variable argument just given. Therefore if there were sufficiently many distinct good coordinate values at a site, one could select \(m^{U_j}\) frequencies \(v\) such that the scalar tests on their \(j\)-th coordinates give an invertible square matrix.

For each selected \(v\), the labels in \(E_j(m)v\) stay on its distinct \(j\)-th coordinate. By TG-A all the Gaussian column tests in §8.2 are available with the same nonzero baseline and cost \(O(m)\). The nonsingular matrix therefore interpolates one packet \(E_j(m)v\). Multiplying by the scalar interpolant of (HG18) selects that packet and kills every other selected packet. The common strictly positive factors can be divided out in the interpolated values. Thus there are at least \(c m^{p-L_j+U_j}\) independent diagonal restrictions on the union, at cost \(O(m)\).

The corresponding ball of site rows reaches at least this dimension. Indeed for any padded list \(W\) the row \(W^*r_x\) is in the span of rows of the forward ball of its cost by \(C_W J=JW\). To act instead by \(W\), use the padded formal adjoint list, which the observed controls supply regardless of hidden adjunction. A generic linear combination of the monomial actions for \(g\in E_j(m)\) makes the row nonzero on every point of the finite union, since each point has a preimage with nonzero entry for one of these actions. The diagonal restrictions just obtained then act independently. This exceeds the uniform packing bound \(C' m^n\) if \(m\) is fixed sufficiently large, proving the bounded-coordinate assertion. The constants in all list lengths are independent of \(m\), the supports and the selected frequencies.

Intersect these good sets over the finitely many selected coordinates. The resulting set \(G\) still has full asymptotic density in the boxes above. At each site the number of distinct tuples \(v_{\mathcal J_n}\) among its supported frequencies in \(G\) is bounded by a fixed constant \(L_*\). Nothing here bounds the number of labels over a single such tuple.

### 8.4. A rank test within each coordinate tuple

Use the positive integer box of HU at cost \(O(u)\), and write \(G_u\) for the good labels therein. There are \(\asymp u^{\alpha_d}\) such labels, and the number of their distinct tuples on \(\mathcal J_n\) is at least \(c u^{\sum_{j\in\mathcal J_n} a_j}\) by the maximum size of a slice. For each occurring tuple \(b\) fix a representative \(w_b\in G_u\). For an occurring tuple \(a\) write \(I_a=\{v\in G_u:v_{\mathcal J_n}=a\}\). Three-arm tests on \(v,w_b,-(z+w_b)\) for \(v,z\in I_a\) give
\[
       \sum_x\pi_x (Je_v)(x)(Je_{w_b})(x)
                     \overline{(Je_{z+w_b})(x)}
                              =\mathbf1_{\{v=z\}} .
\]
The three columns are represented by tests of sup norm at most \(e^{C u}\), since the final sum lies in the doubled positive box. Keep one common site set carrying \(1-e^{-C' u}\) with \(C'\) large. Each resulting matrix still has rank \(|I_a|\) by the elementary norm bound on the omitted entries, uniformly over the pairs of tuples. Each site supplies a rank-one summand and can contribute for at most \(L_*^2\) distinct pairs \((a,b)\), since the first and second columns lie in \(G_u\). Consequently the number of retained sites is at least
\[
             L_*^{-2} \sum_{a,b}|I_a|
                      \ \ge\ c u^{\alpha_d+\sum_{j\in\mathcal J_n} a_j}.
\]
Changing \(C'u\) to \(u\) proves HT. \(\square\)

Already the last coordinate qualifies at \(n=p+1\) for all \(d\ge2\). Thus in the minimum placement dimension the third branch forces a strictly larger precision exponent than the unrestricted one-chain optimum, using only the originally specified fixed controls. No claim that (HG17) is sharp is needed. The proof isolates the mechanism: most remote labels support a large local family of affine motions fixing one coordinate, while conjugating the Gaussian by a deep shear supplies extra independent tests of that coordinate at linear jump cost.

## 9. Descending suffixes remove the support hypothesis

There is a substantial improvement over HT. Once the last coordinate is controlled, one can use its value as a coefficient in tests of the preceding coordinate. This supplies more distinct linear exponents even though the number of available controls stays fixed.

**Theorem HF.** Under HU, in every placement dimension
\[
                                 n<p+d+1
\]
and in particular at the least dimension \(p+1\), the three-arm lower bound is
\[
                            N_\pi(e^{-u})\ge c u^{2\alpha_d}.      \tag{HG19}
\]
Thus for the four-dimensional elementary shears in dimension 21 the unconditional lower exponent is \(284/81\). The argument actually bounds, uniformly over sites, the Fourier support within one fixed generic set of labels of asymptotic density one on every expanding coordinate box. It does not claim a support bound on the complement.

### 9.1. Suffix tests

For every \(j\ge2\) the quadratic \(A_{11}v_j^2\) up to a fixed positive factor occurs as a difference of diagonal exponents by §8.1. In particular the positive definite suffix quadratic
\[
                     Q_{>j}(v)=c\sum_{\ell>j}v_\ell^2
\]
is available as an exponent difference for every \(j<d\), with \(c>0\) common, by multiplying finitely many such pairs. Use a common elementary multiple \(L_0\) throughout. The proof of TG-A works with any such fixed starting difference in place of \(Q\). Indeed \(b_0\) copies first supply \(b_0 Q_{>j}\), then all conjugation differences and compensating loops proceed exactly as before. Thus for every set of suffix affine elements of length \(O(m)\), one has the Gaussian columns for \(Q_{>j}\) translated by those elements times one common nonvanishing factor at cost \(O(m)\). These are tests of the suffix alone **after removal of the common factor**. The index-\(j\) case below uses only elements from a fixed finite-index unitriangular subgroup on the suffix coordinates; they are realized inside the full group by the corresponding elementary matrices and translations. Their length estimates use the same superdiagonal weights.

Use the products \(E_j(m)\) omitting row \(j\) from §8.2, also for \(j=1\). The set of distinct induced suffix actions is denoted by \(E'_j(m)\). For a good starting suffix \(y\), the labels \(g'y\), \(g'\in E'_j(m)\), are distinct and the corresponding translated Gaussian matrix is invertible. These are precisely the finite exclusions of §8.2 in the lower-dimensional coordinates. In dimension zero the suffix is a singleton and no test is needed. Full-label goodness for \(E_j(m)\) will be imposed independently.

### 9.2. Additional linear exponents

Write \(k=d+1-j\) and recall \(L_j=k(k+1)/2\). In this paragraph only, use \(R=Q\) when \(j=1\), and \(R=c v_j^2\) when \(j\ge2\). At a fixed suffix \(y=(v_{j+1},\ldots,v_d)\), every \(R\) is independent of earlier coordinates and quadratic in \(v_j\) with a common nonzero leading coefficient. We can prescribe the following list of powers simultaneously, times a common positive factor and at cost \(O(m)\).

* A power of \(R\) from \(0\) through \(m^{2j-1}-1\), meaning the diagonal exponential of minus that multiple.
* A multiple of the centered difference \((\sigma_{\tau_{e_j}}-\sigma_{\tau_{-e_j}})R\), with coefficient from \(0\) through \(m^{d+j}-1\).
* Independently for each \(\ell>j\), a multiple of \((\sigma_{I+L_0 E_{j\ell}}-\sigma_{I-L_0 E_{j\ell}})R\), with coefficient from \(0\) through \(m^{j+\ell-1}-1\).

All three assertions concern differences of exponents. The first follows from the two-shear construction of §8.1 at weight \(2j-1\) for \(j\ge2\), and from \(D\) at weight one for \(j=1\). More explicitly a multiple \(b R\) is obtained with cost \(O(1+b^{1/(2j-1)})\) by the binary programming and a fixed comparison against its baseline. For the other two items take such a pair of cost parameter \(b\) and conjugate it by a generator power \(a\) and its negative, subtracting the two exponent differences by exchanging the pair members. Since the higher powers move only coordinate \(j\), by \(a\) or \(a L_0 v_\ell\), the centered difference is exactly \(ab\) times the unit centered difference. If the generator weight is \(w=k\) for translation or \(w=\ell-j\) for the shear, the cost is \(O(1+b^{1/(2j-1)}+a^{1/w})\). Splitting each binary digit in proportions \(2j-1,w\) gives the claimed exponent ranges \(m^{2j-1+w}\). As in §8.1 the common baseline comes from including both pair members once at every digit. All lists have a common cost bound \(C m\).

For a fixed value of the quadratic coefficient, the available linear coefficients in \(v_j\) are a common nonzero multiple of
\[
                        t_0+L_0\sum_{\ell>j} t_\ell v_\ell
\]
plus a fixed offset depending on that quadratic coefficient and the suffix. Distinct choices therefore have distinct values except on a finite union of proper affine hyperplanes of suffixes, depending on \(m\). Exclude these for every induced suffix image \(g'y\). Up to nonzero factors constant on each suffix and the common baseline, we thus have exponentials of real quadratics in **one coordinate** with pairwise distinct quadratic-linear parts. Their total number is
\[
                       m^{\,L_j+(2j-1)(k+1)} .                   \tag{HG20}
\]
Indeed the \(k\) linear differences contribute the weights \(1,\ldots,k\), in each case increased by \(2j-1\), and the quadratic contributes \(2j-1\) more.

### 9.3. Interpolate first across suffixes, then across centers

Choose \(m\) large and fixed, simultaneously for all \(j\). Take \(G\) to satisfy every full-label, suffix and hyperplane exclusion in §§8.2 and 9.1–9.2. This is a finite collection, hence the density conclusion of §8.2 applies. We show by descending induction on \(j\) that the number of distinct suffixes \((v_j,\ldots,v_d)\) among good frequencies supporting any one evaluation row is bounded. The assertion for the empty suffix holds with bound one.

Suppose the previous suffix \(y=(v_{j+1},\ldots,v_d)\) is fixed among the supported labels. If there are sufficiently many distinct values of \(v_j\), select one supported label for each value. We may assume the number of these selected labels is arbitrarily large for the argument, with \(m\) fixed. At each of the finitely many transformed suffixes \(g'y\), the scalar tests of §9.2 have full column rank on any sufficiently large set of distinct \(v_j\)'s, by the uniform real-zero bound. We require a **common** sublist of the size (HG20) on which all these square matrices are invertible. Build it one row at a time. At a stage with less than full rank for each system, fix a nonzero functional annihilating the rows already chosen in each system. Each such functional rules out only a uniformly bounded number of additional values of \(v_j\), by the same zero estimate. Avoid the finite union. This inductively gains one rank in every system. The required input threshold is large but independent of the site and suffix.

As before apply an open-list combination making the row nonzero at every frequency in the union of \(E_j(m)\)-packets of the chosen labels. These packets are disjoint because every element fixes \(v_j\). Interpolate on that union in three successive operations, each of cost \(O(m)\).

1. The pure suffix Gaussian tests of §9.1 select a single transformed suffix \(g'y\) up to a fixed nonvanishing factor. They need not separate different group elements with the same suffix action.
2. At that suffix, the univariate tests of §9.2 select one value of \(v_j\) up to another nonvanishing factor. The two selections together leave labels from only one chosen original packet.
3. Inside that packet the full-label Gaussian determinant of §8.2 interpolates all the remaining labels. All factors from the two previous steps are nonzero on the selected subset, so normalization there is legitimate.

The corresponding ball span has dimension at least
\[
            c m^{p-L_j} m^{L_j+(2j-1)(k+1)}
                       =c m^{p+(2j-1)(d+2-j)} .
\]
The cost constants are independent of the thresholds on the number of input labels. The added exponent is at least \(d+1\) for every \(j=1,\ldots,d\). Thus for \(n<p+d+1\) a sufficiently large choice of \(m\) rules out the assumed abundance of values of \(v_j\) for any one fixed suffix. Multiplying the previous suffix bound by this new finite bound proves the induction.

This gives uniformly bounded full support **within \(G\)**. In the positive box of HU there are \(\asymp u^{\alpha_d}\) good labels. Every ordered pair of them requires a simultaneous evaluation on a retained site as in the proof of (HG15); their sum need not be good. Each site now contributes to a bounded number of such pairs. This proves HF. \(\square\)

## 10. Matching the three-arm precision order without imposing spatial jumps

There is an upper experiment at the exponent of HF if one retains uniformly finite row supports but drops the spatial jump bound. This distinguishes the price of the third moment from the separate problem of physically placing all the transition edges.

**Theorem HP.** Under HU, the optimum stationary site count for three-arm comparison in the directed class with uniformly bounded Fourier support per site evaluation and no jump bound has order \(u^{2\alpha_d}\). The upper model can be taken irreducible with strictly positive site letters at the fixed controls. This does not yet show that the lower order in HF is attained at the minimum spatial dimension.

The lower bound is (HG15). We give a construction using the conditional calibration and directed senders of §§3–4, with different slot masses. All vector norms in the estimates below may be Euclidean, and boxes for labels use sup norm.

### 10.1. A cost adapted to addition and to each control

Write
\[
                F_0(v)=\max_j |v_j|^{1/a_j}.
\]
For a path as in (HG9) allow its starting point \(x\) to be arbitrary, charging \(F_0(x)\) in addition to the path cost. Let \(F(v)\) be the minimum such total ending at \(v\), including the empty path. Then
\[
 \begin{split}
       c F_0(v)\le F(v)\le F_0(v),\qquad
       F(v+w)\le C(F(v)+F(w)),\\
       |F(v)-F(w)|\le C_L(1+|v|)^2
 \end{split}                                                       \tag{HG21}
\]
whenever the two points are joined by a word of at most \(L\) unit shifts and controls. The upper bound is immediate. For the lower repeat the coordinate estimate of HU starting from \(|x_j|\le u^{a_j}\). If a coordinate maximum is at most twice its initial bound there is nothing to prove. Otherwise the same last-stretch bound from the first attainment applies. This proves comparison with \(F_0\), hence the sum inequality. The difference bound follows by appending a bounded path in either direction. In particular \(F\) is even, its sublevel cardinality is comparable to \(u^{\alpha_d}\), and \(c |v|^2\le F(v)\le C|v|^3\) on the nonzero lattice. For a path consisting of at most \(L\) shifts by vectors of norm at most \(C k\) and \(L\) linear generators one has the bound \(C_L k(|v|+k)^2\) by expansion into unit shifts. Taking the envelope in (HG21) avoids assuming that the raw anisotropic powers have small differences under shears.

As in §3 take the low core through \(k\) and put \(\lambda=c_0/k\), with small \(c_0>0\). In the construction below use \(\rho=k^{-C_0}\) with fixed \(C_0\) sufficiently large. The smallness of \(c_0\) will be chosen after the profile tolerances, independently of \(k\).

### 10.2. Masses for prescribed triples and intermediate amplitudes

For each unordered nonzero **all-high** trigonometric triple choose a signed ordering of its real indices \(a,b,c\) with \(a+b=c\) and \(A=F(a)\le B=F(b)\le C'=F(c)\). Put one cluster of probability
\[
                         \rho e^{-\lambda(B+2A)}
\]
with three slots for the indicated real indices, retaining separate slots for repetitions. Their amplitudes, in order, are
\[
                  e^{\lambda A},\qquad e^{\lambda(A+B)/2},
                                   \qquad e^{\lambda(A+B)/2}.
\]
The mass times the three amplitudes equals \(\rho\). The squared-mass contributions are \(\rho e^{-\lambda B}\) for the first slot and \(\rho e^{-\lambda A}\) for each of the other two. For a fixed real index, specifying the companion with the indicated cost \(B\) or \(A\) leaves a uniformly bounded number of triples by the signed sum relation. Thus each real index has total squared mass at most \(C\rho(1+\lambda^{-1})^C\) from these slots. Their total cluster mass has the same kind of bound by summing over the two smaller labels. All their log amplitudes for a slot of label \(v\) lie in
\[
                       [\lambda\delta F(v),\lambda F(v)]
\]
with fixed \(\delta>0\), by (HG21) for the largest label.

For each high real index \(v\) put
\[
            L_v=\max(1,\lceil F(v)/|v|^2\rceil).
\]
Use \(L_v+1\) further clusters, one slot of \(v\) in each, of amplitudes \(\beta_{v,l}\) and masses
\[
        \beta_{v,l}=\exp\!\left(\lambda F(v)
                          (\delta+(1-\delta)l/L_v)\right),\qquad
        m_{v,l}=\frac{\rho}{(L_v+1)\beta_{v,l}^2}
                    \quad (0\le l\le L_v).
\]
Their total squared-profile mass per label is \(\rho\). The log spacing is at most \(\lambda |v|^2\). These slots will receive transitions, and their amplitude range is important for the stationary column bound. The number of levels satisfies \(L_v\le C(1+F(v)^{1/3})\), since \(F(v)\le C|v|^3\). Thus the count of all these additional slots through cost \(u\) is \(O((1+u)^{\alpha_d+1/3})\), no larger in order than \(u^{2\alpha_d}\).

### 10.3. The auxiliary copy

Use one head and one moving cluster of mass \(\rho e^{-2\lambda F(v)}\) per real label \(v\) of enlarged height at least four. All the masses assigned so far sum to \(o(1)\), because \(\rho\) defeats the polynomial factors in \(k\). Give the head the remainder. Use precisely the auxiliary profiles \(D_j g_j\) of §3 on this single-location system, where \(D_j^2\) now completes the variance after the two preceding kinds of slots in §10.2. The type weights used in the denominators are the actual new cluster masses. Use the pure head through height \(L+4\) after the two constant levels, as specified in §3. The coefficient \(D_j\) is uniformly close to one. The overlap calculations are unchanged, since the cluster weight cancels in the inner product of two normalized profiles. All active slot counts are polynomial in \(k\).

Prescribe the same conditional third moments of §3.1, except that the all-high entries are assigned only to the first kind of clusters in §10.2. Their required tensor values are the target divided by \(\rho\) and the permutation multiplicity, so polynomial in \(k\). The extra amplitude-level slots need no all-high tensor assignments. In the preliminary cubature use independent signs on all the slots of §10.2. Exactly the low errors of §3.1 remain, so the same correction gives (HG5) and polynomial bounds in \(k\) on all larger variables. The full low and two-low conditional coefficients are unchanged. Use the independent transmitter signs \(H_p\) and the same probabilities from §4.

### 10.4. Sharing destinations without losing stationarity

We specify the routes in (HG7) for every output \(l\) of label \(a=\tau_i j\) and requested destination label \(n\) equal to \(j\) or a measured neighbor thereof. As before the non-core case gives \(|j|\ge c k\). Write \(\alpha_l\) for the output amplitude.

When \(n\) is high use the amplitude-level slot \((n,b)\) whose log amplitude is closest to \(\log\alpha_l\). When \(n\) is low use the single low slot at the head, of amplitude one. Let the chosen amplitude be \(\beta\). Then, for any prescribed \(\sigma>0\), for sufficiently small \(c_0\) and large \(k\),
\[
                   |\log\alpha_l-\log\beta|\le\sigma |j|^2.      \tag{HG22}
\]
Indeed for the two kinds of slots of §10.2 the starting log amplitude is in the desired interval for \(a\), and the change to \(n\) costs \(O(\lambda(1+|j|)^2)\) by the bounded word estimate. For an auxiliary slot on a moving type the log amplitude is \(\lambda F(v)+O_L(\log k)\), where \(v\) is at most \(L\) block shifts from \(a\). Its change to \(\lambda F(n)\) costs \(O_L(\lambda k (|j|+k)^2)\), using (HG21). For a bounded-height or head coefficient the relevant frequencies have norm \(O_L(k)\), since a bounded number of fixed generators and block shifts from the core has this bound. Then \(\lambda F(n)\le C_L c_0 k^2\). The same argument applies to low targets. The grid spacing is \(O(\lambda |n|^2)\), and \(|n|\le C |j|\). These facts prove (HG22).

There can be infinitely many incoming slots at one destination. For a given current real label \(a\) and destination slot of mass \(m'\), their total incoming mass ratio including the amplitude factor is bounded by
\[
       \sum_{l\ {\rm routed\ there}}\frac{m_{z(l)}}{m'}
                                     \frac{\alpha_l}{\beta}
          \le \frac{e^{\sigma |j|^2}}{m'\beta^2}
                           \sum_{l:i(l)=a}m_{z(l)}\alpha_l^2
          = \frac{e^{\sigma |j|^2}}{m'\beta^2}.                  \tag{HG23}
\]
The denominator is either the head mass or \(\rho/(L_n+1)\), bounded below by an inverse polynomial in \(k,1+|j|\). The **outgoing** amplitude ratio is bounded by (HG22) itself. These are the two bounds needed to choose the baseline, without any bound on the number of edges.

To see it explicitly, sum over all controls a nonnegative cluster matrix \(D\) bounding the absolute high and crossing terms of (HG8) after removal of the destination conditional atom probability. Use the triangle inequality in each coefficient and the uniform polynomial bounds on all variables. Then both its row sums and the row sums of its stationary transpose are at most
\[
                       C k^C\sum_{|j|\ge c k}
                                (1+|j|)^C e^{-(c_*-\sigma)|j|^2}.
\]
For the transpose use (HG23), grouping by the current real label and the requested input, of which there are boundedly many choices per label. This bound tends to zero. Let \(c_{\min}>0\) be the common lower bound of the continuum control kernels. Include \(4(D+D^*)/c_{\min}\) in \(B_0\), add half the global averaging operator, and fill the deficits on the diagonal. This is a reversible stochastic baseline at large \(k\). The high terms are pointwise at most \(c_{\min}/4\) times that baseline. The core terms approximate the true kernel exactly as in §4. Hence (HG8) is strictly positive and stationary and implements all required three-arm laws.

Each site has bounded Fourier support for fixed parameters because it has uniformly boundedly many slots. The number of conditional atoms is uniformly finite after \(k\) is fixed. The all-high cluster masses have tail count \(O(M(Cu)^2)\) by the two smaller labels. The auxiliary and amplitude-level masses cost at most \(O((1+u)^{\alpha_d+1/3})\) by the earlier count. In these estimates discard labels beyond a sufficiently large multiple of \(u\) in cost, using summability of square roots. This proves HP. \(\square\)

## 11. A strict gain for every infinite polynomial-growth linear group

Even without a full system of elementary shears, the static exponent \(d/3\) is always strictly improved if \(H\) is infinite of polynomial growth. Choose a nonidentity unipotent \(B\in H\) by the finite-index reduction of TG, and let \(l\ge2\) be its largest Jordan block length. Then
\[
            M(u)\ge c\,u^{\,d/3+1/(3(2l-1))}.                    \tag{HG24}
\]
Consequently every stationary realization, without any locality assumption, obeys the same lower power for \(N_\pi(e^{-u})\).

Indeed choose independent real linear forms \(\xi,\eta\) with
\(\xi B=\xi+\eta,\ \eta B=\eta\). Take a bounded open box in a linear coordinate system including these forms inside the region \(1<\eta<2,\ 0<\xi<1/2\), and dilate it by \(R\). There are \(\gtrsim R^d\) lattice points, each accessible at cost \(O(R^3)\) by ordinary coordinate increments. Now apply the fixed blank word of \(B\) any \(j\le R^{1/(2l-1)}\) times. Each stage has frequency norm \(O(R(1+j)^{l-1})\), including the finitely many intermediate controls. Thus all these paths still cost \(O(R^3)\). Different values of \(j\) give disjoint label sets by the ratio \(\xi/\eta\), which increases by exactly \(j\). This proves (HG24).

If rows have uniformly bounded support, use pairs of points from the same such translated box. Their sums are obtained by the same blank power from the doubled box and still obey the same cost bound. The triad count then gives
\[
                   N_\pi(e^{-u})
                     \ge c\,u^{\,2d/3+1/(3(2l-1))}
\]
for three arms in that class. In the finite \(H\) case even the ordinary count is only of order \(u^{d/3}\). In fact average a Euclidean norm over \(H\) to make the linear controls isometric. The norm changes by bounded amounts per step, so the last-stretch lower bound is cubic, and ordinary coordinate shifts give the reverse estimate. Thus infinite polynomial-growth \(H\) is detected by a strict exponent gain in the controlled prediction problem, independently of whether reversal is imposed on a hidden realization.
