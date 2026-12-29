# A realization on the Euclidean lattice in one additional dimension

27 December 2026. This note gives the existence direction. The complementary lower bound for tori with a visible character basis is Theorem C6 of the 26 December notes. The construction below uses the distinction between multiplication and multiplication followed by a positive step. It replaces the vertically disjoint frequency columns of C5 and TA by merging paths, sharing one extra dimension across all frequency coordinates.

## 1. Statement and scope

**Theorem GM.** Let \(d\ge1\), \(n\ge d+1\) and \(a>0\). Let \(X\) be a flat \(d\)-torus with arbitrary positive definite cometric, or its quotient by a specified finite group of freely acting affine isometries. Give \(X\) normalized volume. Fix any finite Laplace cutoff \(\Lambda\ge0\) and any \(0<\tau_0\le\tau_1<\infty\). There exist strictly positive probability masses on **all of** \(a\mathbb Z^n\), a unital real isometry
\[
                 U:L^2(X)\longrightarrow\ell^2(w),
\]
and commuting reversible, positive semidefinite stochastic operators \(P_\tau\), for \(\tau_0\le\tau\le\tau_1\), with the following properties.

* The common support contains every lattice nearest-neighbor edge and every loop, and all jumps have Euclidean length at most \(C a\) for a finite \(C\). In particular the support graph is connected, has bounded degree and has uniform ball growth of order \(n\).
* With \(K_\tau=e^{-\tau\Delta_X}\), the equalities
\[
      P_\tau U=UK_\tau,\qquad
      P_\tau M_{Uf}U=UK_\tau M_f                         \tag{1}
\]
hold for every \(f\) in the cutoff. Each such \(Uf\) is bounded. The **entire** spectral space at multipliers at least \(e^{-\tau\Lambda}\) is the image under \(U\) of that cutoff, simultaneously for every smaller cutoff as well.
* Every stationary word at strictly positive integer gaps agrees exactly. The successive steps may even have different times in the specified interval. Each transition has infinite nullity and is noncompact. One can require the entire observed tuple to take only finitely many distinct values, as shown in §10.

The second identity is an identity after a positive propagation. For a torus with a nonconstant observed character, the static fourth absolute moment of that character will be strictly larger on the lattice. There is no equivalence of full instantaneous laws. The chain is spatially inhomogeneous. The bound \(C\) may depend on the chosen dimensions, geometry, cutoff and time interval. No limit in \(a\), jump radius or observation step is used. The statement for a single time uses \(\tau_0=\tau_1\). Commutation of the family does not impose the semigroup law on the unobserved sector.

**Sharp consequence for tori.** When the band on the torus contains the real and imaginary parts of a character basis, the possible integer Euclidean dimensions of a uniformly separated, bounded-jump realization for these positive-gap observations are precisely \(n\ge d+1\). For the lower direction C6 rules out even a uniform order-\(d\) polynomial ball upper bound. A separated subset of \(\mathbb R^n\) with separation \(a\) and jumps bounded by \(J\) has \(k\)-balls of size at most \((1+2kJ/a)^n\). The existence direction of GM gives more than such a subset. In particular the square four-torus needs and admits five Euclidean lattice dimensions for its first phases. No lower bound for an arbitrary quotient band follows from this corollary.

We work first over the torus, writing \(G\) for the finite group, possibly trivial. In coordinates \(\theta\in(\mathbb R/2\pi\mathbb Z)^d\), let \(\chi_v=e^{iv\cdot\theta}\), \(v\in\mathbb Z^d\). Complexifications are used, preserving conjugation throughout. Quotient operators and the lattice placement are treated at the end.

## 2. Spatial clusters with bounded congestion

Set \(\mathcal U=\mathbb N_0^d\). A type \(u\in\mathcal U\) has level \(j=|u|_1\). The zero type consists of heads indexed by leaves \(x\in\mathbb Z^n\). For each type define an anchor \(F_u(x)\in\mathbb Z^n\). Leaves having the same anchor at that type form one cluster, denoted \((u,z)\) with \(z=F_u(x)\). Clusters of different types always remain distinct.

For \(k\ge0\), let
\[
     s=2^k,\qquad t_k=2(s-1),\qquad
     c_k(l)=2s\lfloor l/s\rfloor+s\quad(l\in\mathbb Z).
\]
Choose \(k\) by \(t_k\le j<t_{k+1}\) and write \(q=j-t_k\), \(0\le q<2s\). The vector of current dyadic centers has coordinates \(c_k(x_i)\), and each displacement from \(c_k(x_i)\) to \(c_{k+1}(x_i)\) is either \(s\) or \(-s\). Write \(\sigma_i\) for its sign. In the first \(d+1\) coordinates put
\[
 \begin{split}
    F_u(x)_1 &=c_k(x_1)+\sigma_1\min(q,s),\\
    F_u(x)_2 &=c_k(x_2)+\sigma_2\max(0,q-s),\\
    F_u(x)_{i+2} &=c_k(x_{i+2})+\sigma_{i+2}\min(q,s)+u_i
                                                  \quad(1\le i<d).
 \end{split}                                                     \tag{2}
\]
Every extra coordinate \(i>d+1\) stays at \(2x_i+1\). In particular \(F_0(x)=2x+\mathbf1\). In the first two coordinates this is a path from each dyadic square center horizontally and then vertically to the next coarser square center. All children reach the parent at the same clock. The other coordinates encode the location on a level of types.

