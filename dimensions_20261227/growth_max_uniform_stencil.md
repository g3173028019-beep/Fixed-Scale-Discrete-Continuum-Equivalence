# Fixed displacement sets, local probability floors and visible values

27 December 2026. The full-lattice constructions [GU](growth_max_uniform.md) and [GUS](growth_max_uniform_scale.md) have every nearest-neighbor bond and a strictly positive floor on every actual transition. Their longer displacements can depend on position. Here are two independent reasons for distinguishing this from a common finite stencil.

## 1. A common exposed displacement is impossible with finite observations at the sharp dimension

Let the full lattice be \(\mathbb Z^n\) in units of \(a\), with reversible transition \(P\), strictly positive stationary probability and a finite jump bound. Write \(S\) for the union over all sites of the outgoing displacements. It is a finite symmetric set by the jump bound and reversibility. Call \(z_*\) a common exposed displacement if, for a nonzero integer linear functional \(\ell\),
\[
      \ell(z_*)>\ell(z)\quad(z\in S\setminus\{z_*\}),\qquad
      h=\ell(z_*)>0,\qquad P(x,x+z_*)>0\quad\text{at every }x.      \tag{79}
\]
In particular a common nontrivial finite displacement set, with every allowed displacement present everywhere, has this property by choosing a generic integer functional. No lower bound on the entries in (79) is required.

Consider a torus positive-gap comparison with a visible lattice basis of characters, as in [C6](../reconstruction_20261226/dimension_count_flat.md). Let \(g_i\) denote the complex discrete probes for \(\chi_{e_i}\), \(1\le i\le d\). Let \(a_x(p)=(U\chi_p)(x)\) be the rows of the reached isometry, and let \(\mathcal S_x=\{p:a_x(p)\ne0\}\). Since evaluation is bounded at a positive atom, \(a_x\in\ell^2(\mathbb Z^d)\), with \(a_x(0)=1\). A uniform finite bound on \(|\mathcal S_x|\) is called uniform Fourier sparsity in this note.

**Theorem GU6.** Suppose \(n=d+1\) and (79) holds. All of the following are necessary for an unlimited positive-gap realization.

1. The rows cannot be uniformly Fourier sparse.
2. For arbitrary finite subsets \(F_i\subset S^1\), there must be sites at which **all** \(g_i(x)\) lie on the unit circle and \(g_i(x)\notin F_i\) for every \(i\). In fact this set is relatively dense: each lattice cube of a sufficiently large fixed radius contains such a site. For fixed bounds on the cardinalities \(|F_i|\), the radius is uniform over the choices of values.
3. In particular even one of the selected complex phases having finite image prohibits (79), including the stronger common-stencil property. It suffices that its image **on the unit circle** is finite. This conclusion does not impose a finite list of transition probabilities.

The combined floor and smoothness consequence is that for a finite-image realization at \(n=d+1\), the minimum positive transition size (infimum over positive entries) is no greater than the supremum of the total variation distances between neighboring **displacement** laws. Otherwise supports could not change across any nearest-neighbor pair, forcing a common stencil. Thus finite image and a fixed positive floor are compatible with spatial variation as in GU, but the floor cannot be held fixed while that variation is sent to zero.

### 1.1. Propagating the multiplication defects into a slab

Let \(S_i\) act on frequency rows by \((S_i a)(p)=a(p+e_i)\). The vector-valued defects
\[
   d_{i,+}(x)=g_i(x)a_x-S_i a_x,\qquad
   d_{i,-}(x)=\overline{g_i(x)}a_x-S_i^{-1}a_x
\]
satisfy \(P d_{i,\pm}=0\) pointwise by the propagated multiplication identity in H1. For any fixed center \(o\) put
\[
                     \Gamma_o=\{x:|\ell(x-o)|\le h\}.
\]
If \(\ell(x-o)>h\), solve the equation at \(x-z_*\) for the value of \(d=d_{i,\pm}\) at \(x\). Every other argument \(x-z_*+z\) has smaller \(\ell\)-coordinate by at least one and cannot overshoot below \(-h\), since all \(\ell(z)\ge-h\). Each such replacement moves by at most twice the maximum jump \(J_0=\max_{z\in S}\|z\|_\infty\). On the other side use \(-z_*\), present everywhere by reversibility. Iteration gives
\[
     d(x)\in\operatorname{span}\{d(y):y\in\Gamma_o,\
                 \|y-x\|_\infty\le 2J_0|\ell(x-o)|\}.              \tag{80}
\]
This uses only finitely many substitutions for each \(x\), with no division by a uniform lower bound.

A fixed-width integer slab has \(\asymp(1+R)^{n-1}\) points in a sup-norm cube of radius \(R\) centered at \(o\), with the same order as an upper bound about all centers. For the upper bound fix all but one coordinate with nonzero coefficient in \(\ell\); only boundedly many choices remain. For the lower bound the kernel of \(\ell\) contains \(n-1\) independent integral vectors of bounded length, whose small integer combinations suffice. Therefore in each cube of radius \(R\) the span of every one of the defect families has dimension at most \(C(1+R)^{n-1}\), uniformly in the center.

