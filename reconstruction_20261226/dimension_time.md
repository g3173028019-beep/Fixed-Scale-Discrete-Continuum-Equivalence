# Exact locality at one heat step

This extends the [graph covering results](dimension.md) in two directions. A sharp bound on movement forces an entire four-coordinate transition law, determines the possible grid spacings and fixes exactly when the next delayed moments fail. Allowing wider but still finite jumps gives a construction for every fixed spectral cutoff and every fixed insertion count, with arbitrary integer waiting times. The higher-dimensional and tree examples retain these comparisons. All operators below are finite stochastic matrices on the discrete side.

For the higher-order obstruction and the distinction between an optimal single row and an optimal whole chain see [X8–X11](dimension_jump.md).

## 1. The sharp coordinate jump bound and its equality case

Take the square four-torus of radius \(R\) in each circle, \(\lambda=R^{-2}\), a fixed \(\tau>0\), and \(m=e^{-\tau\lambda}\). Retain the **complete** heat band of multipliers at least \(m^2\), the same 33-dimensional space as in [X2](dimension.md). Compare with a finite transition \(P\), reversible for a strictly positive probability. Require a unital orthogonal equivalence intertwining the entire band, and equality of stationary correlations through four insertions with arbitrary nonnegative integer gaps. For instance two simultaneous factors at each end of a gap give \(\langle fg,P^s(hk)\rangle\). The proof below only needs the static moments and gaps 1 and 2 between such pairs for necessity.

Write \(u_j\) for the four complex phases identified by the first eigenspace and the fourth norm, unique up to permutation, conjugations and constant phases as in X2. For a jump from \(x\) to \(y\), let
\[
 d_j(x,y)=1-\operatorname{Re}(\overline{u_j(x)}u_j(y)),
 \qquad b(m)=\tfrac12(1-m)(m^2+2m+3).
\]
This is displacement in each **recovered** circle, not a postulated site coordinate. Assume \(0<b(m)\le1/2\), a long-wavelength regime including every grid size \(M\ge6\) below.

**Theorem X6.** At every site, for each axis, the maximum \(d_j\) among positive jumps is at least \(b(m)\). Subject to the upper bound \(d_j\le b(m)\) for every such jump, equivalence holds **if and only if** all of the following hold.

1. There is an integer \(M\ge6\) with \(b(m)=1-\cos(2\pi/M)\).
2. There is a surjection onto \(B_M=(\mathbb Z/M)^4\) on which the projected step in **every row** consists of independent signed coordinate increments. In each coordinate the probabilities of \(0,+1,-1\) are
\[
        1-p,\quad p/2,\quad p/2,\qquad
              p=\frac{2}{m^2+2m+3}.
 \tag{1}
\]
3. On the orthogonal complement of the functions pulled back from \(B_M\), all eigenvalues of \(P\) are strictly below \(m^2\).

The surjection is recovered from the phase values up to the grid symmetries and translations. Every row therefore has at least 81 positive entries, one per distinct projected destination, and the bound is attained on the base itself. Every such model agrees through **five** insertions at all integer waits, and **fails at six**. No independence assumption about the microscopic steps is used in deriving this conclusion.

**Proof.** For any two retained characters with product of frequency \(v\), the transported product \(f\) has norm one. The data at gaps \(0,1,2\) give \(\langle f,P^s f\rangle=m^{s|v|^2}\). Expanding \(\|(P-m^{|v|^2})f\|^2\) proves that this product is an actual eigenfunction, even for frequencies outside the observed cutoff. Every signed mixed pair in the band is itself a product of the transported phases, by the static fourth norm. In particular \(P u_j=m u_j\), \(P u_j^2=m^4 u_j^2\). In a fixed row the random variable \(d=d_j(x,Y)\) satisfies
\[
             \mathbb E d=1-m,\qquad
             \mathbb E d^2=1-2m+(1+m^4)/2 .
\]
Their ratio \(\mathbb E d^2/\mathbb E d=b(m)\) is a weighted mean over the positive \(d\)'s. Thus the maximum is at least \(b(m)\). Under the stated upper bound every change has exactly this size. This uses the circle case of [the earlier bound C2](../intrinsic_moments_20261216/curved_graph.md), here derived for a square that is **outside** the retained band.