**Lemma GM1.** The anchors satisfy
\[
 \begin{split}
 \|F_u(x)-F_v(x)\|_\infty
       &\le\big||u|_1-|v|_1\big|+\|u-v\|_\infty,\\
 \sup_{z\in\mathbb Z^n}
        \#\{u:z\in F_u(\mathbb Z^n)\}&\le 2^d .
 \end{split}                                                       \tag{3}
\]

**Proof.** Before adding the shifts \(u_i\), each coordinate changes by at most one per clock step, including at \(t_{k+1}\), since the completed displacements are precisely the new centers. This proves the first bound.

In the first half \(0\le q<s\) of a stage, the second coordinate is \(s\) times an odd integer. Its 2-adic valuation determines \(k\). The first coordinate, modulo \(4s\), is \(s+q\) or \(3s-q\), which determines \(q\). In the second half \(s\le q<2s\) the first coordinate is \(2s\) times an odd integer, determining \(k\), and the second coordinate modulo \(4s\) is \(s+(q-s)\) or \(3s-(q-s)\), determining \(q\). Coordinates that equal zero cannot be the identifying odd multiple. Thus at most two levels are possible. At a fixed level the unshifted value in each coordinate \(i+2\), \(1\le i<d\), has at most two residues modulo \(4s\). Since \(0\le u_i\le j<4s\), the given anchor yields at most two choices of \(u_i\). The last coordinate of the type is determined by the level. This gives \(2\cdot 2^{d-1}\). \(\square\)

All spatial estimates in the proof refer to these integer anchors until the final placement.

## 3. A leaf law and a local coupling to the heads

Choose \(0<b<1\) so small that \(2nb<1/128\). Give the leaves the law \(\mu(x)=c_b b^{|x|_1}\), with \(c_b=((1-b)/(1+b))^n\). Write \(\mu_u=(F_u)_*\mu\), choose \(0<r<1\) sufficiently small as specified below, and set
\[
            p_u=(1-r)^d r^{|u|_1},\qquad
            \pi(u,z)=p_u\mu_u(z),\qquad p_*=p_0=(1-r)^d .
\]
Every cluster has positive mass and the total is one. Write \(\nu\) for the conditional law of the nonhead clusters. Its type probabilities are \(q_u=p_u/(1-p_*)\), \(u\ne0\).

Two types \(u,v\) can be coupled by the law of \((F_u(x),F_v(x))\) for \(x\sim\mu\). This costs bounded displacement for nearby types by (3). We also need a **single local coupling** \(\Gamma\) between \(\mu\) on heads and \(\nu\) on *all* nonheads, regardless of level.

**Lemma GM2.** For all sufficiently small \(r>0\) there is such a coupling supported on \((x,(u,z))\) with \(\|2x+\mathbf1-z\|_\infty\le4\).

**Proof.** First assign each nonhead \((u,z)\) to its nearest selected head \(y=h(z)=\lfloor(z-\mathbf1)/2\rfloor\), with the floor coordinatewise. Its anchor differs by at most one from \(2y+\mathbf1\). For \(z=F_u(x)\), (3) gives \(\|y-x\|_\infty\le j+1\). Reserve the types \(u=e_1,\ldots,e_d\) for a correction. Their total conditional weight is \(q^{(1)}=d(1-r)^d r/(1-(1-r)^d)\), tending to one as \(r\downarrow0\).

