# A locally finite countable realization of every positive-gap word

26 December 2026. This construction complements [the exponential-growth obstruction](dimension_count.md). The spectral cutoff is complete, every site has finitely many neighbors, all jumps have bounded range in a fixed-spacing graph, and the number of sites in balls about a fixed root grows quadratically. The degrees are unbounded over the whole graph. The transition is positive semidefinite and noncompact. Its unobserved nonzero spectrum is essential to this construction.

## 1. The comparison and the result

Take the flat four-torus of \(2\pi\)-periodic angles \(x,y,z,w\) with metric
\[
           R^2(dx^2+\varepsilon^2(dy^2+dz^2+dw^2)),
                 \qquad R>0,\qquad 0<\varepsilon\le1/2.
\]
Quotient by the free isometric involution \((x,y,z,w)\mapsto(-x,y+\pi,z,w)\). This is a smooth closed connected flat four-manifold. At the complete cutoff \(\lambda=1/R^2\) its real observed space is exactly \(\operatorname{span}\{1,f\}\), \(f=\sqrt2\cos x\). Indeed every nonzero transverse frequency costs at least \(4/R^2\), and the invariant functions of \(x\) are even. Use normalized volume.

The reached continuum space has orthonormal basis \(e_0=1,\ e_n=\sqrt2\cos(nx)\) for \(n\ge1\). The only formulas needed are
\[
 \begin{aligned}
     K e_n&=\eta^{n^2}e_n,\qquad \eta=e^{-\tau/R^2},\\
     f e_0&=e_1,\quad f e_1=e_0+2^{-1/2}e_2,\\
     f e_n&=2^{-1/2}(e_{n-1}+e_{n+1})\qquad(n\ge2).
 \end{aligned}
 \tag{1}
\]
The trigonometric products prove both the formulas and reachability by successive multiplication and positive heat steps.

**Theorem C4.** Take the single fixed choice
\[
               L=32,\qquad \eta=(3/4)^L,\qquad
               \tau=L R^2\log(4/3).
\]
The explicitly specified countable chain below has a complete spectral cutoff at \(\eta\) of dimension two, and its unit and first nonconstant mode reproduce every stationary tensor on the continuum band with arbitrarily many insertions and arbitrary strictly positive integer waits. Its graph is uniformly separated at any fixed \(a>0\), locally finite with finite metric balls, and its propagation radius is at most \(La\) in the graph described below. It can equally be given the metric of the transition graph itself, with jumps of at most \(a\). Its volume growth about each fixed site is quadratic. At a single instant the fourth moment of the discrete probe is 64, whereas the continuum value is \(3/2\).

This is an existence result for one dimensionless time step. Given an arbitrary prescribed \(\tau>0\), the displayed relation selects \(R\). It does not allow \(\tau/R^2\) to be freely prescribed. The four-dimensional source is explicit but the selected band observes only its even circle factor, so these data do not identify the whole manifold or its dimension. The graph metric is intrinsic to the finite-layer construction. No map of its vertices into the four-manifold is used.

## 2. A reversible motion on levels

Levels are the nonnegative integers \(k\), with weights
\[
        w_k=(1-\rho)\rho^k,\qquad \rho=1/16 .
\]
On them use a birth-death transition \(D\) with probabilities \(8/17\) down, \(1/34\) up and \(1/2\) holding, adding the missing down probability to holding at level zero. Detailed balance gives reversibility for these weights. In the unweighted \(\ell^2\) coordinates obtained by multiplying by \(\sqrt{w_k}\), this is
\[
             \tfrac12 I+\tfrac2{17}(S+S^*)+
                       \tfrac8{17}|\delta_0\rangle\langle\delta_0|,
\]
where \(S\) is the unilateral shift. In particular \(D\ge(1/2-4/17)I>0\). On the orthogonal complement of constants in the weighted space its norm is at most \(\theta=1/2+4/17=25/34\). Indeed if a unit vector there had Rayleigh quotient larger than \(\theta\), its span with the constant would have all quotients larger than \(\theta\), yet would contain a nonzero vector with zeroth coordinate zero. On such a vector the displayed rank-one term vanishes.

For \(n\ge1\) let \(E_n\) average in the disjoint consecutive pairs
\[
        \{n-1,n\},\ \{n+1,n+2\},\ldots
\]
on the tail \(k\ge n-1\), with conditional probabilities \(1/(1+\rho)=16/17\) at the lower member and \(\rho/(1+\rho)=1/17\) at the upper one. It is a self-adjoint projection in the weighted tail space. Extend its kernel by zero before the tail when making entrywise comparisons. Put
\[
         B=D^L,\qquad B_1=E_1 D^{L-2} E_1,\qquad
                     B_n=E_n\quad(n\ge2).
 \tag{2}
\]
The \(B_n\) each preserve the constant on their tail. The following are entrywise bounds, distinct from quadratic-form inequalities:
\[
                B_1(k,l)\le4B(k,l),\qquad
                B_n(k,l)\le 2^L B(k,l)\quad(n\ge2).
 \tag{3}
\]
In fact \(D\ge E_n/2\) entrywise by the four probabilities in each pair, and \(D\ge I/2\) entrywise. Use the first estimate on both ends of \(D^L\) for \(B_1\), and the second on the remaining \(L-1\) steps for \(B_n\).