### 1.2. A finite-dimensional estimate for the rows

Call a site covered by \(F_1,\ldots,F_d\) if some \(g_i(x)\) lies off \(S^1\) or belongs to \(F_i\). At sites with \(|g_i(x)|\ne1\) use
\[
    (|g_i(x)|^2-1)a_x
              =\overline{g_i(x)}\,d_{i,+}(x)+S_i d_{i,-}(x).
\]
Their rows in a cube therefore span a space of dimension at most twice the slab bound for this \(i\). On sites with fixed \(g_i(x)=\zeta\in F_i\), the map \(\zeta I-S_i\) is injective on \(\ell^2(\mathbb Z^d)\). Indeed a bilateral shift has no square-summable eigenvector, as is seen on each coordinate line. The span of these rows has the same dimension as the span of their positive defects. Summing over the finitely many possibilities shows that **every completely covered cube** of radius \(R\) has
\[
            \dim\operatorname{span}\{a_x:\|x-o\|_\infty\le R\}
          \le C\left(2d+\sum_i|F_i|\right)(1+R)^{n-1}.             \tag{81}
\]

Since \(n-1=d\), (81) forces a common finite support bound in the interior of such a cube. More precisely C6, proof of equation (4), constructs \(kV_d(k)\) independent vectors in the span of rows in the graph ball of radius \((4d+5)k+1\) whenever the center row contains \(k\) pairwise sup-separated frequencies at distances \(>4k\). Conjugating all rows, if needed for the row convention, preserves the dimension. This ball lies in a lattice cube of radius \(R_k=J_0((4d+5)k+1)\). Choose \(k\) large so that \(kV_d(k)\) exceeds the right side of (81) at \(R_k\). Then every site with its radius-\(R_k\) cube covered has
\[
                    |\mathcal S_x|\le T=(k-1)(8k+1)^d,            \tag{82}
\]
by covering its frequencies with cubes of radius \(4k\) about a maximal strictly separated subset. Both \(k,T\) are uniform over the center and the prescribed finite sets of the same cardinality.

### 1.3. Incidences within the slab

We show that even a fixed support bound \(T\) throughout arbitrarily large cubes is impossible under (79). This will prove assertion 1 independently of (81), and then assertion 2 by (82).

