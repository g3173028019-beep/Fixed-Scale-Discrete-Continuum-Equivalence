# Dimension at every cosine parameter by moving the forecast chart

Two nearby normalized charts turn a fiber of one forecast into a family of small translations in the other. A positive conditional entropy supplies enough different translations to force growth of a discretized sumset. This rules out simultaneous dimension loss in the scalar projection and positive entropy on its stationary chart fibers.

## 1. Results

Fix a sufficiently small **positive** strength \(\epsilon\) in the cosine transition window
\[
              r=1/2+\epsilon^2/2+\rho\epsilon^4,\qquad |\rho|\le1.
\]
Use the [normalized charts](interior.md) \(T_p(z)=\mathcal T_p(z)\) for arbitrary finite or infinite reversed histories \(p\). The empty chart is an increasing affine rescaling of the actual next-plus probability. Write \(V(z)=v(z)\) for the scaled predicted state and \(Z_n=z|_n\) for the first \(n\) symbols. Let \(\nu\) be **any** equilibrium law of a Hölder potential on the full binary shift, including the observed stationary sign law. Write \(h=h_\nu,\ \chi=-\int\phi\,d\nu,\ \chi_2=-\int\xi\,d\nu\) using the [first and second log contractions](../dcet-fractals-chaos/typical-update.md).

**Theorem.** At every such parameter the following hold.

1. For each fixed chart \(p\), including the empty chart, the forecast law \((T_p)_*\nu\) is exact dimensional with dimension
   \[
                              d=\min(1,h/\chi).
                              \tag{D1}
   \]
   The exceptional set of samples can depend on \(p\). The predictive state, the whole two-sign prediction vector and every longer finite prediction vector are exact dimensional with dimension
   \[
                             d+\frac{(h-\chi)_+}{\chi_2}.
                             \tag{D2}
   \]
2. Give an infinite reversed history \(p\) the past marginal of the two-sided extension of \(\nu\), in the convention that \(p\) is adjacent to, and precedes, the input \(z\). For almost every such \(p\), the conditional information per symbol of the sampled code given \(T_p(z)\) is exactly \((h-\chi)_+\). Hence if \(h\le\chi\), including equality, almost every such chart has an almost-sure inverse. If \(h>\chi\), the conditional state laws in these charts have exact dimension \((h-\chi)/\chi_2\).
3. For every fixed chart, the Hausdorff dimension of its scalar image is \(\min(1,S)\), with \(P(S\phi)=0\). The sets in (D2) have the pressure dimension of [(46)](../dcet-fractals-chaos/state-dimension.md). The **family of charts** has the dimension in [Theorem 7](interior.md), with no parameter exception for either the set or the stationary law.
4. Section 6 gives whole graph dimensions at every parameter over both stationary rank and binary rank. Section 7 proves the full graph-level formula at and below the corresponding entropy threshold, with at most an \(O(\epsilon^8)\) shortfall above it.
5. Section 8 extends the dimension statements for the sampled laws to **every stationary ergodic binary input**. The typical-history inverse there is under the conditional input law given that history. Sections 9–10 go beyond measures. For \(h\le\chi\), every chart divides the Hausdorff and packing dimensions of **every subset of generic histories** by \(\chi\) in the first-disagreement metric \(e^{-n}\). In particular even an exceptional individual output has at most a zero-packing-dimension set of generic preimages.

In particular, at **every** cosine strength on the small critical curve \(h=\chi\), the actual stationary next-probability law is singular of dimension one and has full interval support. The preceding [critical result](critical.md) proves more for almost every strength along this curve, including exact inversion of the *empty* chart, the arcsine law and a sharp modulus test. The almost-sure inverse in item 2 above has a different quantifier: typical infinite charts at every parameter. A finite initial chart has no positive mass in that chart ensemble.

