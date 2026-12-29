# The same weighted sites, same spectrum and different minimum dimensions

The dimension test in the [scalar interval theorem](intrinsic_scalar.md) has a consequence for microscopic identifiability. Even when the weights, positive jump support, observed eigenfunction, elementary spacing, complete band, and the **entire discrete spectral operator up to unitary equivalence fixing that band** are fixed, the least smooth dimension can vary. Some arbitrarily close choices of transition admit no smooth realization at all.

**Theorem U.** Fix any integer \(K\ge4\), a positive time unit \(\tau\) and elementary length \(a_0>0\). There is one countably infinite bounded-degree graph, a strictly positive probability mass on it, a bounded real unit probe \(Y\), one positive energy cutoff \(\lambda\), and a norm-continuous family of reversible positive semidefinite stochastic transitions \(P_z\), \(3\le z\le K\), with the following properties.

1. Every transition has the same positive entries **in the sense of support**, and its jumps are bounded by \(8a_0\). The graph and support can be chosen independently of \(K\). The complete spectral band through multiplier \(\eta=e^{-\tau\lambda}\) is exactly \(\langle1,Y\rangle\), with \(P_zY=\eta Y\). The weights and \(Y\) are independent of \(z\). Thus all instantaneous tensors of the measured band agree across the family.
2. All strictly positive-gap words with at most three insertions agree across the family, even at arbitrary gaps. A single equally spaced fourth moment distinguishes the parameter in this family.
3. For integral \(z\), the possible dimensions of smooth closed connected unweighted realizations of **all** positive-gap words and the complete band are exactly the integers \(D\ge z\). For nonintegral \(z\) there is no such realization in any dimension.
4. On any prescribed countable parameter subset \(S\subset[3,K]\), the construction can moreover ensure that the transitions are pairwise unitarily equivalent by unitaries fixing \(1,Y\). In particular take all rational \(z\) in this interval. At each integer, examples with no smooth realization then approach the admitting transition in operator norm with even this spectral information unchanged.

The spectral equivalences in part 4 do not intertwine multiplication by \(Y\). Part 2 detects the difference. The positive spacing, fixed graph degree and graph growth place no bound on the minimum dimension in this family as \(K\) is chosen arbitrarily large. The geometry has exponential graph-ball growth. This gives no Euclidean polynomial-growth construction.

## The interval to be realized

Let \(X\) have the symmetric affine beta law with parameters \(z/2,z/2\) on \([-\sqrt{z+1},\sqrt{z+1}]\). It has variance one. On its orthogonal polynomials put
\[
  Hp=\lambda x p'-\frac{\lambda}{z}(z+1-x^2)p'',
  \qquad E_n=\lambda\big(n+n(n-1)/z\big),\qquad
  b_n(z)=\eta^{\,n+n(n-1)/z}.
\]
The diagonal energies follow by symmetry and triangularity as in Theorem I. Let \(e_n\) be the real orthonormal polynomials with positive leading coefficient, beginning with \(e_0=1,\ e_1=X\). Symmetry and orthogonality give
\[
        Xe_n=c_{n-1} e_{n-1}+c_n e_{n+1},\qquad
                  c_0=1,\qquad 0<c_j\le\sqrt{K+1},
\]
omitting the unavailable term at zero. Each \(c_j(z)\) is continuous by finite Gram–Schmidt and continuous positive definite moment matrices. In particular \(c_1^2=\mathbb E X^4-1=2z/(z+3)\), by beta integration.

The interval has \(k_\pm=z\) and symmetric endpoint coefficients. By Theorem I, when \(z\) is nonintegral no smooth realization exists. For an integer \(z\ge3\), the dimension lower bound is \(z\), and [Theorem B](intrinsic_bundles.md) gives equality using sphere levels and two point caps, with no extra modes through \(\lambda\). Higher dimensions follow by small flat products. The two radial modes are a complete cutoff because \(E_2>\lambda\). It suffices to realize exactly this interval process.

## A common cluster motion