## 3. A finite probability space at each level

Level \(k\) carries a finite conditional probability \(\nu_k\). First choose \(Y=0,+8,-8\) with probabilities \(63/64,1/128,1/128\). Independently choose a uniform binary vector of length \(s_k=\lceil\log_2(k+1)\rceil\). Its distinct nonconstant sign characters provide \(k\) centered mutually orthonormal signs \(\xi_2,\ldots,\xi_{k+1}\), choosing any \(k\) of them. Pairwise orthogonality suffices. The number of sites on the level is between \(3(k+1)\) and \(6(k+1)\).

We specify an orthonormal list \(1,A_1,\ldots,A_{k+1}\) on this level. Its first function is \(A_1=Y\). Mark the disjoint adjacent pairs of indices \((n,n+1)\) with
\[
                    1\le n\le k,\qquad n\equiv k\pmod 2.
\]
Set \(C=(1+\rho)/\sqrt{2\rho}=17/(4\sqrt2)\). For a marked pair \((1,2)\) take
\[
          A_2=C\,\frac{Y^2-1}{63}+\sqrt{1-C^2/63}\,\xi_2 .
\]
For every marked pair \((n,n+1)\) with \(n\ge2\), put
\[
 \begin{split}
     A_n &=8\mathbf 1_{\{Y\ne0\}}\xi_n,\\
     A_{n+1}&=8\mathbf 1_{\{Y\ne0\}}
        \left((C/8)\operatorname{sign}(Y)\xi_n
                          +\sqrt{1-C^2/64}\,\xi_{n+1}\right).
 \end{split}
\]
For every unassigned \(n\ge2\) use \(A_n=\xi_n\). We have pointwise \(|A_n|^2\le128\) throughout.

The exact multiplication entries are
\[
 \begin{aligned}
     \mathbb E_{\nu_k} A_i&=0,\qquad
     \mathbb E_{\nu_k} A_i A_j=\delta_{ij},\qquad
     \mathbb E_{\nu_k} Y A_i=\delta_{i1},\\
     \mathbb E_{\nu_k} Y A_i A_j
       &=\begin{cases} C &\text{if }\{i,j\}\text{ is marked},\\
                       0 &\text{otherwise}.
         \end{cases}
 \end{aligned}
 \tag{4}
\]
Indeed \(\mathbb E Y=\mathbb E Y^3=0,\ \mathbb E Y^2=1,\ \mathbb E Y^4=64\), and \((Y^2-1)/63\) is centered with squared norm \(1/63\) and inner product 1 against \(Y^2\). For the other marked pairs use orthogonality of signs and the symmetry between \(Y=8\) and \(Y=-8\). Products across different pairs have zero expectation also after multiplication by \(Y\), since the only sign-free terms outside \(A_1\) occur in its marked partner.

## 4. The actual local transition

Give a site \((k,z)\) mass \(w_k\nu_k(z)\). For \(F\) on the sites write
\[
       F_0(k)=\mathbb E_{\nu_k} F(k,\cdot),\qquad
       F_n(k)=\mathbb E_{\nu_k} A_n F(k,\cdot)\quad(1\le n\le k+1).
\]
For \(n\ge1\) the coefficient \(F_n\) lives on the tail \(k\ge n-1\). Define
\[
 (PF)(k,z)=(B F_0)(k)
               +\sum_{n=1}^{k+1}\eta^{n^2} A_n(k,z)(B_n F_n)(k).
 \tag{5}
\]
This is an orthogonal sum of \(B\), \(\eta^{n^2}B_n\) on the corresponding coefficient spaces, and zero on the remaining orthogonal space. It is self-adjoint, positive semidefinite and fixes constants.

For two sites \((k,z),(l,v)\) its entry divided by \(\nu_l(v)\) is
\[
  B(k,l)+\sum_{n\le\min(k,l)+1}
       \eta^{n^2} B_n(k,l) A_n(k,z) A_n(l,v),
 \tag{6}
\]
where the sum begins at one. By (3) the correction has magnitude at most
\[
       128\left(4\eta+2^L\frac{\eta^4}{1-\eta^5}\right)B(k,l)
                           <0.052 B(k,l).
\]
The geometric sum bound uses the successive squared-index differences at least five from \(n=2\) onward. The numerical inequality is rational at the fixed choice of \(L,\eta\). Thus (5) is a genuine stochastic transition, with each entry positive exactly for \(|k-l|\le L\). No step connects more distant levels.