The only deep dimension-growth input below is [Meng Wu's Theorem 4.7](https://arxiv.org/pdf/2503.21923#page=20). The comparison of nearby fibers takes its motivation from that paper and [Li, Pan, Tong and Xu, §§5–6](https://arxiv.org/pdf/2608.30744). Their planar repeller theorem is not invoked. The affine-fraction identity for the heat prediction maps permits a direct proof, including Gibbs samples with dependent signs and the infinite-dimensional state. An [independent check](review-sumset.md) includes an alternative derivation of the sumset input.

## 2. The two geometric estimates

Put \(a_w=\exp S_{|w|}\phi,\ B_w=\exp S_{|w|}\xi\) for a word \(w\), evaluated at any continuation, up to uniform factors. The constants below may depend on the fixed positive strength. For two distinct codes \(z,z'\) in a single newest-sign cylinder, let \(w\) be their longest common prefix. Uniformly in \(p\),
\[
 \begin{split}
 \|V(z)-V(z')\|
 &\asymp \|P_2(V(z)-V(z'))\|\\
 &\asymp |T_p(z)-T_p(z')|+B_w ,
 \end{split}                                                    \tag{D3}
\]
where \(P_2\) projects to the first two cosine coefficients.

Indeed the first comparison follows from the invariant cone [(C25)](critical.md). The [thin-cylinder estimate](../dcet-fractals-chaos/state-dimension.md) writes a difference inside \([w]\) as its first-coordinate difference times a vector \(e_1+O(\epsilon)\) plus \(O(B_w)\). The chart functionals have bounded derivatives on the state ball and a derivative along this direction uniformly bounded below, by the normalized formula in [§8 of the chart proof](interior.md). This gives the upper estimate for the state and the Lipschitz bound for each chart.

For the lower bound \(\|V(z)-V(z')\|\gtrsim_\epsilon B_w\), consider the two opposite-sign states immediately before \(w\). Their difference, oriented plus first, is \(H=\Delta+g\) as in the [inner endpoint calculation](../dcet-fractals-chaos/transition.md), with \(g_1\ge0,\ \|g_{\ge2}\|\lesssim\epsilon g_1\). If \(g_1>K\epsilon^4\), the normalized first-coordinate pullback through \(w\) evaluates on \(H\) to at least \(g_1/2\) for sufficiently large \(K\), since its evaluation on \(\Delta\) is \(O(\epsilon^4)\) by (T3)–(T5). Thus the first output difference alone has size \(\gtrsim_\epsilon a_w\). Otherwise \(H_2=O(\epsilon^5)\), \(H_3=4C\epsilon^2+O(\epsilon^4)\) and \(\|H_{\ge4}\|=O(\epsilon^4)\), with the constant \(C>0\) of (T3). For \(P=DF_w\) at the minus-side input, the determinant of the first two coordinates of \(Pe_1,PH\) has magnitude \(\asymp\epsilon^3 a_w B_w\). In fact the normalized adjoint exterior-square entry \(13\) is of size comparable to \(\epsilon\) since \(w\ne\varnothing\) and \(r^5<1/2\), and the other terms are \(O(\epsilon^5)\), exactly as in [the calculation after (U5)](../dcet-fractals-chaos/typical-update.md). That determinant computation needs only the displayed bounds on \(H\). Since \(\|Pe_1\|\asymp a_w\), the exact vector projective secant identity gives the lower estimate for the state. This proves (D3).

The second estimate concerns the change between charts. Make the individually bi-Lipschitz change of output used in the [cross-ratio proof](interior.md), writing the resulting coordinate as
\[
        G_p(v)=\frac{\langle e_1+u_p,v\rangle}
                          {1+\langle\beta_p,v\rangle}.
\]
In particular \(G_p(V(z))\) is a uniformly bi-Lipschitz increasing function of \(T_p(z)\). The two covectors \(u_p,\beta_p\) have zero first entry. For distinct \(p,q\), put \(t=(u_q-u_p)_2\), which is nonzero and tends to zero when the common prefix tends to infinity. By [the pullback comparison in §8](interior.md),
\[
 \begin{gathered}
 \|(u_q-u_p)_{\ge3}\|\le2\epsilon |t|,\qquad
 \|\beta_q-\beta_p\|\le C\epsilon^2 |t|,\\
 \|(u_p)_{\ge3}\|=O(\epsilon^2),\qquad
 \|u_p\|=O(\epsilon),\qquad\|\beta_p\|=O(\epsilon^3).
 \end{gathered}
\]
Define
\[
                         D_{p,q}=(G_q-G_p)/t .
\]
These functions are uniformly bounded and uniformly Lipschitz on the state ball by direct subtraction, including as \(q\to p\). More importantly, for two states \(v,v'\) in the same newest-sign cylinder and with \(G_p(v)=G_p(v')\),
\[
                 |D_{p,q}(v)-D_{p,q}(v')|\asymp_\epsilon\|v-v'\|
                   \qquad\text{uniformly in }p\ne q.            \tag{D4}
\]
To check this put \(H=v-v'\), \(y=G_p(v)\). Then \((e_1+u_p-y\beta_p)(H)=0\). Since \(\epsilon\|H_{\ge3}\|\le\|P_2H\|/4\) by (C25), we get \(|H_1|\le C\epsilon\|P_2H\|\) and \(|H_2|\ge(1-O(\epsilon^2))\|P_2H\|\). On this fiber,
\[
 D_{p,q}(v)=
       \frac{(u_q-u_p-y(\beta_q-\beta_p))(v)}
            {t(1+\beta_q(v))}.
\]
In the difference at \(v,v'\) the numerator divided by \(t\) changes by \(H_2\) plus an error bounded by \((2\epsilon+C\epsilon^2)\|H_{\ge3}\|+C\epsilon^2\|P_2H\|\). Variation of the denominator adds \(O(\epsilon^3\|H\|)\). Thus the total variation has a lower bound \(c\|P_2H\|\), proving (D4). Removing the slowly varying scalar part of the denominator before differencing the two charts is essential here.

## 3. An entropy formula before dimension growth

Use the two-sided extension of \(\nu\), with split
\[
       (p,z)=(\ldots,z_{-2},z_{-1}\mid z_0,z_1,\ldots),
\]
writing the history \(p\) in the order \(z_{-1},z_{-2},\ldots\) in chart subscripts. The left shift \(F\) takes \((p,z)\) to \((z_0p,\sigma z)\). Write \(\lambda(dp)\nu_p(dz)\) for the joint law. The Gibbs bounds imply \(C^{-1}\nu\le\nu_p\le C\nu\) for \(\lambda\)-almost every \(p\), by taking limits of conditional cylinder probabilities after finite histories. The new-sign probabilities \(q_i(p)=\nu_p[z_0=i]\) are bounded away from zero. The shift on this joint space is ergodic.

The normalized restriction identity is exact:
\[
    T_p(i z)=\alpha_{p,i}+c_{p,i} T_{ip}(z),\qquad
                   0<c_-\le c_{p,i}\le c_+<1 .
\]
In fact \(c_{p,i}\) is the relative width of the child. Along a sample put \(W_n=\prod_{j<n} c_{p_j,z_j}\), \(p_j=z_{j-1}\cdots z_0 p\), so that \(W_n\asymp a_{Z_n}\). The mean costs of \(q\) and \(c\) are \(h\) and \(\chi\) by the entropy formula and the ergodic theorem. Put
\[
 g(p,z)=\Pr(z_0\text{ has its sampled value}\mid p,T_p(z)),
 \qquad b=\int -\log g\,d(\lambda\nu_p).
\]
The integral is the conditional entropy \(H(z_0\mid p,T_p(z))\). It is finite. Given the first sign, the remaining observation is obtained by subtracting \(\alpha_{p,z_0}\) and dividing by \(c_{p,z_0}\). Thus if \(\nu_{p,y}\) is the conditional input law given \(p,T_p=y\), the chain rule gives
\[
       -\log\nu_{p,T_p(z)}[Z_n]
                   =\sum_{j<n}-\log g(F^j(p,z))=nb+o(n)
                    \quad\text{almost surely}.                 \tag{D5}
\]
In particular \(b=0\) makes the first posterior equal to one almost surely, and applying the identity at every depth gives a point mass, not just zero information rate.

**Local dimensions.** For \(\lambda\)-almost every \(p\), the scalar law \(\mu_p=(T_p)_*\nu_p\) and the conditional state laws given \(T_p\) are exact dimensional with respective dimensions
\[
        d=\frac{h-b}{\chi},\qquad f=\frac b{\chi_2}.
                                                              \tag{D6}
\]
The state law \(V_*\nu\) has exact dimension \(d+f\). Here and in this section \(d\) is defined by (D6), pending the identification in (D1).

To prove the scalar assertion, let \(g_s(p,z)\) be the ratio of the mass in a radius-\(s\) ball about \(T_p(z)\) coming from the sampled first symbol to the whole ball mass, under \(\nu_p\). Use closed balls. Differentiation of finite measures gives \(g_s\to g\) almost surely. The supremum of \(-\log g_s\) for \(0<s\le1\) is integrable. Indeed, for each of the two submeasures select balls where its ratio to the total is less than \(e^{-u}\). The bounded-overlap covering theorem for intervals covers the corresponding centers by a subcollection of bounded multiplicity. Thus their submeasure is \(O(e^{-u})\), uniformly in \(p\). One can take rational radii by approximation from above.

For \(0\le k\le n\), the restriction identity and iteration of these ratios yield
\[
 -\log\nu_p\{z'\in[Z_k]:|T_p(z')-T_p(z)|\le W_n\}
   =\sum_{j<n}-\log q_{z_j}(p_j)
     +\sum_{k\le j<n}\log g_{W_n/W_j}(F^j(p,z))
   =nh-(n-k)b+o(n).                                           \tag{D7}
\]
After the last division the radius is one and the normalized image lies in \([0,1]\). The error is uniform over \(k\). For \(n-j\ge M\), replacement of the log ratio by \(\log g\) costs at most the shift of \(\sup_{s\le c_+^M}|\log g_s-\log g|\), whose integral tends to zero by domination. The last \(M\) terms cost \(o(n)\) for each fixed \(M\) by integrability and Borel–Cantelli. Apply the ergodic theorem to the other terms and then send \(M\to\infty\). Ordinary partial-sum errors \(o(j)\) have maxima \(o(n)\) through depth \(n\). This proves (D7), including along random choices of \(k\). Taking \(k=0\) and using the bounded width ratios gives the scalar assertion. The fiber assertion follows from (D5) and (D3), since on a fiber within a newest-sign cylinder the first differing position has state distance comparable to \(B_w\). The successive factors for that scale are bounded away from zero and one.

For the state dimension, work first within a newest-sign cylinder. At radius \(e^{-L}\), take \(k\) where \(\exp S_k\xi(z)\) first crosses \(e^{-L}\), and \(n\) where \(W_n\) first crosses \(e^{-L}\). Then \(k/L\to1/\chi_2\), \(n/L\to1/\chi\). By (D3), a ball in state space is sandwiched by the tests of (D7) with these two depths changed by bounded amounts. The constants in (D3) and the comparability of products only affect those bounded changes. It follows that the state dimension is \(d+f\). The projection to the first two coefficients is bi-Lipschitz there, and they are equivalently measured by the two-sign probability vector, by [the triangular identity](critical.md). Thus mixing the two cylinders is legitimate by differentiation in the plane. Their images in state space are also disjoint: opposite-sign states either differ in first coordinate or have the nonzero third-coordinate difference from the inner endpoint calculation. Longer prediction vectors are Lipschitz functions of the state and determine the two-sign law by summation. This proves the assertion for all of these laws. Comparability of \(\nu_p\) and \(\nu\) permits either input law in these unconditional dimension statements.

The conclusion for conditional state laws also passes between these comparable probabilities, or to their normalized restrictions to either fixed newest symbol whenever it has positive conditional probability. Indeed the conditional density after changing input law is its original bounded likelihood ratio divided by the conditional mean of that ratio. On restricting to a symbol one restricts the fiber measure and normalizes. The cylinder ratios in (D5) beyond the fixed symbol change by a constant along each path under this restriction.

## 4. Moving a fiber forces the alternative \(f=0\) or \(d=1\)

Assume for contradiction \(f>0,\ d<1\). Work within the newest-plus cylinder, using as a fixed reference state law \(\mu\) the projection of \(\nu\) conditioned on that cylinder. By (D3) this is equivalently a planar measure in the first two coefficient coordinates. On this compact set the symbolic code is recovered continuously from the state. For \(\lambda\)-almost every \(p\), the projection \(P=G_p\) has \(\mu\)-law of dimension \(d\) and its conditional measures \(\mu_y^P\) on \(P=y\) have dimension \(f\), by (D6). For another such \(Q=G_q\), (D4) makes \(Q\) bi-Lipschitz on every \(P\)-fiber with constants allowed to depend on the pair. A Borel set of full \(Q_*\mu\)-mass and dimension \(d\) therefore has dimension at least \(f\) by disintegration. In particular \(d>0\).

We use the following precise input from [Wu, Theorem 4.7](https://arxiv.org/pdf/2503.21923#page=20). Write \(\mathcal D_k(x)\) for the containing half-open dyadic cell of mesh \(2^{-k}\). Fix \(0<\gamma<1\) and an integer \(\ell>0\). There is \(\delta>0\) such that for all sufficiently large \(n\) the following holds for subsets \(A,B\) of the mesh-\(2^{-n}\) grid in \([0,1]\). Suppose a probability \(\eta\) on that grid gives \(A\) at least half its mass. For each \(a\in A\) require
\[
  \#\{1\le k\le n:
      \eta(\mathcal D_k(a))\ge2\eta(\mathcal D_{k+\ell}(a))\}
                          \ge (1-\gamma/2)n.
                                                               \tag{D8}
\]
If \(|B|\le 2^{(1-\gamma)n}\) and \(B_a\subset B\) have \(|B_a|\ge |B|^{1-\delta}\) for every \(a\in A\), then
\[
                 \left|\bigcup_{a\in A}(a+B_a)\right|
                               \ge |B|^{1+\delta}.
                                                               \tag{D9}
\]
Only this additive theorem is external to the argument in this section. We verify the assumptions, including the uniformity needed when \(q\) tends to \(p\).

### 4.1. Fiber spreading from conditional information

Choose \(\gamma=(1-d)/2\). Take \(L\) so large that all the functions \(D_{p,q}/L\) take values in \([-1/8,1/8]\), and increase it if needed as specified in §4.3. All have the same bi-Lipschitz bounds on single \(P\)-fibers by (D4). For \(\lambda\)-almost every \(p\), at \(\mu\)-almost every sampled state \(v\) the following assertion holds, uniformly in \(q\ne p\). Let \(y=P(v)\) and \(a(v)=u+D_{p,q}(v)/L\) with \(1/4\le u\le3/4\). For the image \(\zeta=a_*\mu_y^P\), some fixed integer \(\ell_1\) makes
\[
   \zeta(B(a(v),2^{-k}))\ge
                 4\zeta(B(a(v),2^{-k-\ell_1}))
                                                               \tag{D10}
\]
hold for at least \((1-\gamma/16)n\) indices \(1\le k\le n\), eventually in \(n\). The common sufficient test below for these indices is independent of \(q,u\).

Indeed (D5) with \(b>0\) implies that the stationary sampled conditional probability of its own length-\(m\) prefix tends to zero as \(m\to\infty\). For any fixed \(\eta_0>0\), choose \(m\) so the probability of this prefix mass exceeding a sufficiently small fixed constant \(\theta>0\) is below \(\eta_0\). By ergodicity, at all but at most asymptotic frequency \(\eta_0\) of starts \(j\), the conditional ratio
\[
                   \nu_{p,T_p(z)}[Z_{j+m}]/\nu_{p,T_p(z)}[Z_j]
\]
is at most \(\theta\). This uses the exact shift of the conditional law in (D5). Conditioning on the first sign keeps these ratios unchanged for \(j\ge1\). Passing to the reference \(\mu_y^P\) changes them by a bounded factor independent of \(p\) by Gibbs comparability, so fix \(\theta\) small enough to give at most \(1/4\). The almost-sure statement transfers to \(\lambda\times\mu\) by the same comparability.

By (D3) and (D4), on the fiber the \(a\)-distance between points first splitting after \(j\) symbols is between \(c_1\exp S_j\xi\) and \(C_1\exp S_j\xi\). For each \(k\) take \(j\ge1\) first such that \(C_1\exp S_j\xi(z)\le2^{-k}\). The larger ball in (D10) contains the fiber portion of \([Z_j]\). Since \(\xi\) is bounded and strictly negative, choosing \(\ell_1\) sufficiently large makes the smaller ball lie in \([Z_{j+m}]\). The starts chosen for \(k\le n\) are at most \(C_2 n\) and each occurs at most \(C_2\) times for a fixed \(C_2\). Thus \(\eta_0\) can be chosen in advance so the failing indices have frequency below \(\gamma/16\). This proves (D10).

Choose an integer \(\ell_0\) large enough that for any point in \([-1/8,1/8]\), translating by uniform \(u\in[1/4,3/4]\) gives probability below \(\gamma/1024\) of being within \(2^{-k-\ell_0}\) of a level-\(k\) boundary, uniformly in \(k\ge1\). On any fixed fiber Fubini and Markov give a translation for which all but \(1/16\) of the fiber mass have at most \(\gamma n/16\) such bad indices. Whenever the boundary test succeeds, the level-\(k\) cell contains the centered ball of radius \(2^{-k-\ell_0}\), and the level-\(k+\ell_0+\ell_1\) cell lies in the ball of radius \(2^{-k-\ell_0-\ell_1}\). Use (D10) at \(k+\ell_0\) through \(n\) and discard the last \(\ell=\ell_0+\ell_1\) indices. Rounding points down to the mesh-\(2^{-n}\) grid preserves all coarser dyadic cells. Hence for large \(n\) the rounded image probability satisfies (D8) at all rounded points passing the indicated tests. In particular \(\ell\), and now the gain \(\delta\) in (D9), are fixed before choosing the accuracy in the dimension estimates.

### 4.2. Selecting close charts and many good points on one fiber

Decrease \(\delta\) if necessary to ensure \(0<\delta<1\). Choose \(\eta>0\) sufficiently small that
\[
 d+6\eta<1-\gamma,\qquad
 d-6\eta>(d+6\eta)(1-\delta),\qquad
 (d-6\eta)(1+\delta)>d+6\eta.
                                                               \tag{D11}
\]
For a scalar projection \(P\), the good projection tests at a sample \(v\) are
\[
       s^{d+\eta}\le (P_*\mu)(B(P(v),s))\le s^{d-\eta}
                                                               \tag{D12}
\]
at all sufficiently small radii, and the good conditional test is
\[
                   \mu_{P(v)}^P(B(v,s))\le s^{f-\eta}.
                                                               \tag{D13}
\]
Use the planar state metric given by \(P_2\) in (D3). The tests are almost sure for almost every chart. We can select a positive-\(\lambda\)-measure set of charts and a common threshold for (D12) below which that test holds on at least \(0.999\) of \(\mu\), separately for each chart. This follows by increasing the threshold index in the full-measure convergence statement. All selections can use rational radii and measurable conditional probabilities. Since \(\lambda\) is nonatomic, choose a typical accumulation point \(p\) belonging to this set with all the almost-sure assertions above, and different charts \(q\) from the set converging to \(p\).

Write \(P=G_p,\ Q=G_q\). For each such pair take \(n\) so \(r_0=2^{-n}\le |t|<2r_0\). Here \(r_0\) is a resolution, unrelated to the heat multiplier \(r\). In particular \(n\to\infty\). Let \(E\) be the set of states satisfying (D12) for both projections and (D13) for \(P\), with threshold for (D13) reduced if necessary. Then \(\mu(E)>0.99\) for every pair. We only use radii of order \(r_0,r_0^2\) times fixed constants below.

Partition the planar state into dyadic cells \(C_n(v)\) of side \(r_0\). At all sufficiently large \(n\), a set \(E'\subset E\) of mass greater than \(0.9\) satisfies the common symbolic test of (D10) and
\[
            \mu(C_n(v)\cap E)\ge\tfrac12\mu(C_n(v))
                          \ge\tfrac12 r_0^{d+f+\eta}.
                                                               \tag{D14}
\]
For the first inequality discard the cells with less than half their mass in \(E\), at a total cost at most \(2\mu(E^c)\). For the second use exact state dimension \(d+f\): a centered ball of radius \(r_0\) is covered by the cell and a bounded number of neighbors, and the total mass of cells for which this neighbor sum exceeds \(2^{n\eta/2}\) times their own mass is \(O(2^{-n\eta/2})\). The other test follows from §4.1 at the fixed \(p\).

By disintegration choose \(y\) with \(\mu_y^P(E')>0.9\), taking a fiber on which the preceding conditional calculations hold. Choose \(u\) by the translation argument of §4.1 on this fiber and put
\[
                     \alpha(v)=u+D_{p,q}(v)/L .
\]
Let \(\eta_n\) be the probability obtained by rounding \(\alpha_*\mu_y^P\) down to the mesh-\(r_0\) grid. Take \(A\) to be the rounded positions of points in \(E'\cap P^{-1}(y)\) which also pass the translated boundary test. Then \(\eta_n(A)>1/2\) and (D8) holds at each member. Choose one such representative \(v_a\) for each \(a\in A\).

### 4.3. Counting the translations

For each \(a\in A\) set \(E_a=E\cap C_n(v_a)\). Take \(B_a\) to be the mesh-\(r_0\) lower roundings of the numbers
\[
                          \frac12+\frac{P(v)-y}{L t},
                              \qquad v\in E_a ,
\]
and \(B=\bigcup_a B_a\). All lie in \([0,1]\) for the fixed sufficiently large \(L\): the planar cell diameter is \(O(r_0)\) and \(P\) has a uniform Lipschitz bound in the planar state metric. This choice uses only the geometric constants of §2 and is made before the spreading estimates. The sign of \(t\) is immaterial.

We record the three counts for large \(n\):
\[
   |B|\le r_0^{-d-6\eta},\qquad
   |B_a|\ge r_0^{-d+6\eta},\qquad
   \left|\bigcup_{a\in A}(a+B_a)\right|\le r_0^{-d-6\eta}.
                                                               \tag{D15}
\]
Indeed every \(P(v)\) with \(v\in\bigcup E_a\) is within \(O(r_0)\) of \(y\), and every \(Q(v)\) is too, since \(Q-P=tD_{p,q}\) is uniformly \(O(r_0)\). For either projection the images of these good points meet at most \(C r_0^{-d-3\eta}\) intervals of any mesh comparable to \(r_0^2\). To see this take a separated set at that mesh. Disjoint balls of a fixed smaller radius about its points have masses at least \(c r_0^{2(d+\eta)}\) by (D12). All lie in a ball of radius \(O(r_0)\) about any one such point, whose mass is at most \(C r_0^{d-\eta}\). This proves the first bound after rescaling. It also gives the third bound because on \(E_a\)
\[
  \frac12+\frac{Q(v)-y}{Lt}+u
       =\frac12+\frac{P(v)-y}{Lt}+\alpha(v)
       = b_v'+a+O(r_0),
\]
where \(b_v'\) is the corresponding rounded element of \(B_a\). The last error uses the uniform Lipschitz bound on \(D_{p,q}\) over a cell about \(v_a\). Each mesh interval of the scaled \(Q\)-values consequently accounts for only boundedly many grid sums.

For the second bound, a single rounded \(P\)-bin in \(E_a\) has horizontal width \(O(r_0^2)\) before rescaling and hence marginal mass at most \(C r_0^{2(d-\eta)}\) by (D12). On each nonempty slice of \(E_a\) inside this bin choose a good center in the slice. The slice has conditional mass at most \(C r_0^{f-\eta}\) by (D13), since its state diameter is \(O(r_0)\). Disintegration gives mass at most \(C r_0^{2d+f-3\eta}\) in that bin. By (D14), \(|B_a|\ge c r_0^{-d+4\eta}\), proving the second bound after absorbing the constant.

Now (D11) and (D15) give \(|B|\le2^{(1-\gamma)n}\) and \(|B_a|\ge |B|^{1-\delta}\), while
\[
        |B|^{1+\delta}\ge r_0^{-(d-6\eta)(1+\delta)}
                            > r_0^{-d-6\eta}.
\]
This contradicts (D9). Thus \(f=0\) or \(d=1\). Since \(0\le d\le1,\ b=\chi_2 f\), (D6) forces
\[
                 b=(h-\chi)_+,\qquad d=\min(1,h/\chi).
                                                               \tag{D16}
\]
In particular (D2) and the conclusions for typical infinite chart histories are proved.

## 5. Every initial chart, including the original scalar forecast

The restriction to typical histories in §3 can be removed for dimension. A decoder using only finite-resolution data suffices for this passage.

Fix any finite or infinite history \(p_0\), and sample \(z\sim\nu\). In this section write \(p_j=z_{j-1}\cdots z_0p_0\), \(Y=T_{p_0}(z)\), \(C_N(Y)\) for a grid cell of mesh \(e^{-N}\), and \(W_j\) for the relative width along this starting chart. For any fixed \(0<\zeta<1\) put \(m=\lfloor(1-\zeta)N/\chi\rfloor\). For \(0\le k\le m\) one has, almost surely and uniformly in \(k\),
\[
 -\log \Pr_\nu\{Z_m\text{ has its sampled value}\mid Z_k,C_N(Y)\}
                         \le (m-k)b+o(N)
                                                               \tag{D17}
\]
in the sense of a limsup inequality. This holds also for \(m\) any smaller nonnegative depth, simultaneously. We give details because an infinite initial history drawn from \(\lambda\) cannot simply be replaced in the exact conditional probabilities.

Choose a continuous two-component probability predictor \(Q_i(p,y)\), strictly positive on the compact infinite-history and observation space, with stationary expected log loss at most \(b+\eta\). Such predictors exist by first mixing the exact posterior vector with a small uniform component and then approximating in \(L^1\) by continuous functions, clipping the first entry to a compact subinterval of \((0,1)\) and taking the second by subtraction. The posterior mixture increases expected log loss by at most minus the log of the retained weight.

For trial prediction at \(j\ge k\), extend the already observed \(j\) symbols in reverse order by any fixed infinite history. Map the observed cell center through the inverse affine restriction determined by the known initial chart and those \(j\) symbols, clipping to \([0,1]\). Use \(Q_i\) at this history and position. The predicted cell-center position differs from \(T_{p_j}(\sigma^j z)\) by at most \(e^{-N}/W_j\), uniformly exponentially small through the allowed depths by the ergodic rate of \(W_j\). Couple the input to an actual two-sided stationary sample. Both the trial history and \(p_j\) share the first \(j\) digits with its history at step \(j\). Uniform convergence of chart restrictions and continuity of the log predictor therefore make the cumulative difference from its stationary log loss \(o(N)\). By ergodicity, every suffix from \(k\) to \(m\) has trial log loss at most \((m-k)(b+\eta)+o(N)\), uniformly over these depths. This assertion concerns only the one-sided sample after the coupling is integrated out.

The trial predictions multiply to a conditional probability vector on the missing words for each \(Z_k,C_N(Y)\). Under the true conditional vector the probability that the sampled trial probability exceeds the true probability by a factor \(e^{\eta N}\) is at most \(e^{-\eta N}\), by summing the trial vector. This remains summable over \(O(N^2)\) pairs of depths. Borel–Cantelli and countably decreasing \(\eta\) prove (D17).

In particular
\[
 -\log\nu\{z'\in[Z_k]:Y(z')\in C_N(Y(z))\}
                        \ge mh-(m-k)b-o(N).
                                                               \tag{D18}
\]
Indeed the mass in the finer word and the cell is at most \(\nu[Z_m]\). The same bound holds for a ball of radius \(e^{-N}\) about \(Y\). For each \(k\), inside each prefix take its projected submeasure and sum the mass of cells where the cell and its two neighbors together exceed \(e^{\eta N}\) times the cell mass. This loses at most \(3e^{-\eta N}\) of each submeasure and thus the same total sampled probability, summably even after the union over \(k\). In particular at \(k=0\), sending \(\zeta\downarrow0\) gives lower local dimension at least \((h-b)/\chi\). The opposite upper local bound \(\min(1,h/\chi)\) follows from the ambient line and the sampled cylinder masses and widths. By (D16) these match, proving (D1).

Using the exact observation in the trial argument instead, with arbitrary \(m\to\infty\), gives for every starting chart
\[
   \limsup_m -m^{-1}\log\Pr_\nu\{Z_m\text{ has its sampled value}\mid Y\}
                          \le b=(h-\chi)_+\quad\text{a.s.}      \tag{D19}
\]
The same upper rate holds in entropy by counting the \(2^m\) words in the exponential tail of the conditional information. This establishes zero exact conditional rate for all charts when \(h\le\chi\). Unlike (D5), this is an asymptotic inequality and need not identify the first posterior.

## 6. Pressure and graph consequences at fixed parameters

The cylinder upper bounds use no parameter exclusions. For the scalar set use \(\sum_{|w|=n}a_w^s\asymp e^{nP(s\phi)}\). For the reverse inequality apply (D1) to the Gibbs law of \(S\phi\), whose entropy is \(S\chi\). In the state and two-sign cases the [thin-cylinder covers](../dcet-fractals-chaos/state-dimension.md) apply. When \(S\le1\) projection suffices for the lower bound. When \(S>1\) take the Gibbs law of \(\phi+u\xi\) at pressure zero in (D2). This gives \(h=\chi+u\chi_2\) and dimension \(1+u\), proving the asserted set dimensions. The Gibbs tilts are measures on the *same* forecast maps, with no change to the maps or likelihoods.

For the actual law on the small critical curve, [critical.md, §§2 and 4](critical.md) proves at **every** such strength that all sibling hulls strictly overlap and the mean-zero \(\psi-\phi\) has positive asymptotic variance. The limsup of its sums is infinite almost surely by the central limit theorem and ergodicity. Thus the upper length density is infinite at sampled forecasts, proving singularity. The interval support follows by covering by children. Formula (D1) now gives dimension one without averaging strengths.

**A general companion coordinate.** Suppose \(X\) is a continuous metric-space coordinate on the compact shift, with cylinder diameters at most \(C e^{-\Lambda_w}\) for \(\Lambda_w\) of bounded distortion, and \(\Lambda_{Z_n}/n\to\lambda_0>0\) at typical inputs. Assume also the lower separation
\[
       \operatorname{dist}(X(z),X(z'))\ge e^{-\Lambda_{Z_n}-o(n)}
                         \quad\text{if } |z\wedge z'|=n
                                                               \tag{D20}
\]
for typical \(z\) uniformly over relevant partners, with no exact identifications at bounded split depth there. For \(\lambda_0>\chi\), at radius \(e^{-N}\) a ball in the joint coordinates \((X,T_{p_0})\) requires agreement through \(k=\lfloor(1-\zeta)N/\lambda_0\rfloor\) for all large \(N\). Thus (D18) at \(m=\lfloor(1-\zeta)N/\chi\rfloor\) gives lower local dimension \(d+b/\lambda_0\) upon letting \(\zeta\downarrow0\). The typical cylinder covers by one ball and by \(O(1+a_w e^{\Lambda_w})\) balls of the smaller scale give the matching upper bound, with the local passage by the [typical-cover argument](regularity.md). For \(\lambda_0\le\chi\) projection to \(X\) and the one-ball cover give \(h/\lambda_0\). Together these are precisely
\[
                     G(h/\lambda_0,\chi/\lambda_0)
                                                               \tag{D21}
\]
of (R11), with no genericity assumption.

* For the chart family use \(X=R\), the projective cross-ratio. Its separation [(14)](interior.md) gives \(\lambda_0=\chi_2-\chi>\chi\). By the chart metric equivalence (13) the law dimension is \(d+b/(\chi_2-\chi)\). Above pressure zero, applying this to the equilibrium of \(\phi+u(\xi-\phi)\) with pressure zero gives the set lower bound \(1+u\). Below or at pressure zero use the scalar projection. These match the rectangle-cover upper bounds in Theorem 7 of that note.
* For stationary rank or binary rank use respectively \(\psi_H=\psi\) or \(\psi_H=-\log2\) as in [the joint graph review](review-graphs.md), and \(\Lambda_w=-S_{|w|}\psi_H\) up to bounded errors. Condition (D20) holds at typical Gibbs codes by sublinear runs. Formula (D21) gives the law dimension for every chart and every Gibbs input. The graph as a set has Hausdorff and box dimensions
\[
         1+\max(0,\beta(1)),\qquad P(\phi+\beta(1)\psi_H)=0.
\]
Indeed if \(\beta(1)>0\), take the equilibrium of \(\phi+\beta(1)\psi_H\), with \(h=\chi+\beta(1)\lambda_0\le\lambda_0\). Equation (D21) then attains this dimension. The other case follows by rank projection, and the box upper bounds are the stopping covers in [the spectrum proof](regularity.md). In particular the graph excess over binary rank is \(\max(0,P(\phi))/\log2\) at **every** parameter, even at parameters with unresolved interior.

In the companion-coordinate argument the vertical coordinate can always be the original scalar prediction, or any chosen finite or infinite initial chart. In the chart-family application one uses the original prediction as a function of the input indexing the chart.

## 7. Pointwise graph spectra up to and including the entropy threshold

Use the notation of [(R8)–(R12)](regularity.md) for either horizontal potential \(\psi_H\) in §6. To distinguish the symbolic ratio from the conditional entropy \(b\) above, write \(x=\chi_t/\lambda_t=-\beta'(t)\), \(q=F(x)=h_t/\lambda_t\), for the equilibrium state of \(t\phi+\beta(t)\psi_H\). The exterior constant-tail exponent is \(\gamma=\chi_+/\lambda_+>1\). For the rank exponent \(a>0\) let
\[
   \mathcal G(a)=\max_{x\ge a}
       G\left(\frac{aF(x)}{x},\, a+\gamma(1-a/x)\right)
\]
over the symbolic ratio interval. Let \(\nu_H\) be the equilibrium for \(\psi_H\), so it is the stationary sign law for stationary rank and fair signs for binary rank.

**Theorem.** For every parameter satisfying \(h_H\le\chi_H\) under \(\nu_H\), the graph dimension on the exponent-\(a\) level is \(\mathcal G(a)\), simultaneously for all charts and all positive levels in (R10). For every parameter the same is true on \(a\ge b_*=-\beta'(S)\), and the zero level has dimension zero. Even above the entropy threshold the graph dimension on each positive level is between \(\mathcal G(a)-C\epsilon^8\) and \(\mathcal G(a)\) at every parameter. The generic formula of (R12) remains exact throughout.

**The lower bounds for a given ratio.** The covering upper bounds and the forced-block construction [(R20)–(R21)](regularity.md) work at every parameter. For \(a\ge b_*\), use the maximizing ordinary Gibbs sample at \(x=a\) and (D21), with the upper endpoint treated by rank projection as in that note. This also realizes the choice \(x=a\) at any interior \(a\). Consider now \(0<a<b_*\) and an interior \(x>a\). In the block construction let \(f_j,k_j\) count free and prescribed long-run sites through depth \(j\). At the ends of the prescribed runs the horizontal and vertical costs per \(\lambda_t f_j\) approach
\[
           \Lambda=1+L,\qquad M=x+\gamma L,\qquad L=x/a-1.
\]
Throughout the construction the respective costs are
\[
   \Lambda_j=\lambda_t f_j+\lambda_+ k_j+o(j),\qquad
   V_j=\chi_t f_j+\chi_+ k_j+o(j),\qquad
         0\le\frac{\lambda_+k_j}{\lambda_t f_j}\le L+o(1).
\]
The target for this ratio is \(G(q/\Lambda,M/\Lambda)\). If \(M\ge\Lambda\), rank projection already gives the target \(q/\Lambda\). Otherwise \(x<1\), and \(V_j/\Lambda_j\le M/\Lambda+o(1)<1\).

For a graph ball of radius \(e^{-N}\), choose \(k\) and \(m\) at the last depths below \((1-\zeta)N\) in horizontal and vertical cost respectively. Use the logs of the actual cylinder lengths and widths, which have bounded positive increments. Then \(k\le m\) eventually, and (D20) on the support of the block law forces the first \(k\) digits. The trial argument of (D17)–(D18) for this law gives a lower bound on the negative log of the graph ball mass of
\[
                 h_t f_m-(h_t-\chi_t)_+(f_m-f_k)-o(N).
                                                               \tag{D22}
\]
Here are the details of the change of law. Trial probabilities at prescribed sites assign probability one to the prescribed sign. At free sites use the continuous stationary predictor for the equilibrium at \(t\), whose stationary log loss is arbitrarily close to \((h_t-\chi_t)_+\) by (D16). With the true scalar coordinate, the log loss on the two-sided shift is continuous. Approximate it uniformly by a function of finitely many digits. Only boundedly many sites per block have windows cut by a guard or forced run. The uniform free-block averages of this local function follow by the same exponential-deviation and short-prefix argument as (R21), for countably improving approximations. The cell error through \(m\) is exponentially small by construction. The likelihood-ratio and neighbor tests in (D17)–(D18) hold for all \(k,m\le C N\) by summability, permitting these sample-dependent choices. Lastly the sampled cylinder log mass is \(h_t f_m+o(m)\) by (R21). This proves (D22).

Since \(\lambda_t f_m\ge((1-\zeta)N-o(N))/M\) and \(\lambda_t f_k\ge((1-\zeta)N-o(N))/\Lambda\), letting \(\zeta\downarrow0\) gives lower graph dimension
\[
 \begin{cases}
       q/M,&q\le x,\\
       x/M+(q-x)/\Lambda,&q>x .
 \end{cases}                                                   \tag{D23}
\]
The first is exactly the target since \(q\le x\le M\). In the second case the shortfall from the target is nonnegative and at most
\[
                    (q-x)(1/M-1/\Lambda).
                                                               \tag{D24}
\]
Indeed the target is \(\min(q/M,1+(q-M)/\Lambda)\). Endpoints follow by approximation through interior ratios, including \(x=a=b_-\) by taking \(x\downarrow a\). Only a maximizing \(x>a\) with \(q>x\) and \(M<\Lambda\) can leave a gap.

**Which ratios can maximize?** Write \(J=\phi-\psi_H\) and \(P_0(t)=P(\psi_H+tJ)\), and put \(p_i=P_0^{(i)}(0)\). For \(K=3\) in stationary rank or \(K=2\) in binary rank, define
\[
   c_j=K2^{-j}-8^{-j}/2,\quad
   C=\sum_{j\ge1} c_j,\quad B=\sum_{j\ge1}c_j^2,\quad
   T=\sum_{i,j\ge1}c_i c_j c_{i+j}.
\]
The analytic expansion [(13)](../dcet-fractals-chaos/dimensions.md) and sign reflection give \(J=-\epsilon^2\sum_{j\ge1} c_j z_0 z_j+O(\epsilon^4)\) in Hölder norm. At the constant tail \(\gamma=1+(C/\log2)\epsilon^2+O(\epsilon^4)\). Uniformly in the window,
\[
  p_1=h_H-\chi_H=O(\epsilon^4),\quad
  p_2=B\epsilon^4+O(\epsilon^6),\quad
  p_3=-6T\epsilon^6+O(\epsilon^8).
                                                               \tag{D25}
\]
For the cubic coefficient take the asymptotic third cumulant under the fair law at zero. Each pair term has mean zero, and the only triples of edges contributing are triangles with gaps \(i,j\) in six orderings. Absolute summability permits the infinite sums, or one may truncate the observable in Hölder norm and then take the limit. For finite-range truncations the pressure derivative equals the limiting cumulant divided by length by the analytic transfer gap. The second coefficient similarly counts identical pairs. Variation of the initial potential from the fair one is \(O(\epsilon^2)\) and is absorbed into the remainders.

Uniformly on bounded \(t\)-intervals, with derivatives in \(t\),
\[
 \beta(t)=1-t+P_0(t)/\log2+O(\epsilon^8),\qquad
 P_0(t)=tp_1+t^2p_2/2+t^3p_3/6+O(\epsilon^8).
                                                               \tag{D26}
\]
For the first equality the pressure derivative in the \(\psi_H\) direction at \(\psi_H+tJ\) is \(-\log2+O(\epsilon^4)\). Indeed the order-two correction of \(\psi_H\) has zero fair mean, and the tilted potential perturbs the equilibrium by \(O(\epsilon^2)\). The required pressure correction is \(O(\epsilon^4)\). Analyticity gives the derivative control, and \(\|J\|_{\rm Hol}=O(\epsilon^2)\) gives the Taylor remainder.

At \(x=-\beta'(t)\) the excess \(q-x=\beta(t)+(1-t)\beta'(t)\) increases up to \(t=1\) and decreases thereafter. Its leading term times \(\log2\) is \(p_1+B\epsilon^4t(2-t)/2+O(\epsilon^6)\). Thus \(q>x\) implies bounded \(t\), by testing sufficiently large fixed negative and positive values and using monotonicity. This also excludes the two extreme ratios. In this regime \(x=1+O(\epsilon^4)\) and \(q-x=O(\epsilon^4)\). If \(M<\Lambda\), then \(1/M-1/\Lambda\le(1-x)/(M\Lambda)=O(\epsilon^4)\). This proves the uniform eighth-order error bound.

**Exactness also when \(q>x\) and \(1\le M<\Lambda\).** In this case retain the two actual crossing depths in (D22). Put \(N'=(1-\zeta)N\). Since successive free-block lengths \(n_i=2^{i^2}\) have ratios tending to infinity, along any subsequence we can pass further to one of two cases. If no \(n_i\) is comparable to \(N'\), both crossings are deep in free sites and the normalized bound divided by \(N'\) tends to \(1+q-x\). Otherwise \(N'/(\lambda_t n_i)\to y\in(0,\infty)\) for one sequence of indices. The preceding blocks are negligible at this scale, and the next free block is arbitrarily long at this scale. Then
\[
 \frac{f_k}{n_i}\to u(y)=
 \begin{cases}y&y\le1,\\1&1\le y\le\Lambda,\\y-L&y\ge\Lambda,\end{cases}
 \quad
 \frac{f_m}{n_i}\to v(y)=
 \begin{cases}y/x&y\le x,\\1&x\le y\le M,\\(y-\gamma L)/x&y\ge M.\end{cases}
\]
These follow by counting the free sites before, during and after the one prescribed long run. The lower rate from (D22) divided by \(N'\) becomes \([xv(y)+(q-x)u(y)]/y\). This is monotone or constant on each interval between its breakpoints. At \(x,1,M,\Lambda\) the values are respectively
\[
             1+q-x,\qquad q,\qquad q/M,\qquad
                       1+(q-M)/\Lambda .
\]
The limiting values at zero and infinity are \(1+q-x\). Their minimum is exactly the target. Thus a missing lower bound can occur only when \(q>x\) and \(M<1\), in which case \(a=x/(1+L)=1+O(\epsilon^4)\).

**Exclusion at and below the entropy threshold.** Suppose \(p_1\le0\). Then for \(q>x\) the parameter \(t\) is positive, since at \(t=0\) one has \(x=\chi_H/h_H\ge1\). The constants above satisfy
\[
        \frac{4T}{B}<\frac C{\log2}.
\]
Indeed \(C=K-1/14\), \(B=K^2/3-K/15+1/252\), and \(T\le K(\sum c_i2^{-i})^2=K(K/3-1/30)^2\). Substitution for \(K=2,3\) proves the strict inequality, already with \(\log2<7/10\). Choose \(\theta\) strictly between the displayed endpoints. At \(t=2+\theta\epsilon^2\), (D25)–(D26) give
\[
       (q-x)\log2=p_1+(4T-B\theta)\epsilon^6+O(\epsilon^8)<0.
\]
By monotonicity, \(q>x\) requires \(t<2+\theta\epsilon^2\).

If also \(M<1\) and \(x>a\), the two competing expressions for the target are \(q/M\) and \(1+(q-M)/\Lambda\). At fixed \(a\) the signs of their \(x\)-derivatives are respectively the signs of
\[
           -(a+\gamma)\beta(t)-\gamma a t,\qquad
                         -\beta(t)-\gamma .
\]
This follows by differentiating \(F(x)\) with derivative \(t\) and substituting \(F(x)=tx+\beta(t)\). Both expressions equal \(t-1-\gamma+O(\epsilon^4)\) since \(a=1+O(\epsilon^4)\). They are strictly negative by the choice of \(\theta\). Decreasing \(x\) slightly improves both, so this ratio cannot maximize. This eliminates the only remaining case. The argument covers the equality \(p_1=0\), where the sign cannot be inferred from the quartic pressure term alone.

## 8. Removing the Gibbs assumption on the sampled codes

The dimension conclusions admit a further generalization. Keep the **forecast maps** and geometric potentials of the fixed cosine experiment. Let the input be any stationary ergodic law \(\nu\) on binary sequences, with arbitrary dependence, possibly with forbidden words. Then (D1), (D2), (D16)–(D19), and (D21) under its geometric hypotheses all hold. For \(\lambda\)-almost every infinite history, the conditional formula (D5) and the resulting inverse when \(h\le\chi\) hold for its **conditional** input law \(\nu_p\). Equivalence of this law to the unconditional \(\nu\) is not asserted. For \(h=0\) the dimension and information statements follow from the entropy theorem and exponential cylinder shrinkage, and the stationary first sign is known from its infinite history. Assume below that \(h>0\).

There are two places in the argument where generality needs care. Distinct histories need not have comparable future distributions. Also, a set of future words selected to be accessible under both histories may have small mass. We give the changes to the proof separately.

**Conditional dimensions.** Work under the joint law \(\lambda(dp)\nu_p(dz)\). The first-sign log cost \(-\log q_{z_0}(p)\) is integrable with mean \(h\) even if some branch probabilities vanish, since its conditional mean is bounded by \(\log2\). Thus (D5)–(D7) and their state-ball argument hold under \(\nu_p\) for almost every \(p\), with the same constants \(b,d,f\) for this stationary sample. Use the marked planar state \((z_0,P_2 V(z))\), a disjoint union of two planar pieces, so all comparisons within a newest-symbol class remain bi-Lipschitz. Denote its law given \(p\) by \(\mu^p\). In particular it has dimension \(d+f\) under this conditional law. At this step no conclusion about the unconditional state law is needed.

Suppose again \(f>0,\ d<1\). Use \(\gamma=(1-d)/2\). The spreading test of §4.1 follows directly from (D5) on restricting a fiber of \(\nu_p\) to its sampled newest sign, with no comparison to a common input law. This restriction leaves all the relevant ratios unchanged for starts \(j\ge1\). At this stage the test is on centered balls and independent of \(q\) and the translation. Fix \(\ell_0,\ell_1\) with the same error bounds as in §4.1. If \(d>0\), fix \(\delta\) from Wu's theorem and \(\eta\) as in (D11). For \(d=0\) take \(0<\eta<f/10\) instead.

Choose a positive joint-measure set \(\mathcal E\) of \((p,z)\) with the following uniform properties, fixing a single value of \(z_0\) on this set.

* The tests (D12) for \(P=G_p\), now with \(P_*\mu^p\), and (D13) for the corresponding fiber of \(\mu^p\), hold at all sufficiently small radii. The latter can also be imposed on the fiber restricted to the selected sign. The dyadic cell containing the marked planar state has \(\mu^p\)-mass at least \(r_0^{d+f+\eta}\) at all sufficiently fine dyadic scales \(r_0\). This last property follows from the neighbor test of (D14) applied inside each history and Borel–Cantelli.
* The centered-ball spreading test (D10) holds at the stated frequency for every sufficiently large \(n\), via its common symbolic sufficient test.
* Uniformly on \(\mathcal E\), for integer \(m\to\infty\),
  \[
    \frac{\lambda[p|_{2m}]}{\lambda[p|_m]}\le e^{-hm/2},\qquad
    \nu_p[Z_j]\le e^{o(j)}\nu[Z_j]\quad (j\to\infty).
                                                               \tag{D26a}
  \]
  The first follows from the entropy theorem for the reversed histories. For the second both word masses have log rates \(-h\), the conditional one by the product of the \(q_i\) and ergodicity, the other by the entropy theorem. Uniformity on a positive-measure set follows by Egorov's theorem in all these tests.

The good set may be taken compact by inner regularity after choosing measurable versions. This also makes its finite-word shadows measurable.

**Matching two histories at a controlled distance.** For each large \(m\) put \(J=K m\) with \(K\) a sufficiently large fixed integer. Draw \(p,q\) by first choosing their common \(m\)-cylinder according to \(\lambda\), then independently within that cylinder according to \(\lambda\) conditioned on it. For each length-\(J\) word \(w\) write
\[
        g_p(w)=\nu_p\{z:(p,z)\in\mathcal E,\ Z_J=w\}.
\]
We claim there are \(p,q\) with common length between \(m\) and \(2m-1\) such that
\[
                  \sum_w g_p(w){\bf1}_{g_q(w)>0}\ge e^{-o(m)}.
                                                               \tag{D27}
\]
In fact within an \(m\)-cylinder let \(\bar g(w)\) be the mean of \(g_p(w)\). By (D26a), the conditional probability that \(g_q(w)>0\) is at least \(e^{-o(m)}\bar g(w)/\nu[w]\) for words of positive mass. The expected left side is therefore at least
\[
           e^{-o(m)}\sum_w\frac{\bar g(w)^2}{\nu[w]}
                     \ \ge\ e^{-o(m)}\left(\sum_w\bar g(w)\right)^2.
\]
Averaging the common cylinder and using Jensen leaves at least \(e^{-o(m)}\Pr(\mathcal E)^2\). If the conditional sum for \(p\) is nonzero, (D26a) makes the probability of \(q\) agreeing for \(2m\) symbols at most \(e^{-hm/2}\). Subtract this exponentially small contribution to obtain (D27). The histories can be taken in any prespecified full marginal measure set.

By the projective comparison (12) and its proof in [the chart calculation](interior.md), for any such pair the \(n\) with \(r_0=2^{-n}\le|t|<2r_0\) satisfies \(c m\le n\le C m\) at large \(m\). Choose \(K\) in advance so that equal length-\(J\) futures have \(Q=G_q\) values within \(r_0^2\), by uniform exponential contraction. Let \(E\) consist of the sampled states for \(p\) counted in (D27), a set of \(\mu^p\)-mass at least \(e^{-o(n)}\). Each is good for \(P\) and within \(r_0^2\) in its \(Q\)-value of a good state for history \(q\). In particular the packing upper count for \(Q\) in §4.3 still holds using \(Q_*\mu^q\): cover the good \(q\) values in the enlarged \(O(r_0)\) interval by intervals of length \(r_0^2\), then enlarge by \(r_0^2\) on either side. This costs only a constant factor. The proof never needs a lower \(Q\)-mass bound with respect to \(\mu^p\).

Discard cells in which \(E\) has less than \(\mu^p(E)/2\) times the cell mass. The remainder \(E'\subset E\) has mass at least \(\mu^p(E)/2\), and at each retained point (D14) holds with the factor \(1/2\) replaced by \(e^{-o(n)}\). Disintegrating over \(P\), choose \(y\) whose conditional mass of \(E'\) is at least \(\mu^p(E')/2\). Let \(\omega\) be that conditional measure further conditioned on the fixed newest symbol. Then \(\omega(E')\ge e^{-o(n)}\). Since a sample in \(E'\) is good for (D13) also under this restriction, its \(Q\)-values require at least \(e^{-o(n)}r_0^{-f+\eta}\) intervals of mesh \(r_0^2\). Indeed \(Q=y+tD_{p,q}\) on the fiber, and by (D4) each such interval has preimage of diameter \(O(r_0)\). All these values lie within \(O(r_0)\) of \(y\). The preceding \(Q\) upper count excludes \(d=0\).

**Spreading after the restriction.** For \(d>0\) we still need the half-mass condition of (D8), even though \(\omega(E')\) can be small. Normalize \(\omega|_{E'}\) to \(\widetilde\omega\). For the coordinate \(\alpha(v)=u+D_{p,q}(v)/L\) choose \(u\) by the translated boundary test of §4.1, measured now under \(\widetilde\omega\). Let \(\eta_n,\widetilde\eta_n\) be the rounded distributions under \(\omega,\widetilde\omega\), respectively. The relative entropy satisfies
\[
        D(\widetilde\eta_n\Vert\eta_n)
                 \le\log(1/\omega(E'))=o(n)
\]
by the restriction bound on their likelihood ratio. At all but \(1/16\) of the restricted mass, the symbolic test and the translation test give
\[
            \eta_n(\mathcal D_{k+\ell}(a))
                     \le\tfrac14\eta_n(\mathcal D_k(a))
\]
for all but at most \(\gamma n/8+O(\ell)\) indices \(k\) through \(n-\ell\).

For each \(k\) the \(\widetilde\eta_n\)-mean relative entropy between the two conditional descendant distributions from depth \(k\) to \(k+\ell\) equals the increment of relative entropy between those two levels. The sum over \(k\le n-\ell\) is at most \(\ell D(\widetilde\eta_n\Vert\eta_n)=o(n)\), since each one-level increment is counted at most \(\ell\) times. Where the preceding quarter bound holds but its half bound fails under \(\widetilde\eta_n\), the conditional descendant vectors differ by at least \(1/4\) in total variation. Pinsker's inequality gives an entropy cost at least \(1/8\) in nats at that parent. Thus for all but \(o(1)\) of the restricted mass at most \(\gamma n/8\) further indices fail. This proves (D8) on a set of rounded positions with \(\widetilde\eta_n\)-mass at least \(1/2\).

Use \(\widetilde\eta_n\) in (D9), and take a representative from \(E'\) for each selected position. The proof of (D15) uses only (D12)–(D14) and the projection counts. The extra factor \(e^{-o(n)}\) in (D14) is absorbed by the slack from \(4\eta\) to \(6\eta\), and the \(Q\) upper count has already been justified. Thus the same contradiction proves (D16) without any regularity assumption on the ergodic input.

Finally the trial proof of (D17) uses continuous approximation under the joint law, ergodicity, the ordinary entropy theorem and uniform chart contraction, all still available. Hence (D1), (D18)–(D19) and the companion-coordinate formula follow for unconditional \(\nu\). To obtain unconditional (D2), apply (D18) to the original forecast with \(k=\lfloor(1-\zeta)N/\chi_2\rfloor\) on each newest-sign cylinder. By (D3) a state ball of radius \(e^{-N}\) forces this much agreement at typical inputs, and the scalar differs by \(O(e^{-N})\). This gives lower local dimension \(d+b/\chi_2\). The typical rectangle upper bound uses only ergodicity and entropy. As before the initial two pieces can be mixed in the plane and the higher prediction vectors are sandwiched between the state and the two-sign prediction. This avoids any appeal to equivalence of conditional and unconditional future laws.

## 9. Every individual forecast value, and a surviving ambiguity

Call \(z\) generic for \(\nu\) if its empirical frequencies of all finite words converge to their \(\nu\)-probabilities. Write \(\mathcal G_\nu\) for this set. For every fixed cosine parameter above, every stationary ergodic \(\nu\), **every** chart \(p\) and **every** value \(y\),
\[
 \begin{split}
 \dim_P\{z\in\mathcal G_\nu:T_p(z)=y\}
                           &\le (h-\chi)_+,\\
 \dim_P\{V(z):z\in\mathcal G_\nu,\ T_p(z)=y\}
                           &\le (h-\chi)_+/\chi_2 .
 \end{split}                                                    \tag{D28}
\]
The first packing dimension uses first-disagreement distance \(e^{-|z\wedge z'|}\). For almost every stationary \(p\) and \((T_p)_*\nu_p\)-almost every \(y\), both bounds are attained also in Hausdorff dimension.

To prove the upper bounds, apply the **trial** predictor of §5 using the exact value \(y\). Its probability vector on length-\(n\) words is defined without sampling \(z\). For every generic \(z\) in that fiber, the log loss per sign has limsup at most \(b+\eta\). Indeed the two-sided stationary log-loss observable is continuous, hence uniformly approximable by finite digit windows. Any two-sided extension of a one-sided generic input has the correct forward empirical averages of all such windows. The discrepancy between the trial history and the extended one again tends uniformly to zero. Therefore every such \(z\) belongs to one of countably many pieces where for all \(n\) above a fixed threshold its length-\(n\) prefix is assigned probability at least \(\exp(-n(b+2\eta))\). There are at most \(\exp(n(b+2\eta))\) such prefixes at each depth. This bounds the upper box dimension of each piece. On also exhausting by the uniform eventual estimates \(S_n\xi(z)\le -n(\chi_2-\eta)\), (D3) gives state diameter \(O_\epsilon(\exp(-n(\chi_2-\eta)))\) per occupied prefix on that fiber. Countable stability of packing dimension and then \(\eta\downarrow0\) prove (D28). For the matching typical lower bounds, generic inputs have conditional probability one almost everywhere by disintegration, and (D5)–(D6) give the requisite conditional local dimensions.

At \(h=\chi\) this excludes even a positive-packing-dimension set of generic competitors at a single exceptional output. It leaves the possibility of more than one competitor. There is a natural illustration of why dimension and zero-rate conclusions alone cannot settle such a question. For the actual cosine sign law and a generic critical strength take the **absolute forecast bias**
\[
                               Y_0=|2\pi(z)-1|,
\]
which forgets the names of the two signs. Its law is still singular of dimension one by the two affine pieces. Exact inversion of \(\pi\) from [the critical theorem](critical.md) and the sign symmetry imply that the conditional history for \(Y_0\) consists almost surely of two opposite codes of equal weight. The midpoint has zero mass. Every nonempty prefix has conditional entropy \(\log2\), while its entropy rate is zero. This is a loss in an explicitly coarser observation. It is not a counterexample to decoding from the signed scalar forecast.

What remains open here is inversion of the original signed scalar at every individual critical strength, the corresponding all-strength finite-precision fluctuations, and above threshold the regularity of the scalar law beyond its dimension. The dimension results themselves require neither parameter averaging nor a continuum limit.

## 10. Dimension preservation on *every subset* of generic histories

The same trial argument has a deterministic geometric consequence stronger than (D28). In this section use either Hausdorff or packing dimension on both sides of each comparison, and measure a symbolic subset \(E\subset\mathcal G_\nu\) in the metric \(\exp(-|z\wedge z'|)\). Put \(s=\dim E\) and \(b=(h-\chi)_+\). For every initial chart \(p\) one has
\[
       \frac{s-b}{\chi}\ \le\ \dim T_p(E)
                             \ \le\ \min(1,s/\chi).
                                                               \tag{D29}
\]
Consequently whenever \(h\le\chi\),
\[
     \boxed{\displaystyle
      \dim T_p(E)=\dim V(E)=\dim\Pi_2(E)=\frac{\dim E}{\chi}
                  \quad\text{for every }E\subset\mathcal G_\nu .}
                                                               \tag{D30}
\]
Here \(\Pi_2\) is the probability vector for two future signs. The same equality holds for every longer finite forecast vector. It concerns arbitrary subsets, including those with zero sampling probability. Genericity is essential to the proof. At criticality the signed scalar can thus preserve every such dimension while its measurable inverse, when available, has no positive-measure Hölder restriction by [the sharp modulus test](critical.md).

**Proof.** Fix \(\eta>0\) and a continuous trial predictor with stationary log loss below \(b+\eta\) as in §5. Exhaust the generic set by pieces on which for all sufficiently large \(n\), with a common starting depth on each piece, the true trial probability is at least \(e^{-n(b+2\eta)}\) and the chart cylinder width is between \(e^{-n(\chi+\eta)}\) and \(e^{-n(\chi-\eta)}\). The latter estimates follow from continuity of \(\phi\), empirical convergence and bounded distortion, and the former from §9. The width upper estimate gives the upper bound in (D29) by the usual Hölder comparison on these pieces.

Consider any target interval of length \(e^{-n(\chi+2\eta)}\), and use its center in the trial probabilities for the first \(n\) signs. At every candidate code in the specified piece the affine rescaling of this center through any partial prefix differs from the true updated coordinate by at most \(e^{-\eta n}\), since the prefix widths decrease. Thus the trial vector computed with this **one center** assigns at least \(e^{-n(b+3\eta)}\) to each occupied word for large \(n\), by uniform continuity of the log predictor. There can be at most \(e^{n(b+3\eta)}\) such words. This estimate holds for every interval, with no dependence on its center or on the choice of input subset in that piece.

Pulling back interval covers now gives
\[
     \dim E\le b+3\eta+(\chi+2\eta)\dim T_p(E)
\]
on each piece. For Hausdorff dimension one rounds each interval length up to the next displayed scale, at bounded cost, and uses cylinders of symbolic diameter \(e^{-n}\). For packing dimension apply the same estimate to upper box counts and pull back countable covers realizing the modified upper box definition. Countable stability and \(\eta\downarrow0\) prove (D29). The state and prediction vectors have the same upper width exponent by the thin-cylinder estimate, and each projects Lipschitzly to the original scalar. Hence (D30) follows from (D29) for the empty chart and the arbitrary chart separately.

Both ends of the nontrivial comparison have natural witnesses. The generic set itself has dimension \(h\) in this symbolic metric by the entropy theorem and the finite-word frequency upper bound. For the latter, fix a block length \(k\) and use the uniform law on all length-\(n\) words passing the empirical \(k\)-block frequency test at a fixed tolerance. Entropy subadditivity on disjoint \(k\)-blocks, averaged over offsets and followed by concavity, bounds its log cardinality by \(n/k\) times the entropy of the averaged block frequencies plus \(O(k\log2)\). Exhaust by eventual tests, decrease the tolerance and let \(k\to\infty\). Thus (D1) attains the lower bound for that set. Above threshold, the generic portions of typical stationary chart fibers in (D28) have dimension \(b\) and image dimension zero, realizing the full additive loss in (D29).