Put \(\theta=\arccos(1-b(m))\). The phase ratios are now \(e^{i\theta s_j}\) with \(s_j=0,\pm1\). The first moment forces the marginal (1) by its real and imaginary parts. Each \(v\in\{-1,0,1\}^4\) is a sum of two retained frequencies by splitting its support into pieces of size at most two. The eigenfunction conclusion for their product gives
\[
                \mathbb E_x e^{i\theta v\cdot s}
                      =m^{|v|^2}=\prod_j m^{|v_j|}.
\]
These 81 values determine the joint law of \(s\). In one coordinate the matrix \((e^{i\theta vs})_{v,s=-1}^1\) is invertible by the Vandermonde formula at three distinct points, and in four it is its tensor power. The product of the four marginals has exactly the displayed values, proving independence.

The eigenvalue 1 is simple by the complete band, so the finite reversible chain is connected. All 81 patterns have positive probability. Iterating a single positive axis change shows \(e^{i\theta}\) has finite order \(M\). Normalize the phases at a common site. They then give an onto exponent map modulo \(M\), with \(\theta=2\pi k/M\), \(1\le k\le M/6\), \((k,M)=1\). The pushforward of the stationary law is uniform by uniqueness for the irreducible base product walk. If \(k>1\), the pullback of the ordinary first grid character has multiplier \(1-p(1-\cos(2\pi/M))>m\), contradicting completeness. Thus \(k=1\). Every observed function is a pullback and the orthogonal complement to all pullbacks is invariant by reversibility, proving the necessity of 3.

**Sufficiency and the next failure.** For \(\theta=2\pi/M\) the single-coordinate multipliers are
\[
                    r_\ell=1-p(1-\cos(\ell\theta)).
\]
The equation for \(b(m)\) gives \(r_1=m\) and \(r_2=m^4\) by \(1-\cos(2\theta)=2b(m)(2-b(m))\). Since \(b(m)\le1/2\), the identity \(2b(m)=3-m-m^2-m^3\) gives \(m>1/2\), hence \(p<1/2\). All \(r_\ell\) are positive and decrease with least absolute residue. Thus the entire base cutoff consists precisely of the 33 required characters. Their second and fourth moments agree by exact grid averaging.

Every product of two retained characters has all coordinate frequencies of magnitude at most two. The transition therefore acts on it exactly as heat. Split a word of at most five insertions into two halves of at most two, with a central factor for odd lengths, using reversibility. Every half propagates with the right multipliers for arbitrary waits. The final integral is exact since no coordinate in a product of five factors can have magnitude \(M\) or more. This proves sufficiency including five insertions. In contrast,
\[
 r_3-m^9=(1-m)^3(1+m)^2(1+m^2)(1+m+m^2)>0
\]
by the triple-angle formula and (1). The autocorrelation of \(u_1^3\) across one step is thus wrong. It uses three simultaneous insertions on each side, proving failure at six. \(\square\)

In particular the exact maximum jump in product geodesic distance in the equality case is \(2R\theta\), because every simultaneous four-axis pattern occurs. For any chosen \(M\ge6\) and \(a>0\), one may take \(\lambda=4a^{-2}\sin^2(\pi/M)\), solve the strictly decreasing cubic \(b(m)=1-\cos(2\pi/M)\) on \(0<m<1\), then take \(\tau=-\log(m)/\lambda\). These are positive finite numbers. The criterion also applies in the opposite direction when \(R,\tau\) are specified.

## 2. Spatially local lifts of the sharp rule

