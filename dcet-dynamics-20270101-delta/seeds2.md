# A single forward scalar detects stable displacement too

Let \(T\) be an Anosov diffeomorphism of a closed connected manifold \(M\) of positive dimension. Forward trajectories can become exponentially indistinguishable without ever meeting. Here a first test confines the competitor to stable leaves. A second measures exponentially small displacement along those leaves. Both use one forward sum.

## H1. The inverse

Fix a smooth embedding \(\iota:M\to\mathbb R^p\) and a Riemannian background metric. Take
\[
 f=f_0+\sum_{\alpha\in\mathbb N_0^p}e^{-|\alpha|_1^2}\xi_\alpha\iota^\alpha,
 \qquad W_{\lambda,T}(x)=\sum_{j\ge0}\lambda^j f(T^j x).
\]
Here \(f_0\) is smooth and the real \(\xi_\alpha\) are independent standard normals. The perturbation is almost surely the restriction of an entire function, as in [E1](seed.md). It is analytic for an analytic embedding. The law is independent of \(T\).

Choose strict exponential bounds, for \(n\ge0\), with \(b,s>0\),
\[
 \|DT^{-n}|_{E^u}\|\le C e^{-bn},\quad
 \|DT^n|_{E^s}\|\le C e^{-sn},\qquad
 \operatorname{Lip}(T^{\pm n})\le C e^{B_\pm n}.
\]
Write \(a=-\log\lambda\), and require \(0<a<b\). Take \(B_+>b\).

**Theorem H.** Suppose \(T\) is \(C^r\), with integer \(r\) satisfying
\[
                   rb>\max\{B_+,\,a+B_-\}.                     \tag{H1}
\]
Almost surely, simultaneously for every admissible discount, \(W=W_{\lambda,T}\) is nowhere differentiable. For every \(C^r\) self-map \(S\) of \(M\) and \(0<\mu<1\),
\[
 W-\mu W\circ S\in C^r
 \quad\Longleftrightarrow\quad
    (\mu,S)=(\lambda^m,T^m)\quad\text{for an integer }m\ge1 .     \tag{H2}
\]
One sample works simultaneously for all sources in **any prescribed countable union of families of finite upper box dimension in the uniform map metric**. This includes countably many smooth finite-dimensional parameter families by compact exhaustion. The competitors need no such family restriction, invertibility, rank assumption or proximity to the source.

For smooth Anosov maps the smooth residual test recovers the discount as the largest admissible \(\mu\) and the actual map at that value. It uses only the scalar modulo smooth functions and the smooth structure. Equality of two such scalar classes under a smooth change of coordinates implies conjugacy in the given time direction, by applying (H2) on each side. Each realization must satisfy the inverse property for its own source. Finite-order versions use \(C^r\) coordinate changes.

The bound (H1) is sufficient. For equal absolute rates \(B_+,B_-,b\) up to arbitrarily small slack, two derivatives suffice. Even on the two-torus, the first derivative test can fail. For a linear hyperbolic automorphism of expanding modulus \(\rho\) and contracting modulus \(\rho^{-1}\), put \(Sx=Tx+v\) with \(v\ne0\) a sufficiently small stable vector. At \(\mu=\lambda\) the derivative of the difference of the matched time-\(j\) seed terms is \(O(\rho^j\rho^{-j})\) before discount by the mean-value theorem on \(Df\). Uniform summability after discount gives a \(C^1\) residual, as in [January chapter 8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/weierstrass.md).

## H2. Hyperbolic estimates and uniform conventions