For each \(u\) of level \(j\ge2\) and each leaf \(x\), send mass \(q_u\mu(x)\) along a shortest coordinate path from \(x\) to \(h(F_u(x))\) in the leaf lattice. Use a fixed order of coordinates, so the path is simple and lies in the coordinate rectangle between its endpoints. Let \(J(y,y')\) be the total directed flow on adjacent leaves. Its outgoing mass at \(y\) is at most \(\mu(y)\) times
\[
        \sum_{j\ge2}
        {j+d-1\choose d-1}
        \frac{(1-r)^d r^j}{1-(1-r)^d}
          (2j+3)^n b^{-n(j+1)} .                                  \tag{4}
\]
Indeed each path through \(y\) starts within sup-distance \(j+1\), and a fixed start contributes at most once per type. The series is \(O(r)\) as \(r\downarrow0\) with \(b,d,n\) fixed, by the geometric factor times a fixed polynomial. Choose \(r\) so that (4) is below \(q^{(1)}\).

Leave the provisional assignment of levels \(j\ge2\) unchanged. For the reserved level-one sites use the original leaf variable \(x\) before merging: send the total \(q^{(1)}\mu(x)\) to adjacent heads \(y\) in amounts \(J(y,x)\), retaining the remainder at \(x\). This requires the **incoming** flow at \(x\) to be at most \(q^{(1)}\mu(x)\). The same bound (4) holds for incoming flow since each simple path has at most one entering edge at \(x\). Split these proportions equally among the \(d\) types, whose conditional masses coincide. Then push to the actual nonhead clusters \((e_i,F_{e_i}(x))\). Each reserved pair has displacement at most \(2+2=4\) by (3). The excess of the provisional high-level head marginal over \((1-q^{(1)})\mu\) is incoming minus outgoing flow. The correction at level one contributes its negative, proving the desired marginal. All flows are nonnegative and absolutely summable by (4). \(\square\)

The smallness requirement on \(r\) is a finite parameter choice, used also in the next section. No change of lattice spacing is involved.

## 4. One local mean motion and its spectral gap

For a pair of types \(u,v\), let \(T_{uv}\) take a function on type \(v\) to its conditional expectation at type \(u\) under the common-leaf coupling. Thus \(T_{uu}=I\), and \(T_{vu}=T_{uv}^*\) between the respective probability spaces. In the same way \(\Gamma\) gives operators \(T_{0*},T_{*0}\) between the head and nonhead probability spaces. In particular \(T_{0*}\) has inputs on the nonheads. Each conditional expectation preserves constants and is a contraction.

We record an averaging operation used several times below. Given two probability spaces with a coupling, and weights \(p,q>0\) for the two spaces, the matrix
\[
          E=\frac1{p+q}
             \begin{pmatrix}
                   pI&qT_{12}\\
                   pT_{21}&qI
             \end{pmatrix}                                         \tag{5}
\]
is reversible, positive semidefinite and stochastic on the weighted union. Its quadratic form is the integral of \(|p f(x)+q g(y)|^2/(p+q)\) against the coupling. Jensen's inequality gives contractivity. It need not be a projection.

Let \(E_*\) be (5) for the head and nonhead classes with weights \(p_*,1-p_*\). For all unordered pairs of distinct types at sup-distance one use (5) with masses \(p_u,p_v\). Sum the resulting matrices on their respective pairs with coefficient \(1/\Delta\), \(\Delta=3^d-1\), adding diagonal holding \(1-\deg(u)/\Delta\) on each type, to give \(E_{\rm near}\). It is positive semidefinite, reversible and stochastic. For nearest-neighbor pairs of heads form \(E_{\rm grid}\) by the same rule with scalar point masses, degree \(2n\), and identity on nonheads. These motions have bounded anchor displacement by (3) and Lemma GM2.

To produce a strict gap, root a spanning tree at the head \(x=0\). Each other head chooses a nearest-neighbor parent of one less leaf one-norm. Each nonhead \(y=(u,z)\) chooses a type \(v=u-e_i\) with \(u_i>0\), for example the least such \(i\). Among the type-\(v\) clusters coupled to \(y\) by the common leaf, choose one parent with largest \(\mu_v\) mass. Their anchors are within sup-distance two. There are at most \(5^n\) such parents and their \(\mu_v\) masses sum to at least \(\mu_u(z)\). Therefore the child-to-parent \(\pi\)-mass ratio is at most \(5^n r\). A cluster can have at most \(d\,5^n\) nonhead children, by the number of possible successor types and anchors. Each head has at most \(2n\) head children of ratio \(b\). Decrease \(r>0\) if needed to ensure
\[
                    2nb+d\,25^n r<1/64 .                           \tag{6}
\]

Let \(D_0\) move to the parent with probability \(p=2/5\) off the root, to each child with probability \(p\) times the child-to-parent mass ratio, and otherwise hold. At the root omit the parent move. By (6) the holding is positive. If \(Vf(y)\) is the value at the parent off the root and zero at the root, then \(\|V\|\le1/8\). For \(\Pi_o\) the coordinate projection at the root,
\[
                D_0=I-p(I-V)^*(I-V)+p\Pi_o .
\]
This follows by expansion since \(V^*V\) is the sum of child mass ratios at each cluster. Hence \(D_0\ge(1-p(9/8)^2)I>0\) in quadratic forms. Any function vanishing at the root has Rayleigh quotient at most \(1-p(7/8)^2\). If an orthogonal-to-constant vector exceeded this bound, its span with the constant would give the same strict inequality on a nonzero vector vanishing at the root, a contradiction. Thus this bound holds on the mean-zero space.

Set
\[
             D=\tfrac12 I+\tfrac18(D_0+E_*+E_{\rm near}+E_{\rm grid}),
       \qquad \theta=1-\tfrac18 p(7/8)^2 <1 .                      \tag{7}
\]
This positive semidefinite reversible stochastic motion has norm at most \(\theta\) off constants. Write \(\beta=e^{-\tau_1\Lambda}\) and choose \(N\ge 3+6n\) with \(\theta^N<\beta\), putting \(B=D^N\). The lower bound on \(N\) will be used for the full lattice placement. The entrywise bound \(B\ge2^{1-N}D\) follows by holding for \(N-1\) steps. Consequently one finite \(C_0\ge1\) bounds each of the following matrices **entrywise** by \(C_0 B\), extended by zero outside its indicated block:

1. \(I\), and every \(T_{uv}\) between types of sup-distance at most one;
2. \(T_{0*}\) and \(T_{*0}\), between the head and nonhead classes.

For the first assertion the ratios \(p_u/p_v\) on these pairs are between \(r^d\) and \(r^{-d}\). For the second both class weights in (5) are positive. The same \(B\) and \(C_0\) will be used at every frequency.

## 5. Frequency coordinates and the order of choices

Write \(g\theta=M_g\theta+t_g\) for the torus action, \(M_g\in{\rm GL}(d,\mathbb Z)\). The positive definite cometric \(A\) satisfies \(M_g A M_g^\top=A\). Write
\[
        b_v(\tau)=e^{-\tau v^\top A v},\qquad
        \lambda(v)=\max_{g\in G}\|M_g^\top v\|_\infty .
\]
The norm \(\lambda\) is invariant under the frequency action and sign change. The Haar density \(k_\tau(\theta)=\sum_v b_v(\tau)\chi_v(\theta)\) is strictly positive. Indeed the periodized centered Gaussian of covariance \(2\tau A\), expressed as a density against Haar probability, has exactly these Fourier coefficients by Gaussian integration. The series converges uniformly on the time interval by \(b_v(\tau)\le b_v(\tau_0)\) and positive definiteness. Let \(c_*>0\) be its common minimum over the torus and the interval.

We need invariant coordinates of dimension \(d\) with controlled local multiplicity. Sort the \(d|G|\) numbers \(|(M_g^\top v)_i|\) in decreasing order to form \(s(v)\). There is a fixed real \(d\times d|G|\) matrix \(Q\) with entries between 1 and 2 such that \(\varphi(v)=Q s(v)\) is piecewise linear with **invertible** linear formulas. Indeed each formula for \(s\) is a row permutation with sign changes applied to the stack of the \(M_g^\top\), hence is a full-column-rank matrix \(H'\). For each of these finitely many matrices, \(\det(QH')\) is a nonzero polynomial in the entries of \(Q\), as seen by a left inverse. Their product is a nonzero polynomial and cannot vanish throughout the open box \((1,2)^{d^2|G|}\). This also deals with ties by choosing any sorting formula at a tie. Put \(A_*=2d|G|\). Then
\[
       \lambda(v)\le\varphi_i(v)\le A_*\lambda(v),\qquad
       \|\varphi(v)-\varphi(w)\|_\infty\le A_*\lambda(v-w).          \tag{8}
\]
Here each order statistic changes by at most the largest entrywise change. The function \(\varphi\) is invariant under \(G\) and sign change. For every fixed finite width \(W\), the inverse image of every cube of side \(W\) contains a uniformly bounded number of lattice frequencies. This follows by applying each of the finitely many inverse linear maps and counting lattice points in a bounded-diameter set. For a torus with trivial group one could simply use \(\varphi_i(v)=|v_i|\), with a lower bound for the maximum coordinate in place of the individual lower bounds.

The following choices ensure that arbitrarily small but positive prescribed heat times are admissible. Set
\[
     C=C_0\max\{1,r^{-d/2},\sqrt{p_* /(1-p_*)},
                                      \sqrt{(1-p_*)/p_*}\}.
\]
Choose \(L\ge1\) so that every frequency with \(b_v(\tau_0)\ge\beta\) lies in \(\lambda(v)\le L\). Use
\[
       \mathcal L=\{v:0<\lambda(v)\le L\},\qquad m_*=|\mathcal L|.
\]
Enlarge \(L\) if needed so that \(\mathcal L\ne\varnothing\). Choose an integer \(H\ge2L\) and \(0<\epsilon\le1/8\) with
\[
  (1+4C)\sum_{\lambda(v)>H} b_v(\tau_0)<c_*/4,\qquad
       9\epsilon\sum_v b_v(\tau_0)<c_*/4 .                        \tag{9}
\]
Define
\[
   c=\frac{(1+\epsilon^2)^{3/2}-1}{2\epsilon^2},\qquad
   \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}}>0 .