We give the details adapting the [December 26 tree construction C5](../reconstruction_20261226/dimension_count_tree.md). One change is the stronger stationary bias needed to make the same support work for every finite range of parameters. Set
\[
      t=\frac{10^{-4}}{K+1},\quad d=t^2,\quad r=\frac d{1-d},
      \quad \eta=(10t)^8,\quad \lambda=-\tau^{-1}\log\eta,
      \quad M=\frac{4\sqrt{K+1}}{t}.
\]
Clusters are \((h,j)\), where \(h\) is the empty word or a binary word beginning with zero, and \(j\ge1\). The mass is \(v_h p_j\), with \(p_j=(1-d)d^{j-1}\) and normalized word masses determined by \(v_{h0}=rv_h,\ v_{h1}=dv_h\), the latter only for nonempty \(h\). They are summable since \(r+d<1\). Connect consecutive types in a word and connect type-one clusters to their word parent. Call type-one clusters heads. Each head and the tails assigned to it form a group, assigning
\[
             (h,2)\mapsto(h^-,1),\qquad
             (h,j)\mapsto(h0\,1^{j-3},1)\quad(j\ge3),
\]
where the empty word is its own word parent. Also connect each group by a clique. Group size is at most four, and each head has conditional mass \(1-d\) within its group. For a nonempty head the relative tail masses sum to \(d(r+d)+d(1-d)=r\), using the decomposition of its word at the last zero. For the empty head the sum is \(d(1+r)=r\). Let \(E_1^*\) denote group averaging. For \(n\ge2\) let \(E_n^*\) average over vertical pairs of types \(n-1,n\) in each word, extended by zero elsewhere. The star here labels projections, separate from the interval energies \(E_n\).

Let \(D_0\) be the biased tree walk with parent probability \(p_*=(1+2t)^{-2}\) off the root, child probabilities \(p_*\) times the child-to-current mass ratios, and the rest holding. The sum of child ratios is at most \(r+2d<4t^2\). The parent shift \(V\) vanishing at the root satisfies \(\|V\|\le2t\), and \(D_0=I-p_*(I-V)^*(I-V)+p_*\Pi_{\rm root}\). Thus \(D_0\ge0\) as an operator. On the orthogonal complement of constants its norm is at most
\[
                1-p_*(1-2t)^2=\frac{8t}{(1+2t)^2}.
\]
Indeed the Rayleigh bound holds for functions vanishing at the root, and a larger quotient off constants would give a two-dimensional subspace violating it. Put
\[
      D=(1-t)D_0+t E_1^*,\qquad B=D^8,\qquad
      B_1=E_1^*D^6E_1^*,\qquad B_n=E_n^*\quad(n\ge2).
\]
The norm of \(D\) off constants is at most \(9t\). Its holding probability is at least \((1-t)4t/(1+2t)^2\ge t\). Entrywise \(D\ge t E_1^*\) and \(D\ge t E_n^*\) for \(n\ge2\), the latter by comparison of the vertical off-diagonal probabilities \((1-t)p_*\) and \((1-t)p_*d\) with \(t/(1+d)\) and \(td/(1+d)\), and using the holding bound. Consequently, entrywise,
\[
                   B_1\le t^{-2} B,\quad
                   B_n\le t^{-8}B\ (n\ge2),\quad B\ge t^8 I.     \tag{1}
\]
In the middle inequality one can hold for seven of the eight steps.

## Conditional variables and the marked multiplication

At each cluster take \(Y=0,+M,-M\) with probabilities \(1-M^{-2},(2M^2)^{-1},(2M^2)^{-1}\), and three independent fair signs \(\xi,\zeta,Z\) independent of \(Y\). This gives 24 sites with conditional masses fixed across the entire family. Give every pair of distinct sites in a cluster or in adjacent clusters an elementary edge of length \(a_0\). The degree is at most \(23+7\cdot24=191\).

The first label \(A_1=Y\) is present everywhere. Label \(n\ge2\) is present on the types \(n-1,n\), a union \(S_n\) of mass \(s_n=p_{n-1}+p_n\). Put \(S_1\) equal to all clusters and \(s_1=1\). For a cluster of type \(j\) put
\[
            C_j=c_j(z)\frac{\sqrt{s_j s_{j+1}}}{p_j}.
\]
The ratios are \(\sqrt{(1+d)/(1-d)}\) for \(j=1\) and \((1+d)/t\) for \(j\ge2\). Hence \(C_j\le M/2\). At type one take
\[
       A_2=C_1\frac{Y^2-1}{M^2-1}
                    +\sqrt{1-C_1^2/(M^2-1)}\,\xi .
\]
At type \(j\ge2\) take
\[
 A_j=M{\bf1}_{\{Y\ne0\}}\xi,\qquad
 A_{j+1}=M{\bf1}_{\{Y\ne0\}}
        \left((C_j/M)\operatorname{sign}(Y)\xi+
                              \sqrt{1-C_j^2/M^2}\,\zeta\right).
\]
Together with \(1,Z\) the active labels are conditionally orthonormal. Their squares are bounded by \(2M^2\). The conditional multiplication entries of \(Y\) between nonconstant labels are exactly
\[
              \mathbb E(Y A_n A_m\mid h,j)
                         =C_j\,{\bf1}_{\{\{n,m\}=\{j,j+1\}\}}.   \tag{2}
\]
Here absent labels are zero. At type one use \(\mathbb E Y^4=M^2\) and symmetry. At higher types the mixed entry uses \(\mathbb E|Y|=1/M\) and the sign covariance. All entries between \(Z\) and \(Y\) times any active label vanish.