We use the local stable manifold theorem and shadowing, for example [Cooper, Theorems 2.6 and 4.2](https://math.uchicago.edu/~may/REU2021/REUPapers/Cooper.pdf). Small plaques contract at the stated rates in their contracting direction by integrating along short intrinsic arcs. Their intrinsic and ambient distances are uniformly comparable. There is a radius \(\delta_0>0\) such that if \(d_i=d(T^i y,T^i z)\le\delta_0\) for \(0\le i\le n\), then
\[
       d_i\le C\big(e^{-si}d_0+e^{-b(n-i)}d_n\big).              \tag{H3}
\]
Intersect the local stable plaque of \(y\) with the local unstable plaque of \(z\). Uniformly transverse tangent cones give distances of the intersection from both points at most \(C d_0\) by the graph contraction argument. Up to time \(n\) the intersection remains within \(C d_0+\delta_0\) of the orbit of \(z\), also at negative times by unstable contraction. Choose \(\delta_0\) small enough for the plaque criterion. At time \(n\) its distance from \(T^n z\) is at most \(d_n+C e^{-sn}d_0\), and backward contraction gives (H3). Forward closeness forever gives the pure stable bound.

Points \(x_0\) asymptotic in forward time to a periodic orbit are dense without transitivity. Follow an arbitrary orbit until a sufficiently close return to a previous state and repeat the intervening segment forever. Compactness supplies arbitrarily small jump errors. A bi-infinite tracer with unchanged prescribed past starts as close as desired to the given point. A periodic tracer of the repeated segment exists by shadowing and expansivity. Their future orbits after the join stay uniformly close, so (H3) gives exponential approach.

Use countably many classes with strict rational bounds, compact discount intervals inside \(0<a<b\), bounded \(C^r\) norms, positive lower bounds on relevant radii and upper bounds on the constants. On these ranges
\[
 |W_{\lambda,T}(y)-W_{\lambda,T}(z)|\le C\|f\|_{C^1}d(y,z)^{a/B_+}.
                                                                    \tag{H4}
\]
Split at \(\log(1/d(y,z))/B_+\). Sources within \(e^{-QN}\) uniformly have their \(i\)-th iterates within \(C e^{B_+ i-QN}\) by telescoping. At fixed discount their sums differ by \(O(\|f\|_{C^1} e^{-a QN/B_+})\). Varying the discount costs a bounded Lipschitz factor times \(\|f\|_\infty\). A source and discount mesh \(e^{-QN}\) with \(Q\) arbitrarily large and fixed has \(O(e^{C_Q N})\) cells on each finite upper box class.

## H3. First test

Already a Lipschitz residual implies
\[
 \mu=\lambda^m,\qquad
 \sup_x d(T^{N-m} Sx,T^N x)\longrightarrow0 .                     \tag{H5}
\]
For this step \(rb>B_+\) suffices. Adapt [the two-path rank lemma E2](seed.md). That lemma uses only its diameter hypotheses, fixed short-period exclusions and a Lipschitz bound on \(T\). The fixed sets of all iterates here are finite by expansivity.

Fix a small discrepancy \(\delta>0\). For compatible discounts fix \(m\ge1\) and suppose some \(x\) gives discrepancy greater than \(\delta\) at depth \(N\). For incompatible discounts take compact ranges separated from all resonances, call every \(x\) a witness and use \(m=0\) only in time indices. At \(T^N x\) take a small closed unstable disk \(V\) of diameter bounded below and less than \(\epsilon/32\), with \(0<\epsilon<\delta/8\) small compared to \(\delta_0\). Put \(g=T^{-N}|_V\). Its intermediate images have diameters \(O(e^{-b(N-i)})\).

If \(T^i Sg(V)\) has diameter below \(\epsilon\) for all \(0\le i\le N-m\), comparison (H3) and \(\operatorname{diam}Sg(V)=O(e^{-bN})\) give the same diameter bounds for this second path through \(N-m\), and up to \(N\) by finitely many extra steps. At resonance the discrepancy on the whole disk is at least \(\delta/2\). Apply E2 at \(n=N\) with \(A_0=g,B_0=Sg,c=\mu\). Otherwise take the first \(n\le N-m\) at which \(T^n Sg(V)\) reaches diameter \(\epsilon\). Its diameter is at most \(\operatorname{Lip}(T)\epsilon\) for large \(N\), so (H3) gives the bounds through \(n\). Exchange paths and use \(c=1/\mu\). At resonance the opposite path at \(n+m\) has diameter \(<\epsilon/32\), giving E2's small-diameter alternative. Thus some \(K\) increments of the residual on \(g(V)\) have covariance at least \(c_K\lambda^{2N} I_K\). The exchanged case uses \(\mu\lambda^n\ge\mu\lambda^N\).


Partition the deterministic witnesses \((T,S,\lambda,\mu,x)\) at this depth using the source mesh, \(x\) and both discounts at mesh \(e^{-QN}\), and the degree \(r-1\) jets of \(\iota\circ S\) at \(x\) quantized to that mesh in a common finite atlas. Taylor's theorem gives differences \(O(e^{-rbN})\) between competitor values throughout the representative disk \(g(V)\), since its distance from both centers is \(O(e^{-bN})\). The cell count is \(O(e^{C_1 N})\) with \(C_1\) independent of \(K\). Choose an actual representative per nonempty cell before drawing the seed. By (H4), on bounded seed and residual norm classes, existence of a Lipschitz residual in that cell forces the representative increments into a box of radius \(C e^{-(a_{\rm rep}+\tau)N}\) for some uniform \(\tau>0\). Here \(b>a\) and \(rb\,a/B_+>a\) supply the strict margins.

The Gaussian density bound costs \(C_K e^{-K\tau N}\). Choose \(K\tau>C_1+1\). Uniformize E2's rank constant after this choice. For each fixed source it holds with some positive constant for all disks and large depths under the fixed bounds. Restrict sources further by a lower bound \(1/l\), \(l\in\mathbb N\), on that constant and a threshold depth. Within each such class use actual representatives from the class. This countable restriction never increases the covering exponent. Summability rules out witnesses at arbitrarily large depths, simultaneously throughout the classes. Taking countable exhaustions proves (H5). With only the path \(g\), the same argument excludes oscillation \(O(e^{-bN})\) on these disks at arbitrarily large \(N\) at any center. Differentiability at the center would imply this bound, proving nowhere differentiability.

## H4. Stable displacement at exponential magnification

Assume (H5). After canceling \(m\) initial terms and substituting \(y=T^m x\), the test becomes
\[
                 W(y)-W(Hy)\in C^r,\qquad H=S T^{-m}.
\]
The maps are now **deterministically** restricted by
\[
      \sup_y d(T^i y,T^i Hy)\le C e^{-si}\quad(i\ge0),           \tag{H6}
\]
using (H5) and (H3) after a common entry time. Suppose \(H\ne{\rm id}\). Choose \(x_0\) with \(Hx_0\ne x_0\) approaching a periodic orbit \(P\) forward exponentially, as in H2. Fix a small \(\beta>0\) so that
\[
                         r(b-\beta B_+)>a+B_- .                  \tag{H7}
\]
Set \(m_N=\lfloor\beta N\rfloor\), taking \(0<\beta<1\), and form the tail functional
\[
 Z_N(y;f)=
       \sum_{j\ge m_N}\lambda^j[f(T^j y)-f(T^j Hy)].
\]

**Rank lemma.** For every integer \(K\) and all sufficiently large \(N\) there are \(K\) points \(y_{i,N}\) within \(C e^{-bN}\) of \(x_0\) such that the covariance of their tail values is bounded below by
\[
                 c_K e^{-2(a+B_-)N} I_K .                        \tag{H8}
\]
The positive constants can depend on the deterministic tuple \((T,H,x_0,\lambda)\).

**Proof.** Work in each of the finitely many residue classes of \(N\) modulo the period. Then \(T^N x_0\) tends to some \(p\in P\). Choose \(K\) points \(z_i\) on a small local unstable disk of \(p\), off \(P\), aperiodic and with pairwise disjoint entire orbits. This is possible since the disk is positive dimensional, periodic points form a countable set and each orbit is countable. By continuity of unstable plaques choose \(z_{i,N}\) in the local unstable disk of \(T^N x_0\) tending to \(z_i\). Put \(y_{i,N}=T^{-N}z_{i,N}\). The stated bound on distance to \(x_0\) follows. Write
\[
 D_{i,j}=d(T^j y_{i,N},T^j H y_{i,N}),\qquad D_i=D_{i,N}.
\]
For large \(N\),
\[
 \begin{split}
      c e^{-B_-N}\le D_i&\le C e^{-sN},\\
      D_{i,N+l}&\le C e^{-sl} D_i\quad(l\ge0),\\
      D_{i,N-l}&\le C e^{B_-l}D_i\quad(0\le l\le N).
 \end{split}                                                     \tag{H9}
\]
The lower bound follows from the separation at \(x_0\) and inverse Lipschitz growth. The future estimate uses (H6) and the local stable criterion. For \(j=N-l\ge m_N\), the two matched points and the shortest geodesic between them lie within
\[
                C(e^{-bl}+e^{-sj})\le C' e^{-\kappa l}
                    \quad\text{of }P                             \tag{H10}
\]
for some \(\kappa>0\), since \(j\ge\beta N-1\). This uses the backward unstable estimate for the first point relative to \(T^j x_0\), the exponential approach of \(x_0\) to \(P\), and (H6).

Normalize the \(i\)-th functional by \(\lambda^N D_i\). Its norm on arbitrary \(C^1\) functions need not be bounded. But choose the polynomial in embedding coordinates
\[
             G(z)=\prod_{p'\in P}\|\iota(z)-\iota(p')\|^{2u},
                \qquad (2u-1)\kappa>a+B_- .
\]
Then the normalized functionals applied to \(Gv\) have uniformly bounded norms as functions of \(v\in C^1\). Indeed the derivative of \(Gv\) along the geodesic in (H10) costs at most \(C e^{-(2u-1)\kappa l}\|v\|_{C^1}\). Multiply by the past ratio in (H9) and \(e^{al}\), and sum. The future uses the second estimate in (H9) directly.

To exhibit rank first use smooth bumps. Choose \(J\) large. At \(z_i\) take a local linear coordinate test with a cutoff in a sufficiently small ball, zero at the center and derivative a unit covector there. These tests have \(C^1\) bounds independent of how small the balls are, by scaling the linear factor and cutoff together. Choose balls off \(P\) which avoid all other \(z_j\), every \(T^l z_j\) for \(1\le l\le J\), and all backward iterates \(T^{-l} z_j\) for \(l\ge1\). The backward iterates cluster only on \(P\). For large \(N\) all corresponding unmatched terms in this window, including every past term down to \(m_N\), miss the balls: for finitely many lags use convergence and (H6), and for the remaining past use (H10). Align the \(i\)-th unit covector with the direction of the short geodesic at its own matched pair, in fixed orthonormal coordinates at \(z_i\), choosing the sign for positive differences. The time-\(N\) normalized entries are then \(1+o(1)\) on the diagonal and zero off it. The future beyond \(J\) costs at most \(C\sum_{l>J} e^{-(a+s)l}\) entrywise, below \(1/(8K)\) if \(J\) was chosen large. Thus the normalized matrix has a uniform positive least singular value.

Each test divided by \(G\), extended by zero near \(P\), ranges over a compact family in \(C^1\) for the fixed cutoffs. Approximate this family in \(C^1\) by finitely many polynomials of \(\iota\) as in E2. Multiplication back by \(G\) preserves the matrix bound up to arbitrarily small error by the uniform norm estimate just proved. For any unit combination of the normalized functionals one of the finite test polynomials therefore gives a value bounded away from zero. Weighted Cauchy–Schwarz on the Gaussian coefficients gives a uniform positive variance for that combination. Undo normalization using the first estimate of (H9). This proves (H8). \(\square\)

## H5. Eliminating the low-order jets

A \(C^r\) residual would force the \(K\) tail values above to be exponentially close to a subspace of dimension at most
\[
                    D=\binom{\dim M+r-1}{r-1}.
\]
Indeed subtract the first \(m_N\) terms from the residual and take the Taylor polynomial of degree \(r-1\) at \(x_0\). On bounded \(C^r\) norm classes of the residual, the seed and \(H\), the resulting error on a ball of radius \(C e^{-bN}\) is at most
\[
                  C' e^{-r(b-\beta B_+)N}.                      \tag{H11}
\]
To see the early-sum estimate, \(\|D^k T^j\|\le C_k e^{k B_+j}\) for \(1\le k\le r\). In the chain rule for the \(k\)-th derivative of \(T\circ T^j\), the term linear in \(D^kT^j\) propagates by \(DT\). All others cost \(O(e^{k B_+j})\) by induction. Propagating these inhomogeneous terms with the first derivative bound on the remaining iterate gives the claim by geometric summation for \(k>1\). One may use covariant derivatives or normal charts centered along the orbit. The Taylor estimate now follows by summing over \(j<m_N\).

For a simultaneous assertion we must compare different \(H\)'s without paying the ordinary Hölder loss (H4) on their discrepancy. Consider two deterministic tuples satisfying (H6) with the same uniform bounds and with source maps, discounts and centers in common mesh cells of size \(e^{-QN}\). Quantize also the jets of \(\iota\circ H\) through order \(r-1\) at their centers to that precision. On the representative ball the two maps \(H,H'\) differ by \(O(e^{-rbN})\). Fix \(J=\lceil A N\rceil\) with \(A\) large. Through \(J\) the orbits under \(T\) of \(Hy,H'y\) stay within \(\delta_0\) of each other for large \(N\). Indeed for all \(i\) beyond a fixed initial segment use (H6) for both tuples and the discrepancy \(C e^{B_+ J-QN}\) of the two source dynamics, choosing \(Q>B_+ A\). On the initial segment use the jet bound. Now (H3) yields
\[
 \sum_{i\ge m_N}\lambda^i d(T^i Hy,T^i H'y)
                  \le C(e^{-rbN}+e^{-aJ}).                      \tag{H12}
\]
Through \(J\) the terminal term in (H3) is summable at this cost since \(b>a\), and the remaining tail is geometric. Changing the source and discount in the sum costs \(O(e^{-aQN/B_+}+e^{-QN})\) on bounded seed classes by the absolute estimates of H2. Choose \(A\) and then \(Q\) large enough that the combined errors in (H11)–(H12) are at most \(C e^{-(a_{\rm rep}+B_-+\tau)N}\) for a fixed \(\tau>0\), using (H7).

There are at most \(C e^{C_2N}\) cells, with \(C_2\) independent of \(K\). Choose \(K>D+(C_2+1)/\tau\). As in H3 restrict the deterministic class by countable lower bounds and thresholds for (H8), and an upper bound on the radii constant in that lemma. One may fix the latter in advance, as the local unstable contraction bound does not depend on \(K\). Choose actual representatives and their \(K\) test points before the seed draw. If any tuple in a cell has a bounded \(C^r\) residual then the representative tail vector is within \(C e^{-(a_{\rm rep}+B_-+\tau)N}\) of the evaluation space of degree \(r-1\) polynomials at those points in a common chart. The polynomial for the actual tuple may be centered at its own nearby center. Its coefficients are unrestricted and still use that same subspace.

Orthogonal projection onto any \(K-D\) dimensions perpendicular to this subspace preserves the lower covariance bound (H8). The probability of the resulting small ball is at most \(C_K e^{-(K-D)\tau N}\). Summing over all cells and depths is finite. Almost surely no deterministic tuple with \(H\ne{\rm id}\) satisfying (H6) and having such a center can have the asserted residual, since it would trigger a cell event at every sufficiently large depth. Countable exhaustion includes all tuples arising after H3, by density of the asymptotically periodic centers. This proves \(H={\rm id}\). Finite cancellation proves the reverse implication of (H2).

**Mechanism.** The early Taylor terms can absorb only a fixed number of degrees of freedom. On later terms the polynomial factor vanishing on the periodic orbit makes the normalized tail a bounded functional of a smooth test, even after dividing by an exponentially small stable displacement. This is why an analytic spatial perturbation and the single forward clock suffice.


## H6. A universal seed with a trade in regularity

The preceding proof keeps the perturbation analytic. A different law permits much larger simultaneous source classes. All discounts, competitors and conclusions below retain (H1)–(H2).

**Theorem HU.**

* A single random **smooth** seed works almost surely for all Anosov sources in a prescribed countable union of families whose uniform covering numbers satisfy
\[
           \log N_{\rm cov}(e^{-t})=O((1+t)^D)
\]
for some finite \(D\) per family. In particular it works for **every analytic Anosov diffeomorphism** in a fixed analytic structure, and even every finite Gevrey order in fixed charts.
* For each fixed integer \(r\ge2\), a single random **\(C^r\)** seed works almost surely for **every smooth Anosov diffeomorphism** satisfying (H1) at that order. Here the test is the \(C^r\) residual. No common finite bound on higher derivatives of the sources is imposed.

These statements keep the manifold and background structure fixed. They do not give one analytic seed for every smooth source.

**The law.** For each dyadic \(q=2^{-l}\) take a \(q/100\)-net of \(O(q^{-d})\) points \(z\), \(d=\dim M\). Include smooth radial cutoffs with plateau radii \(q,4q,16q\) and support inside twice the respective radius. Also include the first cutoff multiplied by each coordinate of \((\iota(\cdot)-\iota(z))/q\). These tests have bounded sup norm and \(C^j\) norm at most \(C_j q^{-j}\). Give all tests independent standard Gaussian coefficients times
\[
                     w_l=e^{-l^2}
      \quad\text{or}\quad w_l=q^{r+d+1}
\]
in the smooth and finite-order assertions respectively. A fixed deterministic mean of the stated regularity is allowed. The expected sum of the corresponding norms is finite for every required derivative order.

**Growing rank.** In the smooth case take \(K=\lceil e^{N^{1/3}}\rceil\), in the \(C^r\) case \(K=\lceil e^{\zeta N}\rceil\) with \(\zeta>0\) sufficiently small. Set a future cutoff \(P=\lceil C_3\log K\rceil\) and use a dyadic \(q\asymp K^{-A_0}\). Choose \(C_3\) sufficiently large first, then \(A_0\), then \(\zeta\) sufficiently small in the second case. Constants may be fixed on countably many classes. We prove that the two lower covariance bounds H3 and (H8) still hold with \(c w_l^2\) in place of \(c_K\), for a constant \(c>0\) independent of \(N\).

Here is the required uniform short-period exclusion for each fixed source. For any integer \(l'\ge1\), points satisfying \(d(z,T^{l'}z)\le\epsilon\) lie within \(C\epsilon\) of \(\operatorname{Fix}(T^{l'})\) for sufficiently small \(\epsilon\), with a threshold independent of \(l'\). Indeed shadow the repeated segment by a periodic point to a fixed small tolerance. In normal coordinates at the periodic trajectory the repeated segment has displacement vectors \(v_i\) satisfying
\[
 v_{i+1}=DT_{p_i}v_i+e_i,\qquad
              \sup_i|e_i|\le C\epsilon+C(\sup_i|v_i|)^2 .
\]
The jump occurs only at the join. The bounded solution estimate \(\sup|v_i|\le C'\sup|e_i|\) follows by projecting on the invariant splitting, summing stable errors from the past and unstable errors backwards from the future with geometric bounds. Absorb the quadratic term by the original shadowing tolerance. The periodic set has at most \(Ce^{C l'}\) points by expansivity and ordinary packing, since closer than a constant times \(\operatorname{Lip}(T)^{-l'}\) forces equality. Thus the \(O(\operatorname{Lip}(T)^{P+C}q)\)-return exclusions up to \(P+C\) used below are covered by balls of total diameters \(O(e^{C'P}q)\), tending to zero for large \(A_0\). The constant in this last exponent uses the fixed growth bounds, independently of \(\zeta\).

