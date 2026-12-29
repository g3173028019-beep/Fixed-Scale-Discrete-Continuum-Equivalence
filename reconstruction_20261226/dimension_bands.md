# Arbitrary finite harmonic cutoffs on one bounded-degree countable graph

26 December 2026. A finite-width variant of the [tree construction C5](dimension_count_tree.md) and [the full-circle construction C7](dimension_count_full.md). The repeated harmonics in the observed band are included as actual observed eigenvectors. Their multiplication rules after propagation will follow from the conditional third moments, not from pointwise identification of their discrete values with powers of a phase.

The stronger [TA](dimension_bands_anytime.md) removes the restriction on the observation time by a different conditional law. For the other extensions and finite verification, see the [overview and TG audit](dimension_bands_audit.md).

## 1. Result

**Theorem TB.** Choose any integer \(L\ge1\) and put \(S=(L+1)^2-1\). There is a positive integer \(J=O(1+\log(L+1))\) specified below. For a circle of radius \(R\), set
\[
               \eta=2^{-J},\qquad \tau=J R^2\log 2.
\]
There exists a reversible stochastic transition \(P_\circ\) on a countably infinite connected bounded-degree graph, self-adjoint and positive semidefinite in its stationary probability, with a unital isometry \(U_\circ\) of the full continuum \(L^2\) into the countable space. With \(e_n(x)=e^{inx}\), \(n\in\mathbb Z\), and \(K_\circ e_n=\eta^{n^2}e_n\),
\[
 \begin{split}
   P_\circ U_\circ&=U_\circ K_\circ,\\
   P_\circ M_{U_\circ e_p}U_\circ
             &= U_\circ K_\circ M_{e_p}\qquad(|p|\le L).
 \end{split}
 \tag{1}
\]
The complement to the \(2L+1\) vectors \(U_\circ e_p\), \(|p|\le L\), has operator norm strictly below \(\eta^S\). The complementary operator need not be compact. In this construction it has an infinite-multiplicity eigenvalue \(\eta^{(L+1)^2}\) and infinite nullity.