If a nonempty countable comparison set \(S\) is specified, divide the clusters into countably many infinite subsets indexed by \((q,n)\in S\times\{2,3,\ldots\}\), and let \(b_*(h,j)=b_n(q)\) on the corresponding subset. Otherwise take \(b_*=0\). This extra channel is fixed across all parameters.

## The actual transition

Write \(F_0,F_n,F_Z\) for conditional coefficients against \(1,A_n,Z\), respectively. Define
\[
     P_z F=B F_0+\sum_{n\ge1} b_n(z) A_n B_n F_n
                                    +Z b_* F_Z.                \tag{3}
\]
The conditional orthogonal splitting gives a self-adjoint positive semidefinite operator fixing constants. Equation (1) and the label bounds show that after dividing an entry by the destination conditional probability, the absolute difference from \(B(x,y)\) is at most \(B(x,y)\) times
\[
  2M^2\left(t^{-2}\eta+t^{-8}\frac{\eta^2}{1-\eta}\right)
                       +t^{-8}\eta^2
  \ \le\ 32(K+1)(10^8t^4+2\cdot10^{16}t^6)+10^{16}t^8 <1.    \tag{4}
\]
Thus the matrices are stochastic and the support is exactly that of \(B\) expanded to each pair of conditional sites, independently of \(z,K,S\). The jump bound follows. Off constants \(B\) has norm at most \((9t)^8<\eta\). The first channel has the simple top eigenvalue \(\eta\), with norm on the remainder at most \(\eta(9t)^6\). All other channels have norm at most \(\eta^2\). This proves the complete cutoff.

Define \(Ue_0=1\), \(Ue_n=s_n^{-1/2}{\bf1}_{S_n} A_n\). This is an isometry, with \(P_zU=Ue^{-\tau H}\). For multiplication, the type-\(j\) indicator has \(E_j^*\)-average \(p_j/s_j\) on \(S_j\) and \(E_{j+1}^*\)-average \(p_j/s_{j+1}\) on \(S_{j+1}\), also for \(j=1\) by the group identity. In the first channel the inner \(E_1^*\) already makes the required constant. Therefore (2) gives the upward and downward coefficients
\[
   \frac{C_j p_j}{\sqrt{s_j}s_{j+1}}=\frac{c_j}{\sqrt{s_{j+1}}},
   \qquad
   \frac{C_j p_j}{\sqrt{s_{j+1}}s_j}=\frac{c_j}{\sqrt{s_j}}
\]
before multiplication by the respective heat rates. The constant term comes only from \(Y Ue_1\) with value one. The extra \(Z\) coefficient is zero. Hence
\[
                       P_z M_Y U=Ue^{-\tau H} M_X .
\]
This proves agreement of every positive-gap word by successive propagation. The symmetries and eigenvalue give agreement through three insertions across the family, with unit insertions reducing to shorter words. With four \(Y\)'s at unit gaps the answer is
\[
          \eta^2\left(1+\frac{2z}{z+3}\,\eta^{\,2+2/z}\right),
\]
strictly increasing in \(z\). Thus one statistic separates this family, without a claim that it rules out arbitrary other interval laws.

Finally, in the orthogonal channel decomposition of (3) the first two blocks \(B,\eta B_1\) are common. For \(n\ge2\) each \(B_n\) on its coefficient space is a projection of infinite rank and nullity. The extra diagonal channel already contains every value \(b_n(q)\) with \(q\in S,\ n\ge2\), each with countably infinite multiplicity. For parameters in \(S\) the remaining blocks therefore have identical diagonal spectral lists with multiplicities, including their infinite kernels. Matching orthonormal bases there and using the identity on the first two blocks gives the claimed unitaries. On the fixed weighted sites the matrices also depend continuously in operator norm on all real \(z\in[3,K]\). Each finite set of active channels depends continuously, by the formulas and the finitely many relevant types for each \(n\ge2\). The tail operator norm beyond \(n=N\) is at most \(\eta^{N+1}\), uniformly. This proves Theorem U.

The choice of the cutoff rate and stationary weights can depend on the requested finite range \(K\). One may cover arbitrarily large ranges on the **same unweighted graph and the same jump support** using these different weights. A common stationary probability and a common observed eigenvalue for an unbounded range are not asserted.