**First test.** Use the E2 argument of H3 with the entire past retained and the future truncated at \(P\). Remove the \(50q\)-neighborhoods of all reference values and the small resonance image when applicable. For the first path remove its past images of lags \(l'\ge J_0\), enlarged by \(50q\), taking \(J_0\) fixed so the sum of those diameters before enlargement is below \(1/16\) of the terminal diameter lower bound. The extra projected length lost is \(O((N+P)q)\). Also remove the return exclusions above, increasing the constant to include \(J_0\) and the fixed early-hit threshold \(D\) of E2. Projection by distance as in E2 leaves \(\gtrsim q^{-1}\) candidate centers separated by \(100q\). The interference graph has at most \(O(N+P)\) outgoing edges per vertex, so there are \(K\) noninterfering centers. The inequality \(q^{-1}\gg K(N+P)\) holds for both choices of \(K\).

Use the nearest net point to each center. If an early second-path hit occurs inside its \(8q\)-ball use the largest plateau. Otherwise, if a later hit occurs inside the \(2q\)-ball use the middle plateau. In all other cases use the smallest one. As in E2 a dominating early hit or a single nonresonant late hit leaves a diagonal entry bounded away from zero. The reference and off-diagonal entries vanish in the window. The absolute normalized tail per entry is \(O(e^{-aP})\), less than any required fixed constant divided by \(K\) for large \(C_3\). Hence the matrix of those actual independent spatial tests has a lower singular value bounded below uniformly. Restoring its Gaussian weights gives the first claim.

**Stable displacement.** In this version \(x_0\) can be any center with \(Hx_0\ne x_0\). Use a small unstable disk \(V\) centered at \(T^N x_0\), with \(y=T^{-N}z,\ z\in V\). For all \(j\ge m_N\) the differences \(d(T^j y,T^j Hy)\) are \(O(e^{-s\beta N})=o(q)\), by choosing \(A_0\zeta<s\beta\) when relevant. The past images of the first path still have diameter \(O(e^{-bl'})\) at backward lag \(l'\). As above select \(K\) centers avoiding their own first-path returns and all cross hits in the window from \(m_N\) to \(N+P\). The second path is automatically excluded at all those times except the matched time \(N\), where both points lie on the smallest plateau. At center \(i\) choose a coordinate of the localized linear test giving absolute difference at least \(c D_i/q\) there, possible by the lower Lipschitz bound for the smooth embedding. Normalize the row by \(\lambda^N D_i/q\). The future tail after \(P\) now costs \(C\sum_{l'>P}e^{-(a+s)l'}\) by (H9) and the \(O(1/q)\) Lipschitz bound of the test. This too is arbitrarily small compared with \(1/K\). The lower singular value bound and the first inequality of (H9) give (H8) with factor \(c w_l^2\), even discarding the gain \(1/q^2\).

**Probabilities and source covering numbers.** The margins \(\tau\) of H3 and H5 are fixed by the exponential inequalities, independently of \(K\). The negative log weight is \(o(N)\) for the first law and below \(\tau N/4\) for the second by decreasing \(\zeta\). To handle growing dimension, the representative increment box in H3 can be placed in a Euclidean ball of radius \(C\sqrt K e^{-(a_{\rm rep}+\tau)N}\), with the corresponding projection radius \(C\sqrt K e^{-(a_{\rm rep}+B_-+\tau)N}\) in H5. Choose \(\zeta<\tau/4\) as well. Bounding the Euclidean ball by a cube after projection, the Gaussian density estimate gives probability at most \(\exp[-c\tau NK]\) for large \(N\). The constants above may be exhausted by countably many bounds and threshold depths as in H3. None of the choices requires uniform continuity of plaques as the source varies.

In the first law the log number of cells at precision \(e^{-QN}\) is polynomial in \(N\). For the asserted Gevrey inclusion, work with bounded chart derivatives of order \(j\) at most \(C^{j+1}(j!)^u\), with integer bounds \(C,u\) and \(u\ge1\). Finitely many analytic source and target charts suffice on small fixed subpatches by compactness, using countably many possible choices. On cubes of side \(c N^{-u}\) Taylor polynomials through degree \(N-1\) have error below \(e^{-QN}\) for sufficiently small \(c\), by the derivative bound divided by \(N!\). The numbers of cubes and coefficients are polynomial and each coefficient needs at most \(O(N\log(N+2))\) bits at the required precision. Analytic functions on compact subpatches satisfy these bounds with \(u=1\).

In the second law choose an integer \(l_0>dQ/\zeta\). A bounded \(C^{l_0}\) class of sources has log covering number \(O(N e^{dQN/l_0})\), by Taylor approximation on cubes of side \(c e^{-QN/l_0}\) and quantization of coefficients. Every smooth source belongs to one of these classes by countable exhaustion. The remaining center, discount and competitor jet cells in either law cost only \(O(N)\) in logarithm. Thus in both cases the total log count is \(o(NK)\) and the summed probabilities are finite. This proves HU.