For a graph covering in [X2](dimension.md), let \(T_i\) be the positive steps and \(U_i f=f\circ T_i\). Write \(H\) for the underlying graph generator with edge length \(a\), and set
\[
 \gamma_*=\inf_{\substack{f\ne0\\f\perp\text{all pullbacks}}}
          \frac{a^2\langle f,Hf\rangle}{\|f\|^2}
\]
with \(+\infty\) on the base itself. For the \(p\) in (1) put \(A_i=(1-p)I+p(U_i+U_i^{-1})/2\). Take \(P\) to be the average over the 24 orders of the product \(A_1A_2A_3A_4\). It is stochastic and symmetric because every inverse order appears. Every transition travels at most four elementary graph edges. On the base it is exactly the law of X6. In each row the probability along any particular oriented graph edge is at least \(p(1-p)^3/2>p/16\) by the pattern moving only on that axis. Comparing Dirichlet forms gives
\[
                  I-P\ \ge\ (p/16)a^2 H.
\]
Since \(1-m^2<2p(1-\cos(2\pi/M))=p a^2\lambda\), condition 3 of X6 follows from
\[
                             \gamma_*>16a^2\lambda .
\]
For [X4](dimension.md) it suffices to take \(M>3\pi kLh\), still divisible by \(2k\). For [X5](dimension.md) take \(M>6\pi L\), still divisible by the order of the auxiliary group. These choices follow from the respective lower bounds \(8/(k^2L^2h^2)\) and \(2/L^2\). The lifted stochastic operator need not be assumed positive semidefinite. The next construction provides that extra condition while permitting more displacements.

## 3. A local positive realization for every finite order and cutoff

**Theorem X7.** Fix any \(a>0\), any integer \(B\ge2\), and any integer \(q\ge2\). There are a positive \(\sigma\) and integer \(S\), depending only on \(B,q\), with the following property. On any one sufficiently large grid \(B_M\) there is a symmetric positive semidefinite stochastic transition with jumps of at most \(8S\) elementary edges. It agrees exactly with the square four-torus for

* the complete spectral cutoff \(\lambda |v|^2\le B\lambda\), where \(\lambda=4a^{-2}\sin^2(\pi/M)\),
* the actual heat step at \(\tau=\sigma^2a^2\) on that band,
* all stationary words through \(2q+1\) insertions on that band, with **arbitrary** nonnegative integer gaps.

The same holds on any covering with \(\gamma_*\ge g>0\), with a further lower bound on \(M\) depending on \(g\). In particular this works for all the specified spatial alternatives in X4 and X5. No upper bound on the desired wavelength relative to the maximum jump is required. The shortest retained spectral wavelength is at least \(2\pi/\sqrt{B\lambda}\ge Ma/\sqrt B\). All choices and equalities concern one finite grid.

The construction uses a calibrated finite set of one-dimensional probabilities, not extended spectral projections. Its parameter \(\tau/a^2\) is chosen with the observation order. It does not prove existence at every prescribed value of that ratio. The comparison map remains intrinsic: the first eigenspace and fourth norm recover the phases as in X2, and every retained character is a product along a path of coordinate increments inside the frequency ball. Successive quadratic identities with the unit recover those products. In the four-dimensional smooth class, the same first and mixed levels give the metric conclusion of X2.

### Positive interpolation on a bounded set of integer jumps

Put \(D=\lfloor\sqrt B\rfloor\), \(d=qD\), \(\phi=\pi/M\) and
\[
                     u=\exp(-2\sigma^2\sin^2\phi).
\]
We first construct a symmetric integer random variable \(J\) supported in \([-S,S]\), with positive probabilities at 0 and at both unit steps, such that
\[
             r_\ell=\mathbb E\cos(2\ell\phi J)=u^{\ell^2}
                    \quad(0\le\ell\le d).
 \tag{2}
\]
Let \(G\) be a standard real Gaussian. The right side of (2) is \(\mathbb E\cos(2\ell\sigma\sin\phi\,G)\), by the elementary Gaussian characteristic function. Because \(\cos(2\ell t)\) is a polynomial of degree \(\ell\) in \(\sin^2 t\), it suffices to match the powers through \(d\) of
\[
            Y_J=\left(\frac{\sin(\phi J)}{\sigma\sin\phi}\right)^2,
        \qquad Y_G=\left(\frac{\sin(\sigma\sin\phi\,G)}{\sigma\sin\phi}\right)^2 .
\]
These are finitely many exact numbers. In particular all moments of \(Y_G\) here can be evaluated by the same finite cosine identities.