\]
The mean value theorem gives \(3/4\le c<0.8\). All remaining choices affect the number of conditional outcomes or the profile widths, and do not affect \(B,C\).

## 6. Overlapping profiles and local coefficient operators

Let \(e_u\) denote the unit vector at type \(u\) in unweighted \(\ell^2(\mathcal U)\). Set
\[
  w^0=(\sqrt{p_u})_{u\in\mathcal U},\quad
  f_*=\frac{w^0-\sqrt{p_*}e_0}{\sqrt{1-p_*}},\quad
  \gamma=\arccos\sqrt{p_*}.
\]
For \(t\ge0\), let \(\xi(t)\) be the unit vector on nonnegative integers
\[
       \xi(t)=\cos(\tfrac\pi2(t-l))e_l
                 +\sin(\tfrac\pi2(t-l))e_{l+1},
                 \qquad l=\lfloor t\rfloor .
\]
It is continuous and Lipschitz with constant \(\pi/2\), by the same bound on each interval. Choose a large positive integer \(T\), to be fixed below, and put
\[
              h=H+L,\quad h'=h+T,\quad J=A_*(h'+L).
\]
Define the nonnegative unit profiles \(w(v)\) by
\[
 \begin{array}{ll}
 \lambda(v)\le h: & w(v)=w^0,\\
 h<\lambda(v)<h': &
 w(v)=\cos\alpha\, e_0+\sin\alpha\,f_*,
            \quad\alpha=\gamma (h'-\lambda(v))/T,\\
 \lambda(v)\ge h':&
 w(v)=\displaystyle\bigotimes_{i=1}^d
                   \xi\!\left((\varphi_i(v)-J)_+/T\right).
 \end{array}                                                       \tag{10}
\]
The last expression equals \(e_0\) throughout \(h'\le\lambda(v)\le h'+L\) by (8). Thus if \(\lambda(m-v)\le L\), the two profiles are both in the first rotation, including its constant endpoints, or both in the tensor expression. In the first case their norm difference is at most \(\gamma L/T\). In the second case it is at most \(d\pi A_*L/(2T)\) by telescoping. Since the profiles are unit vectors, choose \(T\) sufficiently large that for every such pair
\[
       1\le\omega_{mv}:=\langle w(m),w(v)\rangle^{-1}
                      \le 1+\kappa/(2m_*).                         \tag{11}
\]
In particular no inner product used here vanishes. The profiles are \(G\)-invariant and even. At every type the set of active frequencies, those with \(w_u(v)>0\), has cardinality bounded by a single finite \(K_*\). The first rotation involves a bounded frequency set. In the tensor part, for any active \(u\), each coordinate \(\varphi_i(v)\) lies in an interval of length at most \(J+2T\), since for \(u_i=0\) it lies below \(J+T\), and for \(u_i>0\) the argument of \(\xi\) is within one of \(u_i\). Use the bounded multiplicity following (8). This bound is uniform even on types of arbitrarily high level.

Write \(a_v(u,z)=w_u(v)/\sqrt{p_u}\), a normalized real function of the cluster, zero on inactive types. This amplitude notation is distinct from the lattice spacing \(a\). In particular \(a_0=1\). We now construct self-adjoint positive semidefinite contractions \(W_v\) in \(L^2(\pi)\), zero outside the active clusters at both ends, with nonnegative entries satisfying
\[
 \begin{split}
       &W_0=B,\qquad W_v\le C B\quad\hbox{entrywise},\\
       &W_m a_v=\langle w(m),w(v)\rangle\, a_m
                                    \qquad(\lambda(m-v)\le L).
 \end{split}                                                       \tag{12}
\]
In particular \(W_v a_v=a_v\).

* For \(\lambda(m)\le H\), set \(W_m=B\). The input \(a_v\) in (12) is then one, as is \(a_m\).
* For \(H<\lambda(m)<h'\), aggregate the head and nonhead classes. Write \(w(m)=s_1 e_0+s_2 f_*\) and let \((r_1,r_2)=(p_*,1-p_*)\). On this pair of classes define
\[
               (W_m f)_i=\sum_{j=1}^2
                   s_i s_j \sqrt{r_j/r_i}\, T_{ij} f_j ,           \tag{13}
\]
  with the coupling \(\Gamma\) on the cross terms and identity on each diagonal. Every input in (12) is constant on each class with normalized profile coefficients for the same two-class description, including the endpoint \(e_0\). Applying the conditional expectations gives exactly the second line of (12).
* For \(\lambda(m)\ge h'\), let
\[
             (W_m f)_u=\sum_{v'} w_u(m) w_{v'}(m)
                      \sqrt{p_{v'}/p_u}\,T_{uv'} f_{v'} .         \tag{14}
\]
  The nonzero terms involve only types at sup-distance at most one, by the tensor supports of (10). Each input \(a_v\) is constant on each type. Again (12) follows directly, including when \(w(v)\) has infinitely many nonzero coordinates.

For (14) the quadratic form is
\[
  \int \left|\sum_u w_u(m)\sqrt{p_u}\,f_u(F_u(x))\right|^2\,d\mu(x).
\]
This is nonnegative and at most \(\|f\|^2\) by Cauchy–Schwarz. The analogous two-term expression integrated over \(\Gamma\) proves the same for (13). Self-adjointness follows from the adjoint relations of the conditional expectations. For a fixed source and destination cluster only a single block coefficient contributes. Hence the entrywise bounds after (7), the displayed definition of \(C\), and \(0\le w_u(m)\le1\) give the first line of (12). All these operators are unchanged under the group action on frequencies or sign change. In (13) and (14) a projection identity is unnecessary.

## 7. A finite law at each cluster

Fix the active set \(\mathcal I\) at a cluster. It is invariant under \(G\) and signs, includes \(0\) and \(\mathcal L\), and has size at most \(K_*\). We first construct raw labels \(A_v^0\) on a finite conditional probability space, indexed by \(\mathcal I\). They will be orthonormal, with \(A_0^0=1\), \(A_{-v}^0=\overline{A_v^0}\), and satisfy
\[
 \begin{split}
  &|A_v^0|\le2,\qquad |A_v^0-\chi_v(\theta)|\le3\epsilon,\\
  &\mathbb E\big[\overline{A_m^0}A_p^0 A_v^0\big]
       =\begin{cases}
           0 & m\ne p+v,\\
           \omega_{mv} & m=p+v,\quad m,v\ne0,\\
           1 & m=p+v,\quad (m=0\text{ or }v=0).
         \end{cases}                                              \tag{15}
 \end{split}
\]
for \(p\in\mathcal L\), \(m,v\in\mathcal I\). In the first line \(\theta\) is an auxiliary conditional phase. The last two cases agree with the same weight convention since the relevant profiles in the last case equal \(w^0\).

**Finite phases.** Choose a finite law of \(\theta\) that integrates the characters at all indices
\[
       p+v-m,\quad p\in\{0\}\cup\mathcal L,\quad v,m\in\mathcal I
\]
exactly as Haar probability does. A sufficiently fine grid integrates the finite list, because no nonzero index on it is a multiple of the grid order in every coordinate. Now use the vectors of real and imaginary parts of all these characters. If the number of positive grid weights exceeds one plus their vector dimension, there is an affine dependence. Move the weights along it until a first one vanishes, preserving all integrals and the total weight. Repeating leaves at most \(1+2(1+m_*)K_*^2\) positive weights, independent of the magnitude of the indices. The labels below use this phase independently of the amplitude variables.

**Signed covariance.** Declare a nonzero frequency positive when its first nonzero coordinate is positive. The positive cone is additive. Take independent uniform fourth roots of unity \(Z\), \(V_p\) for the positive \(p\in\mathcal L\), and \(\sigma_v\) for the positive \(v\) in the high set \(\mathcal H=\mathcal I\setminus(\{0\}\cup\mathcal L)\). Define the corresponding negative-index variables by conjugation. In particular the full signed vector \(\sigma\) has covariance \(I\), including between \(v\) and \(-v\), since \(\mathbb E\sigma_v^2=0\).

On the **full signed** high set form the matrix
\[
       F_{vm}=
          \begin{cases}
            (\omega_{mv}-1)\overline{V_{m-v}}/\kappa
                              &m-v\in\mathcal L,\\
            0&\text{otherwise}.
          \end{cases}                                             \tag{16}
\]
It is Hermitian and satisfies \(F_{-v,-m}=\overline{F_{vm}}\). Its absolute row sums are at most \(1/2\) by (11). Define \(V_{\mathcal H}=(I+F)^{1/2}\sigma\) by the positive square root. Its row-sum operator norm is at most 2, by the convergent binomial series and the bound one for the absolute binomial coefficients. The real series coefficients preserve the sign-conjugation symmetry. Thus \(|V_v|\le2\) and \(V_{-v}=\overline{V_v}\). Conditional on the low variables, this vector is centered with covariance \(I+F\). Unconditionally all signed variables \(V_v\), low and high, are centered and have covariance \(I\), since the entries in (16) have mean zero and the mixed low-high moments vanish by conditional centering.

For a resonance \(p+v=m\) with \(p\in\mathcal L\), \(m,v\ne0\), this gives
\[
            \mathbb E[V_p V_v\overline{V_m}]
                       =(\omega_{mv}-1)/\kappa .                  \tag{17}
\]
When both \(v,m\) are high, insert (16) into the conditional covariance. If at least one is low, \(\lambda\le2L\) for all three indices, so the right side vanishes. The left side vanishes by conditional centering for one high variable or simultaneous sign symmetry for three low variables. Treating both signs in (16) is essential when \(p\) is small and two large frequencies nearly cancel.

**Amplitudes.** For positive \(v\in\mathcal I\) put
\[
       Z_v=\sqrt c\,Z+\sqrt{1-c}\,V_v,\qquad
       R_v=\frac{1+\epsilon Z_v}{\sqrt{1+\epsilon^2}},
       \qquad A_v^0=\chi_v(\theta)R_v .
\]
Extend \(Z_v,R_v,A_v^0\) by conjugation to negative indices, with \(A_0^0=1\). We have \(\mathbb E|Z_v|^2=1\), \(\mathbb E Z_v=0\), so \(\mathbb E|R_v|^2=1\). The bound \(|Z_v|\le\sqrt c+2\sqrt{1-c}\le\sqrt5\) gives the two pointwise estimates in (15). Phase integration gives orthogonality and every nonresonant zero.

For a nonzero resonance consider the three signed indices \(p,v,-m\). They sum to zero. Two have one sign and the third the opposite sign. No two are negatives of each other, even when two coincide. Thus the sum of the three pair expectations of \(Z_p,Z_v,Z_{-m}\) is \(2c\): each opposite-sign pair contributes \(c\) from the common root, the same-sign pair contributes zero, and the \(V\) pair expectations vanish. The third moment comes only from the three \(V\)'s by independence and centering and the vanishing odd moments of the common root. Therefore
\[
    \mathbb E[R_p R_v\overline{R_m}]
       =\frac{1+2c\epsilon^2}{(1+\epsilon^2)^{3/2}}
                    +\kappa\mathbb E[V_p V_v\overline{V_m}]
       =1+(\omega_{mv}-1)=\omega_{mv}.
\]
The zero cases follow from orthonormality. This proves (15), including repeated inputs.

**Equivariance.** Adjoin an independent uniform \(g\in G\) to the conditional outcomes \(\zeta\) just constructed. Replace the labels by
\[
           A_v(\zeta,g)=e^{iv\cdot t_g} A^0_{M_g^\top v}(\zeta).
                                                                    \tag{18}
\]
At each fixed \(g\), orthonormality and (15) still hold. This follows from invariance of the active sets, \(\mathcal L\) and the weights, and cancellation of the affine phases on resonance. The phase in the first line of (15) is now \(g\theta\). The number of outcomes per cluster is bounded by a uniform finite constant, for example \((1+2(1+m_*)K_*^2)\,4^{1+K_*}|G|\). Left multiplication \(g\mapsto kg\) transforms \(A_v\) to \(e^{iv\cdot t_k}A_{M_k^\top v}\) by the affine action law.

## 8. The stochastic step and the exact identities

On clusters with their conditional outcomes, give each site mass \(\pi(c')\) times its conditional probability, where \(c'\) denotes a cluster. Write \(\mathbb E_{c'}\) for expectation in this conditional probability, and set
\[
  f_v(c')=\mathbb E_{c'}[\overline{A_v}f]
               \quad\text{on the active clusters, zero elsewhere}.
\]
Read any absent label as zero. On the torus set
\[
      U_{\rm tor}\chi_v=a_v A_v,\qquad
      P^{\rm tor}_\tau f=\sum_v b_v(\tau)\, A_v W_v f_v .           \tag{19}
\]
The orthonormal conditional labels and \(\|a_v\|_{L^2(\pi)}=1\) give a unital isometry preserving conjugation. The operator on the right is an orthogonal sum of \(b_v(\tau)W_v\) in the coefficient spaces, and zero on the orthogonal remainder. Thus it is a self-adjoint positive semidefinite contraction, real by conjugate pairing, and fixes \(1\). These operators commute. Formula (12) gives \(P^{\rm tor}_\tau U_{\rm tor}=U_{\rm tor}K_\tau\).

**Positivity of entries.** For a source and destination in clusters \(c',c''\), divide the transition entry by the destination conditional probability. It is
\[
          \sum_v b_v(\tau)\,
                 A_v(c')W_v(c',c'')\overline{A_v(c'')},
\]
where the chosen conditional outcomes are implicit. If \(B(c',c'')=0\), every term vanishes by (12). Otherwise divide further by \(B(c',c'')\). For \(\lambda(v)\le H\) the contribution differs from the corresponding terms of \(k_\tau\) at the difference of the two conditional phases by at most \(9\epsilon\sum_v b_v(\tau_0)\), using \(|A_v|\le2\) and the \(3\epsilon\) error in (15). The total of the absolute values of the actual remaining terms and the omitted ordinary heat terms is at most \((4C+1)\sum_{\lambda(v)>H} b_v(\tau_0)\). By (9) the quotient exceeds \(c_*/2>0\). Thus the support is **exactly** the support of \(B\) lifted to all conditional pairs. Fixing \(1\) now gives stochasticity. Reversibility holds for the stated masses.

**Multiplication followed by propagation.** Let \(p\in\mathcal L\). Then \(U_{\rm tor}\chi_p=A_p\), since \(a_p=1\). For any \(v\), put \(m=v+p\). By (15), the only possibly nonzero coefficient of \(A_p U_{\rm tor}\chi_v\) is at \(m\), where it is \(\omega_{mv} a_v\) on the active output clusters, with the same rule for \(m=0\) or \(v=0\) because the weight is then one. If \(v\) is inactive, this assertion holds by the zero amplitude. The operator \(W_m\) is zero on inactive input clusters, so (12) cancels the weight exactly:
\[
       P^{\rm tor}_\tau M_{U_{\rm tor}\chi_p}U_{\rm tor}\chi_v
                 = b_m(\tau)\,a_m A_m
                 = U_{\rm tor}K_\tau M_{\chi_p}\chi_v .            \tag{20}
\]
For \(p=0\) this is the intertwining already proved. By boundedness on \(L^2\), the equalities extend from the basis to every input and by linearity to the full visible band.

**Spectral completeness.** In every channel \(\lambda(v)\le H\), the designated profile is the constant on clusters, and all its orthogonal complement has norm under \(b_v(\tau)B\) at most \(\theta^N<\beta\). In all other channels the norms are bounded by \(\sup_{\lambda(v)>H} b_v(\tau_0)<\beta\), by summability and the choice of \(L\). All other directions have multiplier zero. Hence every spectral vector with multiplier at least \(e^{-\tau\Lambda}\) is in the designated image, including the full boundary eigenspace. The same proof covers every smaller cutoff.

## 9. Quotient, placement, and hidden spaces

For trivial \(G\) the torus step above is already the required one. In general the action in (18) permutes the sites within each cluster and preserves their masses. The operator \(P^{\rm tor}_\tau\) commutes with it: simultaneous transformation of the source and destination labels in the entry formula cancels the phases and permutes frequencies with identical \(b_v,W_v\). The map \(U_{\rm tor}\) intertwines pullback by the group actions, again by (18). Take the chain on the finite group orbits, assigning the summed masses and summing the transition probabilities to each destination orbit from any representative of the source orbit. This is precisely restriction to the invariant Hilbert space and preserves pointwise multiplication of invariant functions. The normalized pullback from the flat quotient identifies \(L^2(X)\) with the invariant torus functions, with their heat action, since the finite free isometric quotient is a local isometry. Taking invariants in (19)–(20) proves (1) and the full spectral assertion on the quotient. The support is still all pairs of outcomes on each allowed pair of clusters. In particular the group quotient does not change any anchor.

To see how (1) yields the words, start at the right end and apply each multiplier followed by its positive propagation. Each stage returns a vector in the image of \(U\) with the corresponding heat-evolved smooth input. Additional steps use the first identity of (1). At the left end the scalar product against the first probe is preserved by the isometry. This works for arbitrary finite lengths and any sequence of times in the stipulated interval, without a simultaneous product assumption.

**An actual lattice.** Assign a cluster of anchor \(z\) to the leaf cell \(h(z)\) of Lemma GM2. The heads are assigned to their own cells. At most \(2^n\) anchors belong to a cell and at most \(2^d\) clusters belong to an anchor, with uniformly bounded conditional counts by §7. Thus the count of sites in each cell lies between one and a uniform finite integer \(K\). Choose \(M\in\mathbb N\) with \(M^n>K\). In each cell split one head outcome into enough positive-mass identical copies that the cell has exactly \(M^n\) sites. The transition from a copy has the same destination law as before with the probabilities to every split site apportioned according to the copy masses. This operation is \(P\mapsto J_{\rm cp}P J_{\rm cp}^*\), with \(J_{\rm cp}\) the isometry of replication and \(J_{\rm cp}^*\) conditional averaging. It preserves (1), stochasticity, the nonzero spectrum and all stated commutations. It supplies a null direction in each cell.

Identify the sites of cell \(x\) arbitrarily with
\[
                  a\big(Mx+\{0,\ldots,M-1\}^n\big) .
\]
This exhausts \(a\mathbb Z^n\) without repetition. The anchor displacements of one \(D\) step are bounded by \(\max(4,d+1)\) in sup-norm, using (3), Lemma GM2 and the tree-parent rule. Thus for example all jumps have length at most \(a\sqrt n M(N\max(4,d+1)+3)\). Conversely each nonhead has a positive \(E_*\) edge to some head at anchor distance at most four, hence to a head within at most \(2n\) leaf-grid steps of its own cell. The latter claim follows by rounding \((z-\mathbf1)/2\) downward and using integrality of the head coordinates. Two clusters in the same or adjacent leaf cells can therefore be connected through heads in at most \(2+4n+1\) steps of \(D\), since every head-grid edge is present. Holding pads the path to \(N\). Formula (19) and its entry bound give a positive transition between **any** corresponding sites, including after quotient and replication. All lattice nearest-neighbor edges and loops are present. Together with the jump bound this proves uniform two-sided polynomial growth of exponent \(n\).

**Noncompactness.** Fix a nonzero \(v\in\mathbb Z^d\) with no stabilizers among the nonidentity linear actions \(M_g^\top\). Such vectors exist by avoiding finitely many proper linear subspaces, for example by a nonzero polynomial argument on the lattice. Multiply it by a sufficiently large multiple of \(|G|\). This makes the phase trivial on any pure translation in \(G\), since those translations have order dividing \(|G|\), and ensures the tensor case of (10). Hence the sum over its group translates of \(\chi_v\) is nonzero. For the finite type support of \(w(v)\), (14) couples only clusters in a bounded anchor region around each cluster. More precisely, the common-leaf relation within this fixed finite type list has infinitely many disjoint nonempty finite pieces: choose a dyadic scale \(2^k\) at least twice every stage size \(s\) used in (2) by these types. Partition the leaf lattice into aligned cubes of side \(2^k\). At any of these types the anchor determines the cube of its leaf. Indeed after subtracting its fixed shifts, each coordinate lies strictly between the two boundaries of the doubled parent interval of length \(4s\), since both child centers and their entire paths to the parent are interior. These intervals subdivide the doubled dyadic cube at the chosen scale. Extra coordinates are \(2x_i+1\) and also determine their cubes. Consequently the profiles \(a_v\) restricted to the clusters over each such cube are fixed separately by \(W_v\), by (14). The same holds at every translate of \(v\), with the very same type profile. Multiply each restricted profile by the corresponding conditional label and average over the group. The result is nonzero by trivial stabilizer phases and conditional orthogonality, with multiplier \(b_v(\tau)>0\). Different cubes give orthogonal vectors. These invariant vectors persist after replication. This proves infinite multiplicity of one positive multiplier and hence noncompactness; infinite nullity was established by replication.

**Static discrepancy.** On the torus at each nonzero \(p\in\mathcal L\), the amplitudes have unit second moment and nonconstant modulus: in the low root variables the choices \(Z=V_p=1\) and \(Z=V_p=-1\) have positive probability for positive \(p\), with distinct squared moduli, and conjugation covers negative \(p\). Thus \(\mathbb E|U\chi_p|^4>1\). Neither the auxiliary phase nor the position in the final lattice gives a map of the observed tuple to ordinary torus evaluation. This completes GM. \(\square\)

## 10. Finitely many observed values and equal conditional weights

The phase cubature in §7 can depend on the cluster. Here is a replacement giving the advertised finite set of observed values. It works as well in the abstract growth construction of [GE](growth_max_envelopes.md). Fix the common integer bound \(K_*\) on the active cardinalities, and take \(L\) integral. At a cluster, form the graph on \(\mathcal I\) joining frequencies at nonzero \(\lambda\)-distance at most \(H\). The component of 0 includes every frequency with \(\lambda\le H\).

Each component has diameter at most \((K_*-1)H\). Negation permutes its components. Assign code 0 to every self-opposite component, and distinct opposite nonzero integers to each remaining pair, all in \([-K_*,K_*]\). Write \(\ell(v)\) for the code. If \(\ell(v)=\ell(m)\), then \(\lambda(v-m)\le(K_*-1)H\): either they are in the same component or they both have code 0, in which case \(2\lambda(v),2\lambda(m)\le(K_*-1)H\) by connecting each point to its own negative. If \(m=p+v\) and \(\lambda(p)\le L\), then the codes of \(m\) and \(v\) coincide.

Choose an integer \(Q_0>(K_*-1)H+L\). Use uniform grid angles \(\theta\in(2\pi\mathbb Z/Q_0)^d\) modulo \(2\pi\), and an independent uniform \((2K_*+1)\)-st root \(z\). Replace the phase \(\chi_v(\theta)\) in the raw labels by
\[
                      \chi_v(\theta)\,z^{\ell(v)} .
\]
With \(p=0\) or \(p\in\mathcal L\), averaging \(z\) in the triple requires \(\ell(v)=\ell(m)\), since \(\ell(p)=0\) and distinct codes are different modulo \(2K_*+1\). Averaging the grid then forces \(p+v=m\) by the preceding diameter bound, since \(\|\cdot\|_\infty\le\lambda\). All resonances survive. The ordinary low phases remain unchanged for **every** \(\lambda(v)\le H\), precisely the range where the entrywise positivity proof uses them. For other \(v\), (15)'s modulus bound and all its moment identities remain valid; the closeness to an ordinary phase is needed and asserted here only on the low range.

One can also replace independent roots within each sign-paired vector \(V_{\mathcal L}\) and \(\sigma_{\mathcal H}\) by successive odd powers \(1,3,\ldots,2l-1\) of one uniform cyclic root of order \(4l+2\) for a list of \(l\) positive indices. Negatives use conjugates. These vectors are centered, have identity signed covariance by the distinct exponents modulo \(4l+2\), and are symmetric under simultaneous sign change, which kills their odd moments. Use independent roots for the two lists and the original common \(Z\), omitting an empty list. These are exactly the facts used in (16)–(17). Thus a uniform bound on the number of equally weighted conditional outcomes is
\[
                 4|G|\, Q_0^d(2K_*+1)(2m_*+2)(4K_*+2).
\]
Use one fixed enumeration of the low list across all clusters. The observed values depend only on the finite phase grid, the low root and common root, and the group element in (18). Quotienting and replicating do not add values. This proves the optional strengthening.