Let \(R\) be large, with the support bound on a sufficiently large cube of radius \(C_1 R\) centered at \(o\), and use the slab \(\Gamma_o\). For any \(x\in\Gamma_o\) within radius \(R\) of \(o\), and \(p\) with \(|p|_1\le R\), the visibility property of C6 provides a \(y\) within \(J_0|p|_1\) in lattice sup-distance for which \(a_y(p)\ne0\). This follows by the one-step transfer of a nonzero coefficient from \(p'\) to \(p'+e_i\) or \(p'-e_i\), starting at 0. Choose the first \(1\le l\le T\) with \(a_y(p-le_1)=0\); its existence follows from the bound \(T\) and the nonzero coefficient at \(p\). Then
\[
            d_{1,+}(y)(p-le_1)=-a_y(p-(l-1)e_1)\ne0 .
\]
By (80) the same defect coordinate is nonzero at some \(z\in\Gamma_o\) with \(\|z-x\|_\infty\le C_2(1+|p|_1)\), since \(|\ell(y-o)|\le h+\|\ell\|_1 J_0|p|_1\), where \(\|\ell\|_1\) is the sum of absolute coefficients. All sites used for the support bounds fit into the initial cube for a fixed sufficiently large \(C_1\), independently of \(R\).

Give each such slab site \(z\) the list
\[
              L_z=\bigcup_{l=1}^T
                         \big(\operatorname{supp}d_{1,+}(z)+l e_1\big).
\]
It has size at most \(2T^2\), and the argument just proved that every starting slab site \(x\) sees \(p\) on a list within distance \(C_2(1+|p|_1)\). Each such list entry covers at most \(C_3(1+|p|_1)^{n-1}\) starting slab sites. The number of available list sites within the enlarged cube is \(O(R^{n-1})\) and the starting slab has at least \(cR^{n-1}\) sites. Counting all incidences forces
\[
                 \sum_{|p|_1\le R}
                       (1+|p|_1)^{-(n-1)}\le C_4 T^2 .
\]
At \(n-1=d\) the left side diverges. For this fixed \(T\) take one sufficiently large \(R\). This rules out such a cube, completing both assertions. Assertion 3 and the variation consequence follow immediately. \(\square\)

The conclusion is limited to common exposed moves and the stated probe or sparsity conditions. It does not show that every fixed-stencil model fails when probe values can fill an infinite subset of the unit circles and the row supports have no uniform cardinality bound.

## 2. How many different displacements are required by a gap?

For this section the observation model is irrelevant. Assume \(P\) is reversible with positive stationary masses \(w\) on \(\mathbb Z^n\), spectral gap \(\gamma>0\), and
\[
             |\log w_{j+e}-\log w_j|\le\sigma\quad(|e|_1=1).
\]
The finite union of possible nonzero displacements has \(D\) pairs \(\pm z\). Write \(Q=\lfloor 2/(e^\sigma-1)\rfloor\), assuming \(Q\ge2\). Put \(H=\lceil2\pi/\sqrt\gamma\rceil\).

**Theorem GU7.** One must have
\[
                H^D\ \ge\ Q^n,\qquad
                   D\ge \frac{n\log Q}{\log H}.                   \tag{83}
\]
This remains true if the supports vary arbitrarily with position. If there are \(J\) different supports with at most \(D_0\) nonzero displacements per support then \(JD_0\ge2n\log Q/\log H\). If the neighboring displacement laws have total variation at most \(\delta\), then a uniform lower bound \(\epsilon_0\) on all positive entries necessarily satisfies
\[
                  \epsilon_0\le
                       \max\{\delta,(\log H)/(2n\log Q)\}.          \tag{84}
\]
In particular, at a fixed nonzero gap one cannot keep a fixed positive entry floor while both \(\sigma,\delta\) become arbitrarily small, with no restriction on the permitted jump radii.

**Proof.** For \(\theta\in(2\pi/Q)\{0,\ldots,Q-1\}^n\) let \(\chi_\theta(j)=e^{i\theta\cdot j}\). The adjacent bound gives
\[
      |1-e^{i\theta_i}|\,|\mathbb E_w\chi_\theta|
                   \le \sum_j |w_{j+e_i}-w_j|\le e^\sigma-1 .
\]
A nonzero grid angle has some \(|1-e^{i\theta_i}|\ge2\sin(\pi/Q)\ge4/Q\). Hence \(|\mathbb E_w\chi_\theta|\le1/2\), so its variance is at least \(3/4\).

For one representative of each pair \(\pm z\), record the angle \(\theta\cdot z\bmod 2\pi\) in one of \(H\) equal subintervals. If \(Q^n>H^D\), two grid points have the same record. At their nonzero difference \(\theta\), all displacements have \(|1-e^{i\theta\cdot z}|\le2\pi/H\). The Dirichlet form of \(\chi_\theta\) is then at most \(2\pi^2/H^2\le\gamma/2\), contradicting the gap lower bound \(3\gamma/4\). This proves (83). For (84), either \(\epsilon_0\le\delta\), or neighboring supports must coincide, so all \(2D\) nonzero displacements occur at every site and \(2D\epsilon_0\le1\). \(\square\)

## 3. An additional constraint for a filled box of steps

Assume \(P\) is positive semidefinite and reversible, and its common displacement set is the entire integer box \(\prod_{i=1}^n[-R_i,R_i]\) with \(R_i\ge1\), with positive entries at least \(\epsilon_0\) throughout. Then the mean holding probability satisfies
\[
                  \mathbb E_w P(X_0,X_0)
                    \ \ge\ c^n\epsilon_0
                           \prod_{i=1}^n\log(1+R_i)               \tag{85}
\]
with an absolute \(c>0\). Thus one cannot have all probabilities between two fixed multiples of the reciprocal box volume along a family of growing common boxes. The estimate concerns the probability floor across the *entire* box up to its moving boundary. It does not prohibit the uniform lower bound of order \(M^{-n}\) inside a smaller box of GUS.

**Proof.** Put \(p_z=\sum_x w_x P(x,x+z)\) and \(F(\theta)=\sum_z p_z e^{i\theta\cdot z}\). Then \(F(\theta)=\langle\chi_\theta,P\chi_\theta\rangle_w\ge0\) and its Haar integral is \(p_0\). For integer \(R\ge1\) let
\[
               A_R(t)=\sin(Rt)\sum_{k=1}^R\frac{\sin(kt)}{k}.
\]
These functions have a uniform absolute bound \(C\). Indeed for \(0<t\le\pi\) the terms \(k\le 1/t\) in the sum contribute at most 1 in absolute value. The other terms have bounded sum by summation by parts, since every consecutive partial sum of \(\sin(kt)\) is \(O(1/t)\). Periodicity and odd symmetry of the inner sum cover the remaining \(t\).

Pair \(F\) with \(\prod_i A_{R_i}(\theta_i)\). In each factor use \(\sin(Rt)\sin(kt)=\tfrac12(\cos((R-k)t)-\cos((R+k)t))\). Every term using any \(R+k\) vanishes by the box support. Every remaining cosine product has integral against \(F\) equal to an average of probabilities at sign variants of points inside the box, hence at least \(\epsilon_0\). The pairing is therefore at least \(\epsilon_0 2^{-n}\prod_i\sum_{k=1}^{R_i}1/k\), while positivity bounds it above by \(C^n p_0\). This gives (85). \(\square\)