We give explicit bounds establishing positivity. Let \(y_1<\dots<y_{d+1}\) be the positive roots of the monic polynomial of degree \(d+1\) orthogonal to all lower degrees for the probability law of \(G^2\). It exists by positive definiteness of the moment form. All these roots exist and are simple: otherwise multiplying the polynomial by the product of its distinct sign-changing factors on \((0,\infty)\) gives a nonzero constant-sign integrand paired against a lower degree. Integrating the Lagrange cardinal polynomials at these nodes gives weights \(\alpha_i\) which are exact through degree \(2d+1\), by polynomial division and orthogonality. Integrating the squares of those same cardinal polynomials proves each \(\alpha_i>0\). In particular, with \(V_{ki}=y_i^k\) for \(0\le k\le d\),
\[
                      V\alpha=(\mathbb E G^{2k})_{k=0}^d .
\]
Use the maximum vector norm and the corresponding matrix row-sum norm. Define
\[
 C=\max(1,\|V^{-1}\|_\infty),\quad
 \varepsilon=\min_i\alpha_i/(16C),\quad
 \eta=\varepsilon/2,\quad
 x_i=\sqrt{y_i},\quad T=2+\max_i x_i,\quad
 A=2d(d+1)T^{2d-1}.
\]
Choose one \(\sigma\ge2\) with
\[
 \sigma x_1\ge3,\qquad
 \sigma(x_{i+1}-x_i)\ge2,\qquad
 A/(2\sigma)\le\varepsilon/2 .
\]
Round \(\sigma x_i\) to its nearest integer \(s_i\) and take \(S=\lceil\sigma T\rceil\). These integers are distinct and exceed one. Require \(M>4S\) and
\[
   A(2/3)T^3\sigma^2\phi^2\le\varepsilon/2,
      \qquad (d/3)\sigma^2\phi^2(2d+1)!!\le\varepsilon .
 \tag{3}
\]
All of these inequalities are explicit.

Define the matrix \(W_{ki}=[\sin(s_i\phi)/(\sigma\sin\phi)]^{2k}\) and the vector \(b_k=\mathbb E Y_G^k\). The elementary inequalities \(|\sin t-t|\le |t|^3/6\), \(\sin\phi\ge\phi/2\), \(|\sin(s\phi)|\le s\sin\phi\) for integer \(s\ge1\) give
\[
 \left|\frac{\sin(s_i\phi)}{\sigma\sin\phi}-x_i\right|
 \le\frac1{2\sigma}+\frac23 T^3\sigma^2\phi^2 .
\]
Indeed the sine difference from \(s_i\sin\phi\) is bounded by \((s_i^3+s_i)\phi^3/6\). The arguments of the resulting powers are bounded by \(T\), so the mean value inequality and (3) give \(\|W-V\|_\infty\le\varepsilon\). The same power inequality with \(|\sin t|\le|t|\) gives
\[
       |b_k-\mathbb E G^{2k}|
          \le (k/3)\sigma^2\phi^2\mathbb E |G|^{2k+2}
          \le\varepsilon .
\]
Here \(\mathbb E G^{2k+2}=(2k+1)!!\) by integration by parts. Since \(C\varepsilon\le1/16\), \(W\) is invertible with \(\|W^{-1}\|_\infty\le2C\).

Assign mass \(\eta\) at 0 and total mass \(\eta\) at the pair \(\pm1\). Solve for the total masses \(\beta_i\) at \(\pm s_i\) by the exact system
\[
       W\beta=b-\eta\,v(0)-\eta\,v(1),\qquad
       v(s)_k=\left(\frac{\sin(s\phi)}{\sigma\sin\phi}\right)^{2k},
        \quad v(s)_0=1 .
\]
Both subtracted columns have norm 1. Therefore
\[
             \|\beta-\alpha\|_\infty
        \le 2C(\varepsilon+2\eta+\varepsilon)
        =6C\varepsilon<\min_i\alpha_i .
\]
All masses are positive, and the constant equation normalizes their sum. Split each nonzero pair equally to obtain \(J\). This proves (2) exactly. The conservative bounds in (3) are only sufficient. One can directly solve a much smaller candidate system and certify positivity instead.

### Excluding unobserved frequencies and hidden sheets