On the mean-zero level functions, \(B\) has norm at most \(\theta^L<\eta\). On the mean-zero part of the first coefficient space, \(\eta B_1\) has norm at most \(\eta\theta^{L-2}<\eta\). All higher coefficient spaces have norm at most \(\eta^4\). Hence the entire cutoff through multiplier \(\eta\) consists of \(1,Y\). The projection \(E_2\) has infinite rank, so \(\eta^4\) is an eigenvalue of infinite multiplicity and the transition is noncompact. The orthogonal remainder supplied by (4) also gives an infinite-dimensional nullspace.

## 5. The positive-gap identities

Define \(U e_0=1\), and for \(n\ge1\) set
\[
       (Ue_n)(k,z)=d_n\mathbf 1_{\{k\ge n-1\}} A_n(k,z),
                       \qquad d_n=\rho^{-(n-1)/2}.
\]
Read this as zero before the tail, where \(A_n\) is undefined. This is an isometry because the tail has weight \(\rho^{n-1}\) and (4) gives orthogonality on each level. It takes \(f\) to \(Y\). Each coefficient is constant on its own tail, so \(PU=UK\).

We claim \(P M_Y U=UK M_f\). For \(e_0\) this is immediate. For \(n\ge1\), by (4) the only possible nonconstant coefficient spaces of \(M_Y U e_n\) are those with indices \(n+1\) and, when \(n\ge2\), \(n-1\). The level mean equals 1 for \(n=1\) and 0 otherwise. In the \(n+1\) coefficient the nonzero values are \(d_n C\) on levels \(n,n+2,\ldots\), the lower members of the \(E_{n+1}\) pairs. Its pair average is the constant
\[
               \frac{d_n C}{1+\rho}=2^{-1/2}d_{n+1}.
\]
In the \(n-1\) coefficient, when present, the values \(d_n C\) occur on levels \(n-1,n+1,\ldots\), the upper members of the \(E_{n-1}\) pairs. Their pair average is the constant
\[
             \frac{d_n C\rho}{1+\rho}=2^{-1/2}d_{n-1}.
\]
This also holds for \(n=2\) under \(B_1\), whose rightmost \(E_1\) takes the indicated average, after which both remaining factors fix constants. Formula (5) now gives (1) with the prescribed heat multipliers. The identities extend from finite sums by boundedness.

Start a stationary word at its rightmost factor. Each insertion followed by a positive propagation is transported exactly, since \(P^s M_Y U=UK^s M_f\) for \(s\ge1\). At the left end use the isometry on \(1,f\) to take the final inner product. By multilinearity every stationary word on the stated band agrees for all positive integer gaps. The different static fourth moments prove failure when arbitrary coincident insertions are allowed.

## 6. Spatial interpretation and limits

Join all distinct sites in a common level and every pair of sites in adjacent levels by graph edges of length \(a>0\). The path distance between different levels is \(a|k-l|\) and the diameter of a level is \(a\). Thus \(P\) has propagation radius \(La\). Its own undirected support graph, if given edges of length \(a\), has distance \(a\lceil |k-l|/L\rceil\) between different levels. Both metrics have minimum spacing \(a\) and finite balls. In the first metric the ball of radius \(ja\) with \(j\ge1\) about level zero contains between
\[
             \tfrac32(j+1)(j+2)\quad\text{and}\quad 3(j+1)(j+2)
\]
sites, by the count in Section 3. Replace \(j\) by \(Lj\) for the support graph. About a fixed level \(k\) the same quadratic order holds once \(j\ge k+1\), by summing the counts over levels reached.

The number of neighbors at a site is finite but unbounded with its level. Thus a uniform bound on ball size at every center and a given radius fails. In particular the construction cannot be embedded with fixed Euclidean separation and uniformly bounded jump length in any one finite-dimensional Euclidean space. These distinctions matter for the meaning of finite microscopic dimension. Its verification is an exact local graph result with quadratic growth about a fixed root. The [second construction C5](dimension_count_tree.md) achieves uniformly bounded degree by using a tree. The question on an ordinary separated Euclidean lattice remains open here.

The arithmetic constants were chosen for a short positivity proof. The recipe for \(P\) consists of a fixed biased motion on levels, local sign functions, the indicated averages and the channel rates \(\eta^{n^2}\). These rates are calibrated to the cosine heat spectrum. The correspondence is obtained by proving the isometry and multiplication identities on this transition. This example does not derive the continuum from a universal rate law.
