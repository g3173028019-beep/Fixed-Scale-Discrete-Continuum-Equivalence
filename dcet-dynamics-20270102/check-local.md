# Finite empirical tests, full genericity and typicality at a critical reading

Use [PX and its endpoint construction](posteriors.md) and [LG](local-blocks.md) in the fixed sufficiently weak positive critical cosine experiment. Fix any initial chart \(p\). Write \(\nu\) for the stationary sign law, \(\mu=(T_p)_*\nu\) and \(F_y=T_p^{-1}(y)\). The distance between two sign sequences is \(e^{-|x\wedge x'|}\). Logarithms are natural throughout.

**The main result.** Let \(G_k(\nu)\) prescribe the limiting frequencies of all words of length \(k\) to equal their exact stationary probabilities, and \(G_\infty(\nu)=\bigcap_{k\ge1}G_k(\nu)\). Write \(h_k=H_\nu(X_0\mid X_1,\ldots,X_{k-1})\), \(h=h(\nu)\). At \(\mu\)-almost every exact reading, simultaneously for every finite \(k\ge1\),
\[
 \dim_H(F_y\cap G_k(\nu))=\dim_P(F_y\cap G_k(\nu))
       =D_k=\max_{\lambda:\ \lambda|_k=\nu|_k}
                \left(h(\lambda)+\int\phi\,d\lambda\right)>0,
                                                               \tag{GK1}
\]
where the maximum is over stationary laws and \(\phi\) is the logarithmic width potential. Moreover for some \(\delta>0\) and a positive constant \(C_*\),
\[
 D_k=9(h_k-h)\big(1+O(e^{-\delta k})\big)
     =C_* e^{(k-1)P(\psi+2\phi)}
                    \big(1+O(e^{-\delta k})\big).              \tag{GK2}
\]
Here \(\psi\) is the normalized log probability potential of \(\nu\), and \(P\) denotes pressure. The second exponent is strictly negative. The leading factor nine results from optimizing an input with the required short statistics. Merely replacing the input by its Markov approximation does not give this factor.

All word frequencies at once give a different answer. The intersection with \(G_\infty(\nu)\) has Hausdorff and packing dimensions zero, contains Cantor subsets of every prescribed strictly subexponential gauge size in LG, and is dense in the entire exact fiber. The actual conditional law is a point mass. Thus finite tests, full symbolic genericity and selection by conditional probability differ, even though the last two both have zero Hausdorff dimension.


## 1. The critical Cantor and dimension arguments

For the endpoint assertions the critical facts are the fixed-order density estimate (PS19), its dyadic approximation rate (PS20), the Gibbs cylinder estimates, and the countable interval-Frostman carriers of \(\mu\) at every fixed exponent \(d<1\). The following checks use these inputs.

For an interior tilt \(q\), the lifted probabilities of [PS26](posteriors.md) have the bound
\[
  \Pi_{q,y}[w]\le
      \frac{C\lambda_q[w]}{W_w f^q(y)} F_w(y),\qquad
     \int F_w^a\,d\varrho\le C C_\varrho W_w^d,\quad a>1.
\]
Here \(\varrho\) is any one of the restricted carriers. The normalized pullback by the inverse chart changes its interval constant by exactly the factor \(W_w^d\) as an upper bound. The support of the enlarged grid test has \(\varrho\)-mass \(O(C_\varrho W_w^d)\). This gives the same exponent of \(W_w\) in the first moment by Hölder. Supremum over a compact interval of orders is allowed by the two-stage nets of (PS24). For fixed orders, no such net is required. In particular all the changes of chart in the proof can be made after imposing countably many full-measure conditions at the initial and descendant charts. This does not assume that a density representative for length measure is automatically defined on a singular sampled fiber.

For the mass distribution at a fixed interior order, a positive lower local dimension \(d_q=L(q)-qL'(q)\) supplies the Hausdorff lower bound and nonatomicity. The upper count on a cost band uses \(\mathcal Z_n(q,y)e^{n(q\alpha+|q|\eta)}\). The countable union over the first depth at which every later prefix meets the tolerance gives the packing upper bound. At the endpoint \(q=1\) this applies to every \(\nu\)-generic history because the limiting log ratio vanishes by criticality. Membership of the entire endpoint cost level does not by itself prescribe the word frequencies.

For the Cantor construction the next-stage cutoff is a proportion of the **current** block length. Conditional probabilities on a length-\(n\) extension with a bad next start have a summable bound after integration: Hölder on the changed chart costs the factor \(e^{-c(1-1/a)\xi n}\). Summing the input mass divided by width loses at most \((0.49)^{-(1-d)n}\), absorbed by choosing \(d\) close enough to one after fixing the two orders, tolerances and \(\xi>0\). The descendant transfers remain countable. Nonatomicity alone gives more than one distinct extension of a set of mass at least \(1/2\) for all sufficiently long block lengths by vanishing maximum cylinder masses. The growing block ratios and the \(O(1/j)\) transient control then give genericity at every depth, including those that cross word boundaries.


For LG, requiring (LB2) concerns the current lift before conditioning on the retained event. After conditioning, any intermediate prefix carrying positive retained mass contains one good infinite extension. Its entire lift cylinder therefore has the needed bound, at cost at most a factor two. The negative log loss of this factor is absorbed at each large block by \(n_j d_j\ge j^2+4\). At the shortened initial part of the following block, the earlier mass bound alone suffices because \(m_{j+1}/N_j\to0\). Increasing the current block length to ensure \(d_{j+1}N_j\to\infty\) is legitimate since the sequence of tilts is fixed in advance. The ratio tending uniformly to zero in LG proves **infinite** gauge measure by applying the mass bound with arbitrarily small multiplicative constants on sufficiently fine cylinder covers.

### 1.1. A necessary distinction in the gauge quantifiers

The Cantor subset in LG must be allowed to depend on the gauge. In fact **no countable union of compact sets of Hausdorff dimension zero** can have positive Hausdorff measure for every gauge in (LB1). Here is a direct diagonal argument. Exhaust such a union by increasing compact sets \(K_j\). Choose \(n_j\) increasing. After \(n_j\) has been chosen, take a finite cover of \(K_j\) by cylinders of depths at least \(n_j\) with total \(1/j\)-power cost below \(2^{-j}\), using compactness and dimension zero. Choose \(n_{j+1}\) strictly beyond all those depths and at least \(j^2+1\). Let \(b(n)\) be increasing, with slope \(1/j\) between \(n_j\) and \(n_{j+1}\), starting large enough that \(b(n_1)\ge n_1\). Then \(b(n)\ge n/j\) on each such interval, \(b(n)\to\infty\) and \(b(n)=o(n)\). The continuous increasing gauge specified by \(\gamma(e^{-n})=e^{-b(n)}\) and interpolation gives zero measure to each \(K_j\), by the later covers. Thus at almost every reading the generic endpoint set is not even contained in a countable union of dimension-zero compact sets. In particular it is not \(\sigma\)-compact. There is no conflict with arbitrary compact witnesses chosen separately for each gauge.

The endpoint constructions apply on **every** nonempty cylinder of the exact fiber at the same scalar: transfer the full set to every fixed descendant by the interval-Frostman argument, and prepend the finite prefix. Thus both endpoint generic sets are dense, and their box dimensions are those of the whole fiber, namely \(L(0)\). They are meager. For a cylinder test separating the two endpoint laws, requiring its average to enter an open neighborhood of either prescribed mean at some depth beyond \(N\) gives a relatively open dense set by the corresponding dense generic histories. Intersect these conditions over both means, all \(N\), and shrinking tolerances. The resulting residual set has no limiting average for the test. These category assertions concern the exact fiber as a compact metric space.


## 2. The entropy of the missing tail

Set \(m=k-1\) and write \(a\in\{+,-\}\), \(x=uz\) with \(|u|=m\). Let \(p_a(x)=\nu(X_0=a\mid X_1X_2\ldots=x)\), taking the continuous version, and \(q_a(u)=\nu[au]/\nu[u]\). Here \(p_a\) is a conditional sign probability, distinct from the chart subscript \(p\) in \(T_p\). Use the matrix normalization of [the three-minor calculation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md) and [the affine chart formula](fourier.md). In particular \(V_1(x)=e_0+u_x\), \(V_1(u)=e_0+u_u\) and
\[
 p_a(x)=\frac{1+a\epsilon\sqrt r\,\langle e_1,u_x\rangle}{2},
 \qquad
 q_a(u)=\frac{1+a\epsilon\sqrt r\,\langle e_1,u_u\rangle}{2}.
\]
Write \(A(u)=N_2(u)/N_1(u)^2\). Bordered minors at the cut give exactly
\[
   \Delta_a(x):=p_a(x)-q_a(u)=
     \frac{a\epsilon\sqrt r}{2}\, A(u)
       \frac{\langle h_{\bar u},u_z\rangle}
            {1+\langle u_{\bar u},u_z\rangle}.                 \tag{GK3}
\]
Here \(h_{\bar u}\) is the row normalized by the leading two-minor, as in (F3). To see the identity, divide the product \(M_u(e_0+u_z)\) by its first coordinate and subtract the value on \(e_0\). The \(e_1\)-component of the numerator after subtraction is a row of two-minors. Transposition of the word identifies that row with the indicated reversed plane. The conditional law of \(z\) given \(u\) is precisely \((1+\langle u_{\bar u},u_z\rangle)\nu(dz)\) by the one-minor identity and consistency of the cylinder probabilities.

The entropy difference \(I_m=h_{m+1}-h\) satisfies
\[
 \begin{split}
 I_m&=\int\sum_a p_a(x)\log(p_a(x)/q_a(u))\,d\nu(x)\\
    &=\frac12\int\sum_a\frac{\Delta_a(x)^2}{q_a(u)}\,d\nu(x)
                                    +O(\epsilon^6\rho^{3m}),
                      \qquad \rho=0.52 .                       \tag{GK4}
 \end{split}
\]
The first identity is conditional entropy, and the second uses \(\sum_a\Delta_a=0\), uniform positivity of the probabilities and the geometric variation bound.


Define two positive functions on histories, with both terminal and infinite versions, by
\[
        B_1(u)=\frac1{q_+(u)q_-(u)},\qquad
        B_2(u)=\int
             \frac{\langle h_u,u_z\rangle^2}
                       {1+\langle u_u,u_z\rangle}\,d\nu(z).
\]
Then
\[
 I_m=\frac{\epsilon^2 r}{8}\sum_{|u|=m}
               \nu[u] A(u)^2 B_1(u) B_2(\bar u)
                                  +O(\epsilon^6\rho^{3m}).       \tag{GK5}
\]
Both functions have geometric variations. Uniformly \(B_2(u)\asymp\epsilon^2\), by (F5)–(F6): the principal term under the square is
\(\epsilon\sqrt r\sum_{j\ge0}r^j z_j\) up to \(O(\epsilon^2)\). Its magnitude is bounded below by a positive constant times \(\epsilon\) on two fixed identical initial signs in a sufficiently weak window. That event has probability bounded below. In particular the information is strictly positive, and the one-letter minor bounds give
\[
               I_m\ge c\epsilon^4(0.49)^{2m}.
                                                               \tag{GK6}
\]
This also follows without a remainder from the positive quadratic lower bound for the divergence in (GK4).

Write \(\psi(ax)=\log p_a(x)\) and
\[
 \chi_2(ax)=\log\langle E_2,(\wedge^2 M_a)V_2(x)\rangle-2\log 2,
                   \qquad \phi=\chi_2-2\psi .
\]
These are the left-ratio representatives of the width and likelihood potentials of [PS17](posteriors.md). In particular
\[
 \operatorname{var}_j\psi(a\,\cdot)\le C\epsilon^2\rho^j,\qquad
 \operatorname{var}_j\chi_2(a\,\cdot)\le C\epsilon^2\beta^j,
                 \qquad \beta=0.14 .
                                                               \tag{GK7}
\]
The bounds include comparison with a termination after the common prefix. They follow from the two different contraction gaps and the off-diagonal coefficient of order \(\epsilon\). The second potential has oscillation \(O(\epsilon^2)\), including over the prepended sign. The strict separation \(\max(\rho^3,\beta)<0.49^2\) will be useful.


### 2.1. The leading coefficient

Put \(F_*=\psi+2\phi,\ P_*=P(F_*)\). The pressure is negative, since \(A(u)\le C(0.51)^m\) and the word weights in (GK5) sum to an exponentially small quantity. In fact \(P_*\) is between \(2\log(0.49)\) and \(2\log(0.51)\). Fix an infinite reference tail \(z_0\) and define
\[
        B_{2,*}(x)=B_2(x)
            \frac{\langle V_1(x),V_1(z_0)\rangle^3}
                 {\langle V_2(x),V_2(z_0)\rangle^2}.
\]
The cut identity for \(N_1,N_2\) gives the exact equality
\[
                 \nu[u] A(u)^2 B_2(\bar u)
                    = e^{S_m F_*(u z_0)} B_{2,*}(\bar u).
\]
Use the positive transfer eigenfunction \(h_*\) for \(F_*\) and normalized transfer kernel
\(e^{F_*(ax)-P_*}h_*(ax)/h_*(x)\). Denote its stationary law by \(\lambda_*\), and let \(\omega_{z_0}\) be the law of the successive **prepended** signs in temporal order, starting at \(z_0\). Then
\[
 \begin{split}
 I_m&=C_I e^{mP_*}\big(1+O(e^{-\delta m})\big),\\
 C_I&=\frac{\epsilon^2 r}{8}h_*(z_0)
           \int (B_1/h_*)\,d\lambda_* \int B_{2,*}\,d\omega_{z_0}>0 .
                                                               \tag{GK8}
 \end{split}
\]
Indeed the reversed word is the sequence of prepended signs in temporal order. Replace \(B_{2,*}(\bar u)\) by its first half of these signs with any fixed completion. The other factor is \(B_1(u)/h_*(u z_0)\), exponentially close to its infinite-tail version at the final transfer state. The uniform transfer gap over the remaining half gives the stationary mean independent of the first half. Both endpoint errors are exponentially small by geometric variations. The absolute error from (GK5) is exponentially small relative to the leading term by (GK6)–(GK7). This proves (GK8) with a constant independent of the reference tail.


## 3. Matching the finite frequencies by a small Gibbs perturbation

We construct a Gibbs law \(\lambda^{(k)}\) with exactly the \(k\)-word distribution of \(\nu\), for a potential differing from \(\phi\) by a function of the first \(k\) signs. We need control uniform in \(k\), since the transfer of the projected density estimates uses an absolute weak window.

Write \(\chi_{2,m}(au)\) for the termination of \(\chi_2\) after those \(m+1\) letters. For parameters \(b=(b_u)_{|u|=m}\) with \(\|b\|_\infty\le\epsilon^2\rho^m\), put
\[
 F_b(ax)
     =3\log q_a(u)-2\psi(ax)
          +\chi_2(ax)-\chi_{2,m}(au)+a\, b_u/q_a(u).
                                                               \tag{GK9}
\]
The sign \(a\) in the last term is numerical. The potential \(F_b-\phi\) is local of length \(k\). The oscillation and geometric variations are \(O(\epsilon^2)\) and \(O(\epsilon^2\rho^j)\) with constants independent of \(m,b\). Indeed the correction at \(b_u\) vanishes in differences once the first \(m\) symbols of \(x\) agree. The normalized reverse conditional kernel \(r_b(a\mid x)\) of the equilibrium law \(\lambda_b\) has
\[
        r_b(a\mid x)=q_a(u)-2\Delta_a(x)+a b_u+
                           O\big(\epsilon^2(m+1)\rho^{2m}\big).
                                                               \tag{GK10}
\]
To check this first expand \(e^{F_b}\). The linear corrections \(-2\Delta_a+a b_u\) sum to zero over the signs. The one-step sum of \(e^{F_b}\) differs from one by \(O(\epsilon^2\rho^{2m})\) since \(\beta<\rho^2\). The pressure has the same bound in absolute value.

Normalize the positive eigenfunction \(H_b\) to have minimum one. The standard iterated-weight comparison of (PS19) gives \(\operatorname{var}_j\log H_b=O(\epsilon^2\rho^j)\), also at \(j=0\). In fact \(\operatorname{osc}H_b=O(\epsilon^2(m+1)\rho^{2m})\). Iterate \(2m+2\) times. The total weights including the pressure factor differ from one by \(O(\epsilon^2(m+1)\rho^{2m})\). The normalized distributions on the resulting words from any two tails have total variation \(O(\epsilon^2)<1/2\) by bounded distortion. Match the common words and use the variation of \(H_b\) at depth \(2m+2\) on that part, and its oscillation on the unmatched part. Absorption proves the improved bound. The normalized kernel \(r_b(a\mid x)=e^{F_b(ax)-P(F_b)}H_b(ax)/H_b(x)\) now gives (GK10).


### 3.1. Conditional means in the perturbed law

Uniformly for \(b\) in that cube and \(|w|\le2m+2\),
\[
               \frac{\lambda_b[w]}{\nu[w]}
                         =1+O\big(\epsilon^2(m+1)\rho^m\big).
                                                               \tag{GK11}
\]
Indeed the products of reverse probabilities for \(r_b\) and \(p\) differ by that relative amount by (GK10). For the tail average of the \(p\)-product against \(\lambda_b\), this product equals \(\nu[w]\langle V_1(\bar w),V_1(x)\rangle\). To bound its integral, use
\[
                p_a(x)V_1(ax)=\tfrac12 M_a V_1(x).
\]
The stationary integral of \(V_1\) under \(\lambda_b\) therefore differs from its image under the original heat operator \((M_++M_-)/2\) by \(O(\epsilon^3\rho^m)\), since the kernel difference has zero sum and \(V_1=e_0+O(\epsilon)\). On the complement of \(e_0\) the heat norm is \(r<1\), uniformly separated from one. The transverse mean is \(O(\epsilon^3\rho^m)\), proving (GK11).

The conditional law of the next \(m\) symbols after \(u\) thus changes by this same relative order. Approximating \(\Delta_a\) by its value on any fixed completion after \(2m\) symbols incurs an absolute \(O(\epsilon^2\rho^{2m})\) error. Since \(\|\Delta_a\|_\infty=O(\epsilon^2\rho^m)\) and its conditional \(\nu\)-mean given \(u\) is zero,
\[
        \left|\mathbb E_{\lambda_b}(\Delta_a\mid u)\right|
                             \le C\epsilon^2(m+1)\rho^{2m}.     \tag{GK12}
\]

Consider the continuous finite-dimensional map
\[
     b_u\longmapsto b_u+q_+(u)-
                   \mathbb E_{\lambda_b}(r_b(+\mid x)\mid u)
\]
in all the coordinates together. Continuity follows from the simple transfer eigenvalue and positive cylinder masses. Its sup norm is at most \(C\epsilon^2(m+1)\rho^{2m}\) by (GK10) and (GK12), so it maps the closed cube to itself for every \(m\ge m_0\), with \(m_0\) independent of sufficiently weak strength. A fixed point exists by Brouwer. At the fixed point the finite reverse transition given \(u\) is exactly \(q_a(u)\). The directed word chain on \(m\)-strings with these positive binary transitions has a unique stationary law, since every word can be reached in \(m\) steps. The prescribed \(m\)-marginal and then the \((m+1)\)-marginal consequently agree with \(\nu\). The fixed point has \(\|b\|_\infty=O(\epsilon^2(m+1)\rho^{2m})\).


Only finitely many shorter lengths remain. In (GK9) at \(\epsilon=0,\ b=0\) the potential is constant, with equilibrium the fair binary law. The derivative of its pressure with respect to \(b_u\) vanishes precisely when the finite conditional law at \(u\) agrees with \(q_a(u)\), since the derivative is the integral of \(a\,1_{[u]}(x)/q_a(u)\). The Hessian at zero is diagonal with entries \(4\cdot 2^{-m}\). Indeed the derivatives \(2a1_{[u]}(x)\) are reverse martingale differences at the fair law, so all nonzero-lag covariances vanish and distinct equal-time indicators have disjoint support. The implicit function theorem at these finitely many lengths gives a solution \(b=O_{m_0}(\epsilon^2)\) by the order-two perturbation of the potentials and target probabilities. The \(m=0\) chain just imposes the individual sign probabilities. This completes the construction after shrinking the absolute weak window once.

Let \(\lambda^{(k)}\) denote the resulting law. Since \(F_b-\phi\) depends on \(k\) symbols, the variational principle and uniqueness for its Hölder equilibrium state give
\[
              D_k=h(\lambda^{(k)})+\int\phi\,d\lambda^{(k)}
                   =P(F_b)-\int(F_b-\phi)\,d\nu .               \tag{GK13}
\]
The maximizer in (GK1) is unique. No uniqueness of the parameters in an arbitrary parametrization is needed. The normalized kernels have near-half probabilities and the uniform geometric variation estimates of (PS19), with the fixed finite initial range absorbed into constants.


## 4. Why the coefficient is nine

Define the normalized reference kernel and normalization
\[
           t_a(x)=\frac{q_a(u)^3/p_a(x)^2}{Z(x)},\qquad
                     Z=\sum_a q_a(u)^3/p_a(x)^2 .
\]
For any law \(\lambda\) with the prescribed \(k\)-word frequencies and reverse kernel \(r_\lambda\), conditional entropy gives the exact identity
\[
 h(\lambda)+\int\phi\,d\lambda =
     3I_m+\int\log Z\,d\lambda
       -\int {\rm KL}(r_\lambda(\cdot\mid x)\Vert t(\cdot\mid x))\,d\lambda(x)
       +\int\chi_2\,d(\lambda-\nu).                            \tag{GK14}
\]
Here \(\lambda\) is stationary and the finite-word constraint means equality of its \(k\)-marginal. Indeed \(\phi=\chi_2-2\psi\), the integral of \(3\log q_a(u)\) is fixed, and \(h(\nu)+\int\phi\,d\nu=0\). This last equality gives \(\int\chi_2\,d\nu=-3h\), accounting for the constant \(3I_m\).

Apply this to the optimizer \(\lambda^{(k)}\). Its kernel differs from \(t_a=q_a-2\Delta_a+O(\epsilon^4\rho^{2m})\) by \(O(\epsilon^2(m+1)\rho^{2m})\), so the divergence costs only \(O_\epsilon((m+1)^2\rho^{4m})\). The \(\chi_2\) difference is \(O(\epsilon^2\beta^m)\) by the matched marginal. Finally,
\[
                   \log Z=3\sum_a\Delta_a^2/q_a
                                        +O(\epsilon^6\rho^{3m}).
\]
To replace the optimizer by \(\nu\) in this integral, freeze after \(2m\) symbols. The squared-difference term changes by \(O(\epsilon^4\rho^{3m})\). On those finite words (GK11) gives an additional \(O_\epsilon((m+1)\rho^{3m})\) error. Hence this integral equals \(6I_m\) up to exponentially smaller relative error by (GK4), (GK6) and (GK7). We have proved (GK2) with \(C_*=9C_I\). In particular the surplus is strictly positive for large \(k\), and for every \(k\) by nesting the constraints.


For comparison the \((k-1)\)-step stationary Markov approximation has the actual finite marginals and kernel \(q_a(u)\). Formula (GK11) applies by exactly the same proof, because its kernel also differs from \(p\) by \(O(\epsilon^2\rho^m)\). Its divergence against \(t\) is \(2\sum_a\Delta_a^2/q_a\) to third-order error, hence \(4I_m\) in the mean to exponentially small relative error. Its surplus is therefore \(5I_m(1+O(e^{-\delta m}))\). This exhibits the strict loss from using that approximation as the optimal input.

### 4.1. The opposite order of limits

For fixed \(k\) and strength tending to zero, the result has an elementary expansion
\[
 D_k=\frac{\epsilon^4}{2}\sum_{j\ge k}
            \left(3\cdot2^{-j}-\tfrac12 2^{-3j}\right)^2
                                  +O_k(\epsilon^5).            \tag{GK15}
\]
Here is one way to compute it. For every \(k\)-local potential \(A\), the difference \(P(\phi+A)-\int A\,d\nu\) is an upper bound on the desired surplus, with equality for the optimizer in §3. Write \(B=\phi+A-\psi\). Since \(P(\psi)=0\) and \(\int(\phi-\psi)d\nu=0\), the difference in question is \(P(\psi+B)-P(\psi)-\int B\,d\nu\). It is unchanged by constants in \(B\). After centering, the optimizer has \(B=O_k(\epsilon^2)\) and expansion from the finite-dimensional pressure equations in §3.1. Thus its order-four coefficient is one half the squared norm of the order-two perturbation in the pressure Hessian at the fair law. Minimize this norm over \(k\)-local corrections. This gives both bounds: any fixed leading correction gives an upper bound, and the optimizing perturbation is itself such a correction to this order.

By (PS17) the uncorrected order-two perturbation, modulo constants, has pair coefficients \(-3\cdot2^{-j}+2^{-3j}/2\) on \(x_0x_j\). These pairs are orthonormal for the fair pressure Hessian, which sums covariances over all relative shifts. Each with \(j\ge k\) is orthogonal to every \(k\)-local function since any translate of a length-\(k\) block omits at least one of its two independent centered signs. The others are themselves local and can be canceled. This proves (GK15). Its error bound is for fixed \(k\), whereas (GK2) is the large-\(k\) estimate at fixed positive strength.


## 5. Transfer to the exact critical fiber

Fix \(k\) and write \(\lambda=\lambda^{(k)}\). The fixed-order projection estimates (PS19)–(PS20) apply to this new input. The needed transfer involves the following specific conditions in the proof there.

* The reverse normalized kernel has log oscillation \(O(\epsilon^2)\) and logarithmic variations \(O(\epsilon^2\rho^j)\) by (GK7), (GK9) and the transfer eigenfunction estimate. In the forward direction, the conditional density of the tail after a word is the product of reverse kernel weights divided by its cylinder mass. Canceling a common suffix leaves an \(O(\epsilon^2\rho^j)\) log oscillation, and probability normalization controls the constant in this ratio. Thus the near-half probabilities and buffer comparisons hold in both directions.
* The scalar maps and minor estimates in the Fourier cut have not changed. The input bounds just verified give the small-ball and Gibbs comparisons in the tilted-input check in [PS §5](posteriors.md). The annulus estimate uses precisely the same \(0.52^j\) freezing rate there, and the signed increment bound applies with the probabilities of this input in all cuts.
* The stopped ratio \(\lambda[w]/W_w\) now has negative log mean \(-D_k<0\) per sign. Exponential deviations follow from the fixed Hölder pressure tilt, and stopping lengths are between fixed multiples of the dyadic depth. This replaces (PS18) at the only step requiring a strict surplus. The positive translation order and the lower density tail then follow as in (PS19)–(PS20), using full interval support and uniform positivity of the conditional probabilities. The resulting rates may approach zero with \(k\), which causes no problem for a countable intersection.

For the upper bound a density is unnecessary. On the carriers of §1,
\[
 \int\sum_{w\in\mathcal W_n(y)}
         \lambda[w]/W_w\,d\varrho(y)
              \le C_\varrho(0.49)^{-(1-d)n}
\]
up to a fixed initial-chart constant. Letting \(d\uparrow1\) after Markov and summation gives zero as an upper exponential rate at almost every sampled scalar. The Gibbs estimate on any history matching the prescribed \(k\)-word frequencies is
\[
           \log(\lambda[x|_n]/W_{x|_n})
                        =-nD_k+o(n).                            \tag{GK16}
\]
Indeed the remaining potential \(F_b-\phi\) is \(k\)-local and its integral is the prescribed one. Prefix boundary errors are bounded for the fixed potential. Thus at tolerance \(\eta>0\) there are at most \(e^{(D_k+2\eta)n}\) relevant feasible prefixes for all large \(n\). A countable union over the start of the tolerance control gives the packing upper bound \(D_k\).


For the lower bound, use an exact scalar trace of the tilted law \(\lambda\) obtained by shrinking cells as in (PS26). The projection check gives the integrability bound of §1. The entropy and moment estimates used for (PS27) apply to this fixed law and the countable list of all cylinder tests. In particular the lift is supported on \(\lambda\)-generic histories and has lower local dimension at least \(D_k\) almost everywhere. The exact upper local dimension follows directly too. For each tolerance, cover the good cost band of (GK16) by its at most \(e^{(D_k+2\eta)n}\) feasible prefixes. Those with lift mass less than \(e^{-(D_k+3\eta)n}\) have summable total mass. Typical lift histories meet the band eventually and therefore have upper local dimension at most \(D_k\). This proves exact dimensionality of **each such tilted lift** at \(D_k\), and completes (GK1) by the mass distribution principle. This is not a statement about the stationary exact conditional law. All the scalar-line tests used here can be imposed for the countably many \(k\) at once, also in every descendant by the same affine rescaling as §1.


## 6. A typical fluctuation cuts the generic set down further

Use \(R_n(x)=\log c_{x|_n}\), \(a_n=\sqrt{2n\log\log n}\) for \(n\ge3\), and the positive asymptotic standard deviation \(v\) of the critical additive log ratio. The exact inverse is denoted \(x^*(y)\) on its full sampled set. Put \(M_n^*(y)=\max_{i\le n}R_i(x^*(y))\).

**Theorem GU.** At almost every sampled scalar,
\[
      \log\mathcal Z_n(1,y)\le M_n^*(y)+o(a_n),\qquad
      \limsup_n\frac{\log\mathcal Z_n(1,y)}{a_n}
       =\limsup_n\max_{x\in F_y}\frac{R_n(x)}{a_n}=v .           \tag{GK17}
\]
For \(s\le v\) let \(E_s(y)\) denote the set in \(F_y\) with \(\limsup R_n(x)/a_n\ge s\). Then
\[
       \mathcal H^{\gamma_b}(E_s(y))=0
          \quad\text{if } b>v-s,\qquad
               \gamma_b(e^{-n})=\exp(-b a_n).                  \tag{GK18}
\]
In particular the single upper iterated-logarithm condition satisfied by the actual sign sequence reduces the endpoint from infinite gauge measure to zero at **every** positive \(b\). This is a gauge conclusion and does not assert uniqueness from this extra test.

**Proof.** Partition length-\(n\) words by \(j=\lceil-\log_2 W_w\rceil\), and denote their contributions to \(\mathcal Z_n(1,y)\) by \(U_{n,j}(y)\). The possible \(j\)'s lie between positive fixed multiples of \(n\) for large \(n\). Write \(f_j(y)\) for the dyadic cell density of the actual scalar law. Then
\[
             \int U_{n,j}(y)/f_j(y)\,d\mu(y)
                          \le C\!\sum_{w:\,j(w)=j}\!\nu[w].
\]
Indeed any depth-\(j\) cell of positive \(\mu\)-mass contributes at most its length after division by \(f_j\), and a hull of such a word intersects at most a bounded number of cells of comparable length. This estimate holds also for every deterministic subset of words in the indicated sum. By Markov, a union over \(j\) and summation over \(n\), almost surely the pointwise upper bound with the same right side times \(n^4\) holds simultaneously for all these groups eventually.


In fact we obtain the stronger bound
\[
                    \log\mathcal Z_n(1,y)
             \le M_n^*(y)+O(n^{1/3}(\log n)^{2/3}).             \tag{GK19}
\]
Let \(d_j=|j\log 2-\chi n|\), with \(\chi=-\int\phi\,d\nu\). Small real pressure tilts yield
\(\nu\{w:j(w)=j\}\le C e^{-c d_j^2/n}\) in the entire bounded range. Indeed the centered log moment generating function of the width sum at parameter \(t\) has upper bound \(C+Cn t^2\) for \(|t|\le t_0\), by the bounded discrepancy from Hölder sums and analytic pressure. Use \(t\) proportional to \(d_j/n\) with sufficiently small fixed proportionality. The same argument for \(R\), stationarity, and a union bound give almost surely, eventually,
\[
      |-\log W_{x^*|_n}-\chi n|\le C\sqrt{n\log n},\qquad
      |R_{n+l}(x^*)-R_n(x^*)|\le C\sqrt{l\log n}
                                  \quad(1\le l\le C_0 n)
\]
for a sufficiently large fixed \(C\) for each \(C_0\). For very short increments the latter follows by bounded increments. The dyadic widths decrease by a fixed fraction per symbol, so the actual stopping depth at level \(j\) exceeds \(n\) by at most \(C(d_j+\sqrt{n\log n}+1)\) when it exceeds \(n\) at all. The sampled log density estimate [F17](fourier.md) and summability of its errors give
\[
       \log f_j(y)\le M_n^*(y)+
            C\sqrt{(d_j+\sqrt{n\log n}+1)\log n}+C\log n .
\]
Combining the estimates and optimizing \(C\sqrt{d_j\log n}-c d_j^2/n\) over \(d_j\ge0\) proves (GK19), including the polynomial summation factors.

The ordinary scalar law of the iterated logarithm for \(R_n\) follows from the bounded martingale embedding of [the functional critical law](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/arcsine.md) §6. The running maximum has the same upper constant \(v\). Since the actual word is one summand, (GK19) proves (GK17). For (GK18) a path in the test set meets \(R_n\ge(s-\eta)a_n\) infinitely often for every \(\eta>0\). At large \(n\) its eligible prefixes number at most \(\exp((v-s+2\eta)a_n)\) by (GK17). Their total gauge cost is summable for \(b>v-s+2\eta\). Take the limsup cover, then decrease \(\eta\). This proves GU.


## 7. A single recurrence test restores genuine uniqueness

There is a stronger separation which needs no prescribed rates for all empirical word frequencies. For any candidate history \(x\in F_y\) define the local share
\[
          J_n(x,y)=
             \frac{\nu[x|_n]}
                  {\mu(B(y,W_{x|_n}))}.
                                                               \tag{GK20}
\]
Use closed centered intervals, with the indicated **radius**. The whole cylinder image lies in this interval, so \(0<J_n\le1\). This uses the given stationary scalar law and widths, without the exact posterior.

**Theorem GS.** There exists a fixed \(c_*>0\) such that for almost every sampled scalar the actual history \(x^*(y)\) is the unique address satisfying
\[
                         \limsup_n J_n(x,y)>0.                 \tag{GK21}
\]
More precisely let \(N_c(M;x,y)=\#\{1\le n\le M:J_n(x,y)\ge c\}\). The actual history has
\[
  \limsup_{M\to\infty}\frac{N_{c_*}(M;x^*,y)}{\sqrt M}>0,\qquad
  \limsup_{M\to\infty}
        \frac{\log(1+N_{c_*}(M;x^*,y))}{\log M}=\frac12 .       \tag{GK22}
\]
For every partial cylinder incompatible with the actual initial segment, \(J_n\to0\) uniformly on the histories of its intersection with the fiber. In particular uncountably many histories passing **every** limiting word-frequency test fail the one recurrence test.

**Exclusion on all competing branches.** Write \(\mu_w=(T_p)_*(\nu|_{[w]})\) as an unnormalized measure. By the almost sure exact inverse at criticality, \(d\mu_w/d\mu=1_{\{x^*(y)\in[w]\}}\) simultaneously for all finite words, almost everywhere. Differentiation of measures on the line gives the same limits for centered interval ratios. On a competing prefix \([w]\), for every deeper \(n\),
\[
         J_n(x,y)\le
       \frac{\mu_w(B(y,W_{x|_n}))}{\mu(B(y,W_{x|_n}))}.
\]
All these radii tend uniformly to zero. This proves the exclusion without a separate null set for each history.

The converse is the substantive step. A positive ratio for the correct branch does not follow from differentiation with any fixed prefix, because its prefix length now tends to infinity together with the resolution. We use [AC15 and AC18](contact.md) at fixed criticality.


### 7.1. Removing the early prefix from the record bound

Choose \(1<s_0<s_1<s_2<1.1\), put \(m=N\), and consider the visits at integers \(s_1N\le i\le s_2N\) with
\[
               G_i=\max_{m\le j\le i}R_j-R_i=0.
\]
Write \(Y=T_p(x)\), \(Z_i=x|_i\), \(W_i=W_{Z_i}\). Two inputs from [the critical saturation proof](contact.md) will be used.

1. At log resolution \(\chi s_0N\), the sampled posterior probability of \(Z_m\) tends jointly with the centered input path to the indicator that the Brownian maximum through \(s_0\) lies after time one. This is the joint form in the proof of (AC15), with a fixed deterministic grid or its translate.
2. At visits with \(G_i=0\), except for a count with expectation at most \((e_L+o_N(1))\sqrt N,\ e_L\to0\), one has
\[
                    \mu_{Z_m}(B(Y,W_i))\le C_L\,\nu[Z_i].
                                                               \tag{GK23}
\]
This is the \(l=0\) case of (AC18), with a fixed radius multiplier. Its stated restriction to the compact time interval inside \((1,1.1)\) is why the window was chosen this way. All these estimates are uniform in the chart. No critical estimate without the supplied prefix is assumed.

Use two coarse grids shifted by half a mesh. Fix a positive-probability Brownian event on which the maximum through \(s_0\) exceeds the maximum through time one by a fixed margin and the maximum through \(s_2\) exceeds the maximum through \(s_1\) by a fixed margin. Such an event is obtained by following a piecewise linear path with two strict rises within a small uniform tolerance. Thresholds can be chosen at continuity points. The finite path events then have probabilities bounded below by \(\delta>0\) for all large \(N\). The bounded increments of \(R\) imply at least \(c_1\sqrt N\) record visits in the indicated interval on these events. By input 1, for any small fixed \(\xi>0\), outside a probability tending to zero there the sampled posterior of the early prefix is greater than \(1-\xi\) on both grids. Also \(W_i\) is less than one quarter of the coarse mesh throughout the interval with probability tending to one by the width law.


Here is the absolute-error comparison needed on the smaller balls. In a coarse cell \(I\) with a prefix \(w\) of posterior greater than \(1-\xi\), \(\xi<1/2\), that word is unique. The positive measure \((\mu-\mu_w)|_I\) has mass at most \(\xi\mu(I)\). The set of \(y\in I\) admitting a centered interval \(B\subset I\) with \(\mu_w(B)<\mu(B)/2\) has \(\mu\)-mass at most \(C\xi\mu(I)\), by the centered maximal inequality for two measures on the line. Equivalently select a bounded-overlap centered subcover of the bad centers and sum the wrong mass. Sum over the cells and then the two grids. Any interval of radius less than a quarter mesh is contained in one of the two cells through its center. Consequently on the high-posterior event, outside mass \(O(\xi)\), all the tested balls satisfy \(\mu(B)\le2\mu_{Z_m}(B)\).

Choose \(\xi\) small relative to \(\delta\), then \(L\) large so Markov on input 2 loses less than a further fixed fraction of \(\delta\). For every sufficiently large \(N\), with probability bounded below independently of the chart, we therefore have at least \(c_1\sqrt N/2\) indices in the window with \(J_i\ge1/(2C_L)\). Taking a limsup of these events proves
\[
       \nu\{\limsup_M N_{c_0}(M;x,T_p x)/\sqrt M\ge c_2\}
                                    \ge c_3>0                   \tag{GK24}
\]
for fixed positive \(c_0,c_2,c_3\) independent of the prescribed initial chart.

### 7.2. From positive probability to almost sure recurrence

Condition on any fixed starting word \(w\). The tail law differs from \(\nu\) by factors in \([C^{-1},C]\) with the same \(C\) for all words. The conditional projection is the affine descendant chart with that tail law. For almost every such point,
\(\mu_w(B(y,r))/\mu(B(y,r))\to1\) by the exact inverse and differentiation. Hence along the descendants with tail \(z\), eventually
\[
       J_{|w|+n}(wz,y)
           \ \ge\ (2C^2)^{-1}
               J_n^{\,\bar w p}(z,T_{\bar w p}(z)).
\]
The superscript uses the descendant chart with the original *stationary* input, as in (GK24). The finite shift of indices does not change the limiting normalization. It follows that the event in (GK24) with the root threshold reduced to \(c_*=c_0/(2C^2)\) has conditional probability at least \(c_3/C\) on every positive cylinder. Martingale convergence along the increasing prefix fields forces this event to have probability one.


### 7.3. Upper frequency of the returns

At the actual path take \(j=\lceil-\log_2 W_n\rceil\). Its sampled cell is contained in the centered interval of radius \(W_n\). Hence \(J_n\ge c\) implies \(R_n\ge\log f_j(Y)+\log(c/2)\). This level's width stopping index is at least \(n\). Thus outside an event of probability \(O_A(n^{-A})\) from the uniform (F17), any such return has
\[
                     \max_{i\le n}R_i-R_n\le C_c\log(2+n).
\]
By word reversal the probability of this drawdown bound is \(O_c((1+\log n)/\sqrt n)\). For detail, \(\log(\nu[w]/A(w))\) is exactly reversal invariant by the symmetric matrix products. It differs from \(R_{|w|}\) by a bounded amount and is additive across a single cut up to a bounded error. Hence the terminal partial increments projected in reverse have the prefix-sum lower barrier up to a fixed constant. Apply the negative version of [F23](fourier.md). Summing gives an expectation \(O_c(\sqrt M\log(2+M))\) for the return count. Markov and summation on dyadic \(M\) give \(N_c(M)\le M^{1/2+o(1)}\) almost surely for each fixed \(c>0\). This proves the upper exponent in (GK22) and completes GS.


## 8. A finite-word version and a category counterexample

For every word \(w\), enlarge its closed scalar hull by \(W_w\) on both sides, calling the interval \(I_w^+\). Stop the full binary tree at the first width \(\le W_w\) on each branch. The resulting finite antichain is \(\mathcal C(w)\). Define
\[
   B(w)=\sum_{u\in\mathcal C(w)}
                 \nu[u]\,1_{\{T_p([u])\cap I_w^+\ne\varnothing\}},
               \qquad J_{\rm fin}(w)=\nu[w]/B(w).
\]
The stopping words have depths \(O(1+|w|)\). For every \(y\in T_p([w])\),
\[
          \mu(B(y,W_w))\le B(w)\le \mu(B(y,3W_w)).
\]
The first inequality uses the partition by stopping cylinders and the second uses their bounded widths. In GS use radius multiplier three in (GK23) and require \(3W_i\) less than a quarter of the coarse mesh. Thus for some fixed \(c>0\),
\[
         \mathcal R=\bigcap_{N\ge1}
                \bigcup_{n\ge N}\,\bigcup_{|w|=n,\ J_{\rm fin}(w)\ge c}
                                                      [w]       \tag{GK25}
\]
has \(\nu\)-measure one and meets \(F_y\) in exactly one point for \(\mu\)-almost every \(y\). The return estimates of (GK22) still apply. The threshold is existential and infinitely many successful tests are required.

Yet the same \(\mathcal R\) meets the fiber of a Baire-generic scalar in continuum many points. Indeed (GK25) is a dense \(G_\delta\) in the sequence space by full support of \(\nu\). Write it as \(\bigcap_i U_i\) for open dense \(U_i\). For each \(w,i\) the union of interiors of images of descendant cylinders \([u]\subset[w]\cap U_i\) is relatively dense in the hull of \(w\). In any open subinterval take a sufficiently long descendant whose hull lies inside it, then a further descendant in \(U_i\). Thus away from a meager exceptional set of scalars, \(U_i\cap F_y\) is dense in \(F_y\) for every \(i\), by testing the countable cylinder basis and excluding endpoints.

For a residual set of scalars these fibers have no isolated points either. For each \(w\) the union of interiors of intersections of hulls of two incompatible descendants is relatively dense in its hull. Indeed almost every sampled scalar there has the descendant Cantor property of §1, and after excluding endpoints belongs to such an interior. Full support of \(\mu\) supplies density. Take all \(w\) at once. A dense \(G_\delta\) subset of the perfect compact fiber contains a Cantor set by recursively choosing two disjoint smaller cylinders in the next open set. Thus the singleton property of (GK25) is conull for the scalar sampling law and meager in the ordinary interval topology.