Take an integer \(J_0>\max(d,\pi\sigma\sqrt{B/(4\eta)})\). In addition to the earlier requirements impose
\[
 M>2J_0 S,\qquad M>(2q+1)D,\qquad
     2B\sigma^2\pi^2/M^2<2\eta .
 \tag{4}
\]
For a least absolute residue \(D+1\le|\ell|\le J_0\), all possible arguments \(2\phi|\ell||J|\) are at most \(\pi\). Hence \(r_\ell\le r_{D+1}=u^{(D+1)^2}<u^B\), since \(D+1\le d\). For \(|\ell|\ge J_0\), the unit jumps alone yield
\[
       1-r_\ell\ge2\eta\sin^2(\pi|\ell|/M)
        \ge8\eta\ell^2/M^2
        >2B\sigma^2\pi^2/M^2\ge1-u^B.
\]
The atom at zero gives \(r_\ell\ge2\eta-1>-u^B\) by (4). Thus \(|r_\ell|<u^B\) for every omitted one-coordinate frequency.

With the permutations of Section 2 set \(K_i=\mathbb E U_i^J\), \(Q=K_1K_2K_3K_4\), \(P=Q^*Q\). All eight factors are stochastic and preserve uniform measure. The operator \(P\) is symmetric and positive semidefinite, with jumps of at most \(8Sa\) in graph distance and at most \((2d+5)^8\) possible outcomes per row. On the base it has multiplier \(\prod_i r_{v_i}^2\). Consequently on the frequency box \([-d,d]^4\) it agrees with heat, since \(u^2=e^{-\tau\lambda}\). Frequencies of squared norm greater than \(B\) either have a coordinate beyond \(D\), hence multiplier strictly below \(u^{2B}\) by the preceding bounds, or have the exact multiplier \(u^{2|v|^2}<u^{2B}\).

On a covering, each elementary oriented edge receives probability at least \(\eta^8\) by taking one of its two factor occurrences as a unit step and all other steps zero. Thus \(I-P\ge\eta^8 a^2 H\). For \(\gamma_*\ge g\) impose the last explicit inequality
\[
                        4B\sigma^2\pi^2/M^2<\eta^8 g .
 \tag{5}
\]
Then all multipliers on the orthogonal complement of pullbacks are below \(u^{2B}\), since \(1-u^{2B}\le4B\sigma^2\pi^2/M^2\). The divisibility requirements of X4 and X5 are compatible with (3)–(5) because their indicated gap bounds are independent of \(M\).

### All the waits at the prescribed insertion count

Split any word into two halves of length at most \(q\), with one central factor if needed. Each half uses frequencies of coordinate magnitude at most \(qD=d\), and the exact heat multipliers on that box work for every power. The central inner product, including a possible middle factor, is exact by grid averaging since \(M>(2q+1)D\). Uniform fiber sizes and the intertwining on all pullbacks give the same statements on the coverings. This proves X7. \(\square\)

The construction meets an arbitrary **fixed** moment order with a single finite, spatially local model. No such model handles every insertion count on a nonconstant continuum band. Ordinary powers already force unbounded rank as explained in [the time-moment note](time_moments.md). The special rule in X6 gives both a sharp locality test and the first exact point of failure in that constrained class.

## 4. A finite 89-mode example with a fifth growth direction

The bounds in X7 can be greatly reduced by checking the interpolation directly. Use the ordinary grid and, separately, the alternating two-layer graph of [X4](dimension.md) with
\[
 M=4096,\quad k=1,\quad h=64,\qquad
 B=4,\quad q=3,\quad D=2,\quad d=6.
\]
Take \(\lambda=4a^{-2}\sin^2(\pi/M)\), \(u=1-32/M^2\), and \(\tau=-2\log(u)/\lambda\), approximately \(1.62114a^2\). Both graphs give exact agreement with the same continuum through seven insertions and all integer waits. Their jumps are bounded by \(48a\) and the shortest retained wavelength exceeds \(2048a\). The alternating graph is within the explicit distance factors of X4 of a five-cycle product. Each of its 64 distinct sites over a base site has the same retained evaluation.