Take four independent copies, with their product transition. On the square four-torus of radius \(R\) the **same fixed graph and transition** now work simultaneously for every complete spectral cutoff \(\Delta\le s/R^2\) with \(0\le s\le S\), with all stationary tensors of every length at arbitrary strictly positive integer waits. For example \(L=2\) gives every shell through squared frequency 8, including the first doubles and all their retained mixed modes. The observed dimension is exactly \(\#\{k\in\mathbb Z^4:|k|^2\le s\}\). For \(s\ge1\) the continuum probes separate all points and their propagated half words reach the whole smooth \(L^2\) space.

With
\[
       D_*=6L,\qquad N_*=16D_*^3+2D_*+1,\qquad N=SJ,
\]
the four-factor elementary Cartesian graph has degree at most \(4(8N_*-1)\). Its propagation radius is at most \(4Na\) when every elementary edge has length \(a>0\). All local probability spaces have at most \(N_*\) points. This gives a strictly positive finite spacing and a uniform finite bound on neighbors, independent of the graph location. The time is deliberately chosen for the construction. The bound does not claim a freely prescribed ratio \(\tau/R^2\), nor one graph covering every \(L\) indefinitely.

The equivalence concerns one linear observation per instant. For example the discrete representatives of \(e_1,e_2\), when both observed, do **not** have to satisfy the pointwise identity \(e_1^2=e_2\). A single coincident fourth moment fails. No continuum point map of the sites is assumed. The rates and the desired conditional multiplication coefficients are designed to realize the harmonic problem, so this is an existence theorem rather than an inference of a unique microscopic law.

## 2. The cluster graph and its averages

Use the countable clusters of [C5, Sections 1 and 2](dimension_count_tree.md), with the parameters
\[
      d=\frac{1}{2^{20}S^2},\qquad r=\frac{d}{1-d}.
\]
Here \(d\) is a mass ratio. A word \(h\) is empty or starts with 0 and has finitely many binary letters. Give words normalized positive masses \(v_h\) with ratios \(v_{h0}/v_h=r\) and \(v_{h1}/v_h=d\) for allowed children. These are summable since \(r+d<1\). Clusters \((h,j)\) have type \(j\ge1\) and mass \(\pi(h,j)=v_h p_j\), where \(p_j=(1-d)d^{j-1}\). Tree edges join consecutive types at fixed \(h\), and join type-one heads to their word-tree parent, with root \((\varnothing,1)\).

Assign each type-two cluster to the head of the parent word, interpreting the parent of the empty word as itself. Assign \((h,j)\), \(j\ge3\), to the head of the word \(h0\,1^{j-3}\). Each head and its assigned clusters form a group of at most four. The ratio of assigned mass to head mass equals \(d(r+d)+d(1-d)=r\) at a nonempty word, using its last zero to find the unique higher-type source. At the empty word it is \(d(1+r)=r\). Write \(E_1\) for conditional averaging in these groups. The head has conditional mass \(p_1=1-d\). Include all edges in each group in the elementary cluster graph. This leaves at most seven other cluster neighbors at every cluster.

Let \(S_1\) be all clusters and \(S_i\) for \(i\ge2\) consist of the types \(i-1,i\). Their masses are \(s_1=1\) and \(s_i=p_{i-1}+p_i\) for \(i\ge2\). On \(S_i\), \(i\ge2\), let \(E_i\) average over the vertical pairs of types \(i-1,i\) in a common word. We extend this matrix by zero off its support for entrywise comparisons.

For consecutive blocks \(i,i+1\), designate **only type \(i\)** as their interaction type. Denote its indicator by \(H_i\). Then
\[
       E_i H_i=(p_i/s_i)\mathbf1_{S_i},\qquad
       E_{i+1}H_i=(p_i/s_{i+1})\mathbf1_{S_{i+1}}.
 \tag{2}
\]
This distinction matters at the first block. The sets \(S_1,S_2\) intersect in both types 1 and 2, but their interaction coefficient at type 2 is zero. The first identity for \(i=1\) is the head-mass calculation above.

## 3. A gap between the visible and omitted harmonic blocks

Use the tree motion \(D_0\) with up-to-parent probability \(p=1/2+1/(32S)\), probability \(p\) times the mass ratio to each child, and holding otherwise. The missing parent probability at the root goes to holding. Set
\[
       \delta=1/(128S),\qquad D=(1-\delta)D_0+\delta E_1,\qquad
       h_*=\tfrac12(1-1/(8S)).
\]
The child mass ratios sum to at most \(r+2d<4d\) so the parent pullback \(V\), zero at the root, has norm at most \(u=1/(512S)\). In \(L^2(\pi)\) the expansion
\[
        D_0=I-p(I-V)^*(I-V)+p\Pi_{\rm root}
\]
gives \(D_0\ge(1-p(1+u)^2)I>0\), and norm at most \(1-p(1-u)^2\) on the orthogonal complement of constants. For the upper bound, any larger Rayleigh quotient on that complement would give a two-dimensional subspace with larger quotients everywhere by adjoining the constant, contradicting the operator bound on vectors vanishing at the root. Thus \(D\) is positive semidefinite and its norm on the same complement is bounded by
\[
        \theta=(1-\delta)(1-p(1-u)^2)+\delta
                 \le 1-p+2u+\delta <1/2.
 \tag{3}
\]
The entrywise holding probability of \(D\) is at least \((1-\delta)(1-p(1+4d))>h_*\). On the vertical pairs its two directional probabilities are at least \((1-\delta)p\) and \((1-\delta)pd\), with \((1-\delta)p>1/2\). Consequently \(D\ge h_* E_i\) entrywise for \(i\ge2\), and \(D\ge\delta E_1\).

With the integer \(J\) fixed in Section 4, let \(N=SJ\), and use the coefficient transitions
\[
        B=D^N,\qquad B_1=E_1D^{N-2}E_1,\qquad B_i=E_i\quad(i\ge2).
\]
Each is a positive semidefinite reversible stochastic matrix on its respective support. A product of nonnegative kernels preserves entrywise comparison, so
\[
        B_1\le\delta^{-2} B,\qquad
        B_i\le h_*^{-N} B\quad(i\ge2).
 \tag{4}
\]
Every inequality in (4) is entrywise. Use the two outside steps for \(B_1\), and \(N-1\) holding steps with one vertical averaging step for \(B_i\).

## 4. Simultaneous conditional multipliers for all visible harmonics

For \(n\ne0\), define its block \(b(n)=\lceil |n|/L\rceil\). Block 1 consists exactly of the visible nonzero harmonics. Frequency \(n\) is active on \(S_{b(n)}\). Thus at type \(j\) the active blocks are \(1,j,j+1\), taking their union if \(j=1\). The real dimension of the nonconstant labels at any one cluster is at most \(D_*=6L\). Put
\[
    C_i=\frac{\sqrt{s_i s_{i+1}}}{p_i},\quad
    C_1=\sqrt{\frac{1+d}{1-d}},\qquad
    C_{i\ge2}=\frac{1+d}{\sqrt d}<1025 S.
\]

We construct a centered conjugate label family \(A_{-n}=\overline{A_n}\) at each cluster, with \(A_0=1\) and \(\mathbb E A_n\overline{A_m}=\delta_{nm}\). For each \(0<|p|\le L\) the desired entry of multiplication by \(A_p\) from \(n\) to \(m\) is \(\mathbb E A_p A_n\overline{A_m}\). It vanishes unless \(m=n+p\). For that sum its value is as follows:

* If \(n=0\) or \(m=0\), the entry is 1 by orthonormality and conjugation.
* If \(n,m\ne0\) are in the same block, it is 1.
* If the two nonzero blocks are \(i,i+1\), it is \(C_i H_i\).

No other block combination can occur in a sum with a visible frequency. These conditions are diagonally symmetric in the tensor sense required for an actual multiplication table: the three nonzero labels \(p,n,-m\) sum to zero, and the weight is independent of which visible label was singled out. If two or more labels are visible then either all three lie in block 1, or the third is in block 2 and the weight is \(C_1 H_1\) for either choice of visible label. If only one label is visible the other two determine the unordered block pair. Reversing all signs keeps every value unchanged. Set the remaining third moments without a visible label to zero. This gives an actual symmetric trilinear specification respecting conjugation, including repeated indices.

Pass to formal real coordinates \((A_n+A_{-n})/\sqrt2\) and \((A_n-A_{-n})/(i\sqrt2)\) for positive active \(n\). Their covariance target is the identity and their real symmetric third tensor \(T\) has entries of magnitude at most \(2\sqrt2\max_i C_i<3075 S\), by expansion. We now realize these moments by bounded functions on a finite set, with no positivity test of the third tensor needed.

**Finite cubic lemma.** Let \(T\) be any real symmetric cubic tensor in dimension \(D'\le D_*\) with this entry bound. It is the centered third moment of a probability vector \(X\) with covariance \(I\), at most \(N_*=16D_*^3+2D_*+1\) possible outcomes, and \(\|X\|\le2H\), where
\[
                         H=2^{15}D_*^3 S .
\]
The origin has strictly positive probability.

**Proof.** Use the polarization formula
\[
 T=\frac1{48}\sum_{a,b,c} T_{abc}
     \sum_{\epsilon\in\{\pm1\}^3}\epsilon_1\epsilon_2\epsilon_3
        (\epsilon_1 e_a+\epsilon_2 e_b+\epsilon_3 e_c)^{\otimes3}.
\]
Indeed the sign sum retains precisely the six orders of the three chosen letters, also when indices repeat. Normalize the vectors and move coefficient signs into their orientation to obtain \(T=\sum_\nu t_\nu v_\nu^{\otimes3}\) with unit directions \(v_\nu\), \(t_\nu\ge0\), at most \(8D_*^3\) terms and \(\sum_\nu t_\nu\le(9/2)D_*^3\max|T_{abc}|\le H/2\). Place masses \(t_\nu/(6H^3)\) at \(2Hv_\nu\) and \(t_\nu/(3H^3)\) at \(-Hv_\nu\). They contribute zero mean, the requested cubic and covariance \(\sum_\nu(t_\nu/H)v_\nu v_\nu^\top\le I/2\). For each remaining covariance eigenpair \((\lambda,v)\) use equal masses \(\lambda/(2H^2)\) at \(\pm Hv\). The total used mass is at most \(1/(4H^2)+D_*/H^2<1\). Put the remainder at zero, omitting any zero masses. \(\square\)

Invert the real coordinate change on this finite conditional law to obtain the \(A_n\). It gives every specified entry by complex multilinearity, and \(|A_n|\le 2H\). The construction uses a common finite bound on the number of outcomes, independent of the frequency block.

Choose
\[
        J=2\left\lceil\log_2\big(64 H^2((128S)^2+1)\big)\right\rceil .
 \tag{5}
\]
Any larger integer works with the bounds below.

## 5. One bounded-degree circle transition

The microscopic sites are the clusters with the finite conditional outcomes just constructed. Their stationary masses are the cluster probability times the conditional probability. For a function \(F\) write \(F_0=\mathbb E(F\mid\text{cluster})\) and \(F_n=\mathbb E(\overline{A_n} F\mid\text{cluster})\) on the support of its label. Set
\[
        P_\circ F=B F_0+
             \sum_{n\ne0}\eta^{n^2} A_n B_{b(n)} F_n ,
 \tag{6}
\]
reading absent labels as zero. At any site there are at most \(6L\) terms in the sum. On mutually orthogonal coefficient spaces this acts as \(B\) and the operators \(\eta^{n^2}B_{b(n)}\), with zero on the remaining orthogonal complement. Consequently it fixes constants and is positive semidefinite. Conjugate labels make it real.

For an entry from cluster \(x\) to cluster \(y\), divide by the conditional mass of the destination. By (4) and \(|A_n|\le2H\), the absolute deviation of this quotient from \(B(x,y)\) is bounded by \(B(x,y)\) times
\[
 \begin{aligned}
   &8H^2\left(\delta^{-2}\frac{\eta}{1-\eta}
           + h_*^{-N}\frac{\eta^{(L+1)^2}}{1-\eta}\right)\\
   &\qquad\le 16H^2\left((128S)^2\,2^{-J}+(4/7)^J\right)
                          \le 1/4.
 \end{aligned}
 \tag{7}
\]
Indeed \((L+1)^2=S+1\) and
\[
     h_*^{-N}\eta^{S+1}
       =\left[\frac12 (1-1/(8S))^{-S}\right]^J\le(4/7)^J
\]
by Bernoulli's inequality. Finally \((4/7)^2<1/2\), so (5) suffices. Thus the stochastic matrix has exactly the support of the cluster moves of \(B\), with every pair of conditional labels allowed on these moves.

Set
\[
     U_\circ e_0=1,\qquad
     U_\circ e_n=s_{b(n)}^{-1/2}\mathbf 1_{S_{b(n)}} A_n
                              \quad(n\ne0).
 \tag{8}
\]
This is an isometry by conditional orthonormality and the support masses. Each coefficient is constant on its own support, so \(P_\circ U_\circ=U_\circ K_\circ\). In particular \(U_\circ e_p=A_p\) for \(0<|p|\le L\).

For \(M_{A_p} U_\circ e_n\), only the output \(m=n+p\) can contribute after (6). If \(n=0\) or \(m=0\) the corresponding entry is constant one on all clusters. In a common nonzero block the coefficient already has the correct normalization on that entire support. For an upward block change \(i\to i+1\), the conditional coefficient is \(C_i H_i/\sqrt{s_i}\). By (2) its average in the output block is \(C_i p_i/(s_{i+1}\sqrt{s_i})=1/\sqrt{s_{i+1}}\). For a downward block change the coefficient becomes \(C_i p_i/(s_i\sqrt{s_{i+1}})=1/\sqrt{s_i}\). In the output block 1 the rightmost \(E_1\) of \(B_1\) first takes that average, and the other two factors fix the resulting constant. Thus (6) produces exactly \(\eta^{m^2} U_\circ e_m\), proving (1) for every basis input. Boundedness gives the full operator identities.

The mean space away from its constant has norm bound \(\theta^N<2^{-N}=\eta^S\). In any visible frequency channel, the orthogonal complement of its constant has norm at most \(\eta\theta^{N-2}<4\eta^{S+1}<\eta^S\), since \(J>2\). In all other channels the norm is at most \(\eta^{(L+1)^2}\). The latter value has infinite multiplicity because \(E_2\) is a projection onto infinitely many disjoint pairs. The orthogonal complement on each conditional space also has positive dimension: the positive definite residual covariance in the cubic lemma supplies both signs of a basis and the origin. It is annihilated, giving an infinite-dimensional kernel.

## 6. Products, completeness, and the dimension of the continuum

Use \(P=P_\circ^{\otimes4}\), \(U=U_\circ^{\otimes4}\). The product of four countable probability spaces remains countable. A factor outside the \(2L+1\) displayed modes puts the norm on that entire tensor summand strictly below \(\eta^S\), by the common strict bounds in Section 5. Among the remaining tensor products the multipliers are \(\eta^{|k|^2}\). Since \(\lfloor\sqrt S\rfloor=L\), these account for every continuum frequency through the threshold \(\eta^S\) and no others at or above that threshold. The conclusion holds simultaneously for \(\eta^s\) at every \(0\le s\le S\).

For \(\chi_k=\prod_i e_{k_i}\) with \(|k_i|\le L\), one has \(M_{U\chi_k}=\bigotimes_i M_{U_\circ e_{k_i}}\). Tensor (1) to get
\[
      P M_{U\chi_k}U=UK M_{\chi_k}
\]
on the entire continuum \(L^2\) space. Linear combinations, successive propagations from the right and the isometric final pairing prove all the stationary tensors at strictly positive waits. The comparison respects conjugation. Every nonzero visible harmonic is zero on the positive-mass origin of the conditional law, yet has unit second norm. The variance of its squared modulus is strictly positive, proving the fourth-moment discrepancy.

Connect all distinct conditional sites within a cluster, and all pairs in neighboring clusters of the elementary graph. These edges give one circle graph of degree at most \(8N_*-1\). Because \(D\) has positive holding and contains every elementary cluster edge, \(B=D^N\) connects precisely the cluster pairs at distance at most \(N\). Inequality (7) transfers this support to every conditional pair. The graph is connected. With the Cartesian elementary product, one step of \(P\) costs at most \(4Na\). This establishes all assertions of TB. \(\square\)

The source spacing comparison is finite: the shortest retained wavelength at the largest cutoff is at least \(2\pi R/\sqrt S\). A single choice of \(R\) makes the ratio to \(4Na\) as large as desired, with the chosen \(\tau/R^2\). The growth of the underlying tree is exponential. This is consistent with [C6](dimension_count_flat.md) and does not force a particular Euclidean microscopic dimension.

**Smooth uniqueness.** For any \(s\ge2\) in the theorem, this comparison also determines the smooth square four-torus up to isometry among closed connected smooth four-dimensional Riemannian competitors with the specified time and complete cutoff. Indeed compare any two smooth competitors directly. Both heat steps are injective. The polynomials \(1-(1-K)^n\) in positive powers of the respective heat operators converge strongly to the identity by spectral calculus and have norms at most one. Since the observed multipliers are bounded, one may recover coincident tensors by substituting these polynomials one gap at a time. This argument uses the exact positive waits of the two smooth competitors at fixed time. It cannot be applied to the microscopic kernel with its nullspace.

Between the smooth competitors, equality of the fourth tensor forces unit modulus of the four first phases and the actual retained product identities. The logarithm gives the observed Laplacian. For each first phase \(e^{i\phi_j}\), its local real phase is harmonic and \(|d\phi_j|^2=R^{-2}\). Applying the same calculation to the retained products of the first phases gives \(\langle d\phi_i,d\phi_j\rangle=0\) for \(i\ne j\). Thus the phase map to the given four-torus is a Riemannian submersion and dimension is at least four. At dimension four the map is a finite Riemannian covering. All retained characters of the square torus are products of signed first characters along paths inside the cutoff ball, so the observed band on a cover is entirely pulled back. A proper cover has a dual frequency outside the integral lattice with all components in \([-1/2,1/2]\) after subtracting integral characters. Its energy is at most \(1/R^2\), which contradicts completeness. Hence the covering is trivial. The proof uses only the first and mixed levels for the metric, so higher harmonics do not require a separate geometric rigidity theorem.