**Exact finite rule.** Let \(x_s=\cos(2\pi s/M)\), \(0\le s\le6\). On polynomials of degree at most six define the functional
\[
 \mathcal L(X^j)=2^{-j}\sum_{i=0}^j {j\choose i}u^{(j-2i)^2}.
\]
Take \(w_s\) to be \(\mathcal L\) applied to the Lagrange cardinal polynomial at \(x_s\) for these seven nodes. This formula uses only algebraic numbers. Equivalently \(\mathcal L\) averages powers of the cosine of a centered Gaussian angle of variance \(-2\log u\). The cosine multiple-angle polynomials imply
\[
 r_j=\sum_{s=0}^6 w_s\cos(2\pi js/M)=u^{j^2}\quad (0\le j\le6).
\]
Use mass \(w_0\) at zero and split \(w_s\) equally across \(\pm s\) for \(s>0\). Take \(K_i,Q,P=Q^*Q\) as in Section 3.

The [integer-interval verification](dimension_checks.py) certifies
\[
 \begin{gathered}
    w_s>10^{-5},\qquad w_0w_1>1/7,\qquad
    r_j>1/500\quad (0\le j\le M/2),\\
    r_j<u^4\quad (3\le j\le M/2),\qquad
    1.7\cdot10^{-36}<r_7-u^{49}<1.8\cdot10^{-36}.
 \end{gathered}
\]
Thus the base cutoff has exactly \(1+8+24+32+24=89\) modes. The seven-insertion assertion follows from the half-word proof in Section 3. A product of frequencies \(2,2,2,1\) on one axis has one-step autocorrelation \(r_7^2\) instead of \(u^{98}\), so eight insertions already fail. The strict inequality would be missed by ordinary double precision.

**The hidden spectral gap.** Here the elementary positive generators have \(T_i^M=I\), since \(h\mid M\), so all the \(K_i\) are positive semidefinite contractions by the bound on \(r_j\). In the following proof put \(e_i(f)=\|U_i f-f\|^2\), \(E_*(f)=\sum_i e_i(f)\). The word \(+1,+2,-1,-2\) acts as a unit fiber step, with sign determined by the parity of \(b_1\). On functions of zero mean in every fiber its difference from the identity has norm at least \(2\sin(\pi/h)\|f\|\). Telescoping the word bounds this norm by \(2\sqrt{e_1(f)}+2\sqrt{e_2(f)}\). Thus
\[
                  E_*(f)\ge\tfrac12\sin^2(\pi/h)\|f\|^2 .
\]
Order the four factors as they act on \(f\), so \(f_1=f,\ f_{j+1}=K_{i_j}f_j,\ f_5=Qf\). Let \(\delta_j=\|f_j\|^2-\|f_{j+1}\|^2\). Since \(0\le K_i\le I\), one has \(\|f_j-f_{j+1}\|^2\le\delta_j\). Furthermore each oriented unit step has probability at least \(w_0w_1\) in \(K_i^2\), giving \(\delta_j\ge w_0 w_1 e_{i_j}(f_j)\). Therefore
\[
 \sqrt{e_{i_j}(f)}
       \le\sqrt{7\delta_j}+2\sum_{t<j}\sqrt{\delta_t}.
\]
Squaring by Cauchy–Schwarz and summing gives
\[
 E_*(f)\le \sum_{j=1}^4(7+4(j-1))\sum_t\delta_t
         =52\langle f,(I-P)f\rangle .
\]
Consequently the gap on the hidden space is at least \(\sin^2(\pi/h)/104>1-u^8\), as checked in the same script. This verifies the entire cutoff on the alternating graph. The argument uses the actual operator of the local walk without forming the large transition matrix.

**Verification method.** Run `python dimension_checks.py` from this directory. The script encloses all cosines of the dyadic grid by half-angle square roots, using integer square roots and outward rounding at 140 decimal places. It evaluates the cardinal weights by interval arithmetic against exact rational moments and checks every one-dimensional multiplier through the Nyquist frequency. The identities at frequencies 0 through 6 follow analytically from interpolation. Their interval checks are consistency checks. The graph gap proof is analytic with its final scalar inequality certified by intervals.
