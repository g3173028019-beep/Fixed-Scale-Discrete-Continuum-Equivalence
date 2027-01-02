# Local dimensions of the exact posterior on a single forecast fiber

Fix a sufficiently weak cosine parameter with \(h_\nu>\chi_\nu\), where the actual binary sign law \(\nu\) is Gibbs for its normalized log potential \(\psi\), and \(\chi_\nu=-\int\phi\,d\nu\) is the scalar width cost. Fix **any** normalized chart \(T_q\), including the empty one. Write \(K_q=T_q(\Sigma)\). For an exact reading \(y\in K_q\) denote the conditional input law by \(\pi_y=\nu(\cdot\mid T_q=y)\).

The [conditional pressure theorem](review-arcsine.md) gave a spectrum of Birkhoff levels in this fiber. It left a term uncontrolled for the local dimension of the actual posterior at atypical codes. The missing term is a projected density evaluated at a moving residual reading. Section 2 proves a uniform negative-moment estimate for it. This leads to the **Legendre spectrum of \(\pi_y\) itself**. Sections 1–4 work near order one for arbitrary positive Hölder costs. For the principal geometric costs §5 gives **all positive orders**, including a linear branch after a finite transition.

## 1. Statement

Put \(U=\psi-\phi\). Choose any strictly positive Hölder cost \(\Lambda\) on the one-sided full shift. Use the ultrametric with cylinder scales
\[
             d_w=\exp(-\inf_{z\in[w]} S_{|w|}\Lambda(z)).
\]
Thus two distinct codes with longest common prefix \(w\) have distance \(d_w\). The result is unchanged under bounded-factor changes of metric. The choices \(1,-\phi,-\xi\) give ordinary symbolic, scalar width and second width scales, respectively. Use a positive representative of the indicated costs; cohomologous changes only multiply scales by bounded factors.

Define the pressure curve and associated equilibrium laws by
\[
        P_{\rm top}(\phi+rU+\tau(r)\Lambda)=0,
        \qquad \mu_r=\mu_{\phi+rU+\tau(r)\Lambda}.
                                                               \tag{M1}
\]
In particular \(\tau(1)=0,\ \mu_1=\nu\). Write
\[
    \alpha_r=\tau'(r)=-\frac{\int U\,d\mu_r}{\int\Lambda\,d\mu_r},
    \qquad D_r=r\alpha_r-\tau(r)
            =\frac{h_{\mu_r}+\int\phi\,d\mu_r}{\int\Lambda\,d\mu_r}.
\]
These are positive on a fixed open interval \(J\) around 1. For \(t>0\) small stop each word at the first \(d_w\le t\), obtaining \({\cal W}(t)\).

**Theorem.** For length-almost every \(y\in K_q\), simultaneously for every \(r\in J\),
\[
 \lim_{t\downarrow0}
       \frac{\log\sum_{w\in{\cal W}(t)}\pi_y[w]^r}{\log t}
                          =\tau(r),                             \tag{M2}
\]
and, writing \(E_y(\alpha)\) for the points on the fiber at which the local dimension of \(\pi_y\) exists and equals \(\alpha\),
\[
 \dim_H E_y(\alpha_r)=\dim_P E_y(\alpha_r)
       =D_r=\inf_{s\in J}\{s\alpha_r-\tau(s)\}.                \tag{M3}
\]
The exceptional null set may depend on \(q,\Lambda\). It is null also for the observed output law by [FC9](fixed-chart.md). The graph of \(\tau\) is analytic and concave. It is strictly concave unless \(U\) is cohomologous to a constant multiple of \(\Lambda\). In particular the ordinary symbolic metric yields a genuine interval of different local dimensions since \(U\) has positive asymptotic variance by [January (D25)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).

The main issue is that a typical code for \(\mu_r\), with \(r\ne1\), need not be typical for \(\nu\). An almost sure logarithmic error in [FC14](fixed-chart.md) under \(\nu\) by itself would not establish (M3).

## 2. Negative moments under a different input law

Write \(f_q=d(T_q)_*\nu/dy\). In this section let \(\omega\) range over a family of Gibbs inputs with uniform Gibbs constants, uniform \(L^p\) bounds on \((T_q)_*\omega\) for some \(p>1\) and all \(q\), and projections uniformly close in \(L^1\) to \(f_q\), say by at most \(1/4\). The family of (M1) on a sufficiently small closed neighborhood of 1 has these properties. Indeed (M1) is a finite-dimensional analytic perturbation of \(\psi\), and [Q6 and Q9](review-arcsine.md) give analytic \(L^p\) projections on a common disk with uniform bounds. These bounds imply the claimed closeness by Cauchy's formula.

**Lemma.** Uniformly over the initial chart and the indicated inputs, for some \(c,C>0\),
\[
             \Pr_\omega\{f_q(T_q(z))\le e^{-n}\}\le C e^{-cn}.
                                                               \tag{M4}
\]
In particular \(\int f_q^{-\delta}\,d(T_q)_*\omega\le C_\delta\) for some \(\delta>0\). All density evaluations are modulo length-null sets.

### A fixed finite test and rare longer tests

By [FC13 and its summation](fixed-chart.md) the \(f_q\) have uniformly bounded fractional Sobolev norm \(W^{s,1}\) for some \(s>0\). We only need a uniform \(L^1\) error \(O(b^s)\) for convolution by a smooth compactly supported probability kernel \(\varphi_b\) of radius \(b\). This follows directly by integrating \(\|f_q(\cdot-h)-f_q\|_1\) against the kernel and using the fractional difference integral. In particular it requires no pointwise continuity of any density.

There are constants \(C,c_1>0\) and functions \(A_m(p,x)\), each depending only on the first \(m\) signs of the reversed history \(p\) and first \(m\) signs of \(x\), such that for \(m\le |p|\) or infinite \(p\),
\[
    \Pr_\omega\{|A_m(p,x)-f_p(T_p(x))|>e^{-c_1m}\}
                                    \le C e^{-c_1m}.             \tag{M5}
\]
To see this, complete both prefixes by fixed tails to \(p',x'\) and take
\[
                A_m(p,x)=(\varphi_b*(T_{p'})_*\nu)(T_{p'}(x')),
                \qquad b=e^{-\zeta m}.
\]
Chart forgetting and cylinder contraction cost \(C\,0.52^m b^{-2}\) by the derivative bound for \(\varphi_b\). Choose \(\zeta>0\) sufficiently small. The remaining unsmoothed discrepancy has \(L^1(dy)\) error \(O(b^s)\). Markov in length followed by Hölder against the uniform \(L^p\) law of \(T_p(x)\) gives (M5), decreasing \(c_1\) if necessary.

Since the output support has length at most one, the law with density \(f_p\) gives mass at most \(1/4\) to \(\{f_p\le1/4\}\). Thus \(\Pr_\omega\{f_p(T_p(x))>1/4\}\ge1/2\). By (M5), \(A_M>1/5\) has probability at least \(1/3\) for large fixed \(M\), uniformly over history prefixes. In particular for a random sign sequence \(z\sim\omega\) and
\[
                   p_j=\overline{z|_j}\,q,\qquad x_j=\sigma^jz,
\]
at \(j\ge M\) the test \(A_M(p_j,x_j)>1/5\) has conditional probability bounded below by a constant \(c_2>0\) given all the first \(j\) signs, by uniform Gibbs comparison. The constant does not depend on \(M\).

Also, for \(j\ge m+1\), the event
\[
      |A_{m+1}(p_j,x_j)-A_m(p_j,x_j)|>3 e^{-c_1m}               \tag{M6}
\]
is determined just by the interval \([j-m-1,j+m+1)\) of integer indices and has probability at most \(C e^{-c_1m}\) by conditioning on the first \(j\) signs, Gibbs comparison and (M5). The same bound up to a constant holds given any prescribed prefix **before** this interval, by stationarity and the Gibbs property on words.

### A small density forces a long run of failures

For a fixed prefix \(w\) of length \(j\), the restriction of \((T_q)_*\nu\) to codes starting with \(w\) has density at least
\[
      c\,\nu[w] W_w(q)^{-1}
             f_{\bar w q}\big((y-c_w)/W_w(q)\big)
\]
almost everywhere, by the affine restriction and Gibbs bounds. Here \(c_w\) is the left endpoint of its hull. Therefore, simultaneously at all depths, for \(\omega\)-almost every \(z\),
\[
             f_{p_j}(T_{p_j}(x_j))\le C e^{Cj} f_q(T_q(z)).
                                                               \tag{M7}
\]
This uses absolute continuity of the testing law's projection; an exceptional length-null set cannot carry the tested sample. Choose a small constant \(a>0\) so that an initial value below \(e^{-n}\) forces all these densities below \(1/20\) on \(an\le j\le2an\), for large \(n\).

Take centers in that interval spaced \(4M\) apart. There are at least \(c_3 n/M\) centers for large \(n\). The conditional success bound for the \(A_M\) test implies that, outside a set of probability \(O(e^{-c_M n})\), at least \(c_4 n/M\) centers pass it. The constant \(c_4>0\) can be independent of large \(M\). Indeed for any positive \(s\) the conditional expectation of \(e^{-s{\bf1}_{\rm pass}}\) is at most \(1-c_2(1-e^{-s})\), and the earlier tests are measurable before each next test. Iterate and apply the exponential inequality with sufficiently small \(s\).

Set \(L=\lfloor an/2\rfloor\). By (M5) and a union bound, except with exponentially small probability all \(A_L\)'s at the centers differ from their respective densities by less than \(1/20\). Take \(M\) so large that \(\sum_{m\ge M}3e^{-c_1m}<1/10\). On the small-density event of (M4), each passing center must therefore witness some (M6) with \(M\le m<L\).

### Charging the rare events without a logarithmic loss

Attach one such witness interval to each passing center. Their union has length at least \(c_5n\), since they contain disjoint intervals of radius \(M\) about the selected centers. Greedily selecting longest intervals first gives a disjoint subfamily of total length at least \(c_5 n/3\). Indeed every discarded interval lies in the threefold enlargement of a selected one. All selected intervals lie in \([0,Cn]\).

For any specified disjoint family with lengths \(l_i=2(m_i+1)\), its probability of satisfying all (M6) is at most
\(\prod_i C e^{-c_1m_i}\le e^{-c_6\sum_i l_i}\) for a fixed \(c_6>0\) after increasing \(M\). Expose the intervals in increasing order and use the conditional bound after (M6). There are at most \(Cn/(2M)\) intervals. The number of such families is at most
\[
       \sum_{j\le Cn/(2M)}
           \binom{\lceil Cn\rceil+2j+1}{2j}
                          \le \exp\{O(n\log M/M)+o(n)\},
\]
by recording their ordered endpoints with possible repetitions where consecutive intervals touch. The center and test length are fixed by the endpoints. One final increase of \(M\) makes this entropy cost smaller than \(c_5 c_6 n/6\). This proves (M4). In particular the argument uses the exponentially accurate **finite** tests at successive lengths. Independence of infinitely specified density events would be unjustified.

## 3. The actual posterior on tilted typical codes

We will work on a fixed sufficiently small closed parameter interval about 1 and can shrink it finitely many times. Denote its interior by \(J\). Write \(W_w=W_w(q)\), \(q_w=\bar w q\), \(y_w=(y-c_w)/W_w\). We prove that for almost every single \(y\), for **every** \(r\in J\) there is a measure \(\pi_{y,r}\) supported on the fiber such that for \(\pi_{y,r}\)-almost every \(z\),
\[
 \begin{split}
       &z\text{ is generic for }\mu_r,\qquad
       \liminf_n\frac{-\log\pi_{y,r}[Z_n]}{n}\ge h_{\mu_r}+\int\phi\,d\mu_r,\\
       &\lim_n\frac{-\log\pi_y[Z_n]}{n}=-\int U\,d\mu_r ,
            \qquad Z_n=z|_n.                                  \tag{M8}
 \end{split}
\]
The two log probabilities refer to different measures. The last equality is the new step needed for actual local dimensions.

### The simultaneous conditional measures

Apply [Q6 and Q9](review-arcsine.md) to the analytic potential family in (M1). This is legitimate by taking the two test functions \(U,\Lambda\) with coefficients \(r-1,\tau(r)\). For the cylinder \(w\) of length \(n\), its projected \(\mu_r\)-subprobability density has the form
\[
     F_w(y,r)=\frac{a_w(r)}{W_w} b_w(y_w,r),\qquad
     a_w(r)=\exp S_n(\phi+rU+\tau(r)\Lambda)(wo) ,               \tag{M9}
\]
using a fixed reference tail \(o\). The version \(b_w\) is analytic in a complex neighborhood of the interval, supported spatially in \([0,1]\). Its supremum on a slightly smaller common complex neighborhood has an \(L^p\) envelope \(B_w\) of uniformly bounded norm, for some \(p>1\). For real \(r\), \(a_w(r)\asymp\mu_r[w]\) and \(b_w(\cdot,r)\) is bounded above and below by constant multiples of the \(\mu_r\)-projection density in chart \(q_w\), by Gibbs comparison. These latter bounds are length-almost everywhere at each fixed real \(r\).

As in the proof of Q10, for almost every \(y\in K_q\) the ratios \(F_w(y,r)/F_\varnothing(y,r)\) extend through possible isolated real zeros of the denominator, since the numerator is bounded between zero and the denominator for every real \(r\) by analyticity from rational parameters. The denominator is strictly positive at \(r=1\) almost everywhere on \(K_q\). Consistency and vanishing off the hulls define probabilities \(\pi_{y,r}\) on the exact fiber, with \(\pi_{y,1}=\pi_y\). At a parameter where the denominator has order of vanishing \(j\ge0\), differentiating through order \(j\) gives
\[
 \pi_{y,r}[w]\le C_{y,r}(1+n)^j
       \frac{\mu_r[w]}{W_w}\,B_w(y_w).                         \tag{M10}
\]
One can replace \(B_w(y_w)\) by the smaller quantity
\[
      B_{w,j}^{\mathbb R}(y_w)=
           \sum_{i=0}^j\sup_{r\ {\rm in\ interval}}
                      |\partial_r^i b_w(y_w,r)| ,
\]
up to a constant depending on \(j\). The polynomial in \(n\) bounds the derivatives of \(a_w\) relative to its value. A common strictly larger real interval is retained for estimates on derivatives.

For clarity, the simultaneous typicality argument from Q10 uses a parameter mesh of spacing \(1/n\). For two parameters this close, the corresponding length-\(n\) word masses differ by bounded factors by (M9). For each Hölder test \(V\) and fixed positive tolerance, deviations of \(S_nV(wo)/n\) from the mesh parameter's equilibrium mean have exponentially small total Gibbs mass, uniformly by the pressure deviation estimate. The means vary continuously. Thus integrating the sum of (M10) over the deviant words for the \(O(n)\) mesh points, omitting \(C_{y,r}\), costs at most \(C(1+n)^{j+1}e^{-c n}\). The same holds for \(B_w(y_w)>e^{\epsilon n}\) using its \(L^p\) norm. Sum in \(n\), take all integer \(j\) and a countable family of cylinder tests and tolerances. For almost every \(y\) the resulting series are finite. Each real parameter now uses its own finite constant and order in (M10). Borel–Cantelli under each \(\pi_{y,r}\) gives the first line of (M8).

### Removing the moving density error

At the base parameter, with the null sets fixed simultaneously in countably many words,
\[
          \pi_y[w]\asymp
                \frac{\nu[w]}{W_w}\,\frac{f_{q_w}(y_w)}{f_q(y)} .
                                                               \tag{M11}
\]
Here the base residual after a prefix is comparable to the unconditioned input by Gibbs bounds. For a fixed \(\epsilon>0\) set
\[
             E_w=\{x\in[0,1]: f_{q_w}(x)<e^{-\epsilon n}
                                      \text{ or } f_{q_w}(x)>e^{\epsilon n}\}.
\]
By (M4) and the real Gibbs comparison after (M9),
\[
                \int_{E_w} b_w(x,r)\,dx\le C_\epsilon e^{-c_\epsilon n}
                                                               \tag{M12}
\]
uniformly on the larger real interval. The high-density alternative follows by \(|\{f>e^{\epsilon n}\}|\le e^{-\epsilon n}\) and the uniform \(L^p\) projection bound. No corresponding smallness of a complex supremum is assumed.

For each integer \(j\ge0\), (M12) implies
\[
             \int_{E_w} B_{w,j}^{\mathbb R}(x)\,dx
                         \le C_{\epsilon,j}e^{-c_{\epsilon,j} n}.
                                                               \tag{M13}
\]
Indeed at arbitrary spatial \(x\), approximate derivative \(i\le j\) at each real parameter by the \(i\)-th forward difference, divided by \(h^i\), at a nearest mesh point of spacing \(h\). The pointwise error is at most \(C_j h B_w(x)\) by Cauchy's derivative bounds, uniformly over the mesh. The supremum of the finite differences is bounded by their sum of absolute values, at cost \(O_j(h^{-j-1})\) times the right side of (M12) upon integration. This uses nonnegativity at the finitely many real sample points. Taking \(h=e^{-c_\epsilon n/(j+2)}\) proves (M13), enlarging constants at bounded \(n\).

Now repeat the parameter-mesh argument of (M10), using \(B_{w,j}^{\mathbb R}\) and restricting to \(y_w\in E_w\). Each integral after changing variable to \(y_w\) gains the exponential factor from (M13); the \(W_w\) factors cancel and the mass sum at each mesh point is one. This is summable for each \(j,\epsilon\). Thus for almost every \(y\), for every \(r\in J\) and \(\pi_{y,r}\)-almost every history,
\[
                   \log f_{q_{Z_n}}(y_{Z_n})=o(n).
\]
By (M11) and genericity the second line of (M8) follows.

## 4. The Legendre transform

Analyticity in (M1) follows from the pressure gap and \(\int\Lambda\,d\mu_r>0\). The variational principle represents \(\tau\) as the infimum over invariant laws \(\omega\) of the affine functions
\[
             \frac{-h_\omega-\int\phi\,d\omega-r\int U\,d\omega}
                         {\int\Lambda\,d\omega}.
\]
This gives concavity, and differentiation yields (M1)'s expressions for \(\alpha_r,D_r\). The second derivative is minus the asymptotic variance of \(U+\tau'(r)\Lambda\) under \(\mu_r\), divided by \(\int\Lambda\,d\mu_r\). The variance of a centered Hölder function vanishes exactly for a Hölder coboundary in this setting: subtract the telescoping correction from the convergent sum of transfer iterates on the centered subspace to obtain orthogonal reverse martingale differences, which must then vanish in \(L^2\) and by continuity everywhere. This proves the strictness assertion.

For the upper bound on power sums, fix a rational \(s\in J\), shrinking \(J\) inside \((0,p)\) if necessary. By (M11) and the uniform \(L^p\) bound,
\[
 \int_{K_q} f_q(y)^s\sum_{w\in{\cal W}(t)}\pi_y[w]^s\,dy
       \le C_s\sum_{w\in{\cal W}(t)}\nu[w]^s W_w^{1-s}
       \asymp_s t^{\tau(s)}.                                  \tag{M14}
\]
For the comparison use
\(\nu[w]^s W_w^{1-s}\asymp \exp S_{|w|}(\phi+sU)(wo)
\asymp\mu_s[w]d_w^{\tau(s)}\).
Bounded distortion and strict positivity of \(\Lambda\) give \(d_w\asymp t\) on this stopping line. Markov and Borel–Cantelli on dyadic \(t\) imply that for almost every \(y\) the lower limit of the quotient in (M2) is at least \(\tau(s)\) for all such \(s\). Intermediate scales follow by refinement monotonicity of the power sums in each of \(s<1,\ s>1\). Concavity of the log sum divided by \(\log t<0\) as a function of order and continuity of \(\tau\) extend the lower-limit bound to real \(s\in J\) by bracketing with rational orders.

For any \(\alpha\) use the same rational-order bounds to count stopping cylinders whose mass is at least \(t^{\alpha+\epsilon}\). Their number is at most \(t^{-s(\alpha+\epsilon)+\tau(s)-o(1)}\). The level \(E_y(\alpha)\) is a countable union of pieces on which this inequality for the sampled mass holds at every sufficiently small dyadic scale with a common starting threshold. Upper box counting and countable stability of packing dimension bound its dimension by \(\inf_{s\in J}(s\alpha-\tau(s))\) whenever nonempty.

For the reverse inequalities use (M8). Along a \(\pi_{y,r}\)-typical sample the cost through \(n\) is \(n\int\Lambda\,d\mu_r+o(n)\). Cylinder scales are precisely the corresponding closed-ball scales in the ultrametric, and consecutive scale ratios are uniformly bounded below. Thus \(\pi_{y,r}\) gives full mass to \(E_y(\alpha_r)\), with its own lower local dimension at least \(D_r\). This gives the Hausdorff lower bound by mass distribution. Concavity makes \(s=r\) a minimizer for \(\alpha=\alpha_r\), proving (M3). Finally for any tolerance \(\epsilon>0\), at least half of \(\pi_{y,r}\) eventually lies in stopping cylinders of \(\pi_y\)-mass at least \(t^{\alpha_r+\epsilon}\) and \(\pi_{y,r}\)-mass at most \(t^{D_r-\epsilon}\). They contribute at least
\(\tfrac12 t^{-D_r+\epsilon+r(\alpha_r+\epsilon)}\)
to the order-\(r\) sum. Send \(\epsilon\downarrow0\) to get the opposite bound in (M2).

## 5. All positive orders and the finite transition

Take any one of
\[
                 \Lambda=1,\quad-\phi,\quad-\psi,\quad-\xi .
\]
For every sufficiently weak parameter in the stated strict regime there is a unique \(r_f>1\) with \(D_{r_f}=0\). Put \(\alpha_*=\tau'(r_f)>0\). Then almost surely in length on every prescribed chart the exponent in (M2), simultaneously at **all** \(r\ge0\), is
\[
                \tau_{\rm post}(r)=
            \begin{cases}
               \tau(r),&0\le r\le r_f,\\
               r\alpha_*,&r\ge r_f .
            \end{cases}                                         \tag{M15}
\]
Order zero counts positive posterior masses. Formula (M3) holds for \(0\le r<r_f\), with the infimum taken over all nonnegative orders using \(\tau_{\rm post}\). No point has lower local dimension below \(\alpha_*\). Section 6 gives existence at that endpoint. In particular the largest conditional mass satisfies
\[
             \max_{w\in{\cal W}(t)}\pi_y[w]=t^{\alpha_*+o(1)}.
                                                               \tag{M16}
\]
The finite transition concerns the **posterior** at an exact output. It is distinct from the integrability threshold of the projected input density.

### Where the root lies

Write \(L_0>0\) for the constant value of the chosen cost at zero strength, using the reversible representatives below. Let \(p_1=h_\nu-\chi_\nu>0\), \(p_2=\operatorname{Var}_{\rm as,\nu}(U)\). The [January expansion (D25)–(D26)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) with stationary rank gives
\[
 \begin{split}
  p_1&=O(\epsilon^4),\qquad p_2=B\epsilon^4+O(\epsilon^6),\quad B>0,\\
  P_{\rm top}(\phi+rU)
       &=(1-r)p_1+\tfrac12(1-r)^2p_2+O(\epsilon^6).
 \end{split}
\]
The estimate holds with derivatives on bounded \(r\)-intervals. Since \(\Lambda=L_0+O(\epsilon)\) in a Hölder norm, the implicit pressure equation gives on the same intervals, with derivatives,
\[
       \tau(r)=-P_{\rm top}(\phi+rU)/L_0+O(\epsilon^5),
       \qquad D_r=
          \frac{p_1+(1-r^2)p_2/2}{L_0}+O(\epsilon^5).             \tag{M17}
\]
These estimates follow also by integrating the pressure derivative in the cost direction, which is \(L_0+O(\epsilon)\) with bounded-interval \(r\)-derivatives of the error, and using \(\tau=O(\epsilon^4)\). Thus \(\tau''<0\) on every prescribed bounded interval after making the window sufficiently weak. Take a fixed large \(R_0\) using the uniform bound on \(p_1/\epsilon^4\) to have \(D_{R_0}<0\). Then \(D_r' = r\tau''(r)<0\) there for \(r>0\), while \(D_1>0\) exactly. There is one positive root and none further by concavity. In particular
\[
                     r_f^2=1+2p_1/p_2+O(\epsilon).
\]
Strict positivity of \(\tau'(1)\), strict concavity and \(\tau(1)=0\) imply \(\tau'(r_f)>0\): a first point of zero derivative above 1 would have positive value and hence already negative \(D_r\). Consequently \(P_{\rm top}(\phi+r_f U)<0\) since \(\tau(r_f)>0\). By (FC9), \(f_q\) has a uniform \(L^{p_*}\) bound for some \(p_*>r_f\). This supplies (M14) throughout the required interval, independently of the smaller integrability exponent in the analytic argument.

### Verifying the projection estimates for the whole tilted branch

For completeness we specify how the hypotheses of [bridges](bridges.md) and [fixed-chart](fixed-chart.md) extend to these inputs. Use the log minor potentials \(\varphi_i\) of bridges §6, also for \(i=3\) by the same contraction argument. Up to uniformly bounded errors on sums, the three potentials \(\psi,\phi,\xi\) are represented by
\[
       \varphi_1-\log 2,\qquad
       \varphi_2-2\varphi_1,\qquad
       \varphi_3-\varphi_2-\varphi_1.
\]
Indeed the cylinder probability is \(2^{-n}N_1\), the first width is comparable to \(N_2/N_1^2\), and the product of the first two widths to \(N_3/N_1^3\) by the bordered derivative minors [January (14)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md). Thus the representatives give the same pressures and Gibbs laws. Each has variations bounded by \(C\,0.51^j\) and differs from its constant zero-strength value by \(O(\epsilon)\) in the corresponding slightly weaker Hölder norm. These follow from the normalized wedge contractions at the three leading planes and the smooth coefficients in the log inner products. They are reversible on word sums up to bounded factors by transpose. Hence the equilibrium measures of (M1) for \(0\le r\le R_0\) are reversible, since reversal satisfies the same Gibbs bounds and is stationary. Their normalized log probabilities tend to the fair probabilities' logarithms in Hölder norm uniformly in this bounded interval, by the transfer gap. Their conditional tail densities are bounded above and below and have the \(O(0.52^j)\) suffix and tail variation estimates of bridges §6.

Work on a compact subinterval of \([0,r_f)\). The following checks allow the earlier estimates without assuming any new Fourier cancellation theorem for the tilted measures.

1. The uniform congestion exponent (1) of [intervals](intervals.md) is geometric. Together with the near-fair word masses it gives (B2), with arbitrarily small fixed loss after shrinking the weak window uniformly over \([0,R_0]\). In (B3) the two half words use the tilted law instead, still reversible and satisfying the same box mass estimate. In (B4) uniform Gibbs comparison for concatenations suffices. In (B7) the \(0.51^j\) mass bound, uniform conditional tail variation, and the already proved scale estimate (B4) are exactly the inputs for the sampled projective history. The geometry (B5), (B6), (B8) is unchanged. Thus (B9) and (B10) hold with all three laws replaced by \(\mu_r\). The uniform \(L^2\) box estimates for weighted futures use only (B2).
2. Now \(h_{\mu_r}-\chi_{\mu_r}=D_r\int\Lambda\,d\mu_r\) has a strictly positive minimum on this compact interval. The rare-heavy-word removal of FC10 therefore applies with a common positive drift margin, using pressure for the normalized potential of \(\mu_r\). The long-depth bound uses (B10) and the good word mass-to-width ratio. At short depths the change to (B16) uses reversibility, the weight \(1/g_{\bar w}\) can be frozen by the suffix and tail variation estimates, and \(\mu_r[w]/a_w\le C2^{2|w|}\) by the same width bound as for \(\nu\). All frozen signed-band estimates and the bounded-future-weight argument apply without change. The suffix summation in (FC11) still converges since \(\sqrt2(0.52)<1\).
3. The \(L^1\) transfer (FC12)–(FC13) uses these bounds and bounded overlap of the reversed stopping cylinders. This gives a positive fractional \(W^{s,1}\) order and uniform \(L^p\) bounds for some \(p>1\), by interpolation on the annuli as in Q6. In particular the projected densities are equivalent to length on the supports by the cylinder density-point proof of FC9. The analytic wavelet proof Q2–Q6 works locally about each such \(\mu_r\), giving the analytic and envelope estimates (M9) on a neighborhood. The required neighborhoods can be taken countably, even finitely per compact subinterval.

### Changing the testing law in (M4)

The \(L^1\)-closeness used in §2 was sufficient for a positive-probability good test. On the larger compact interval we instead use equivalence and compactness. The projected densities are continuous in the chart and real parameter in \(L^1\). Indeed the projection measures vary weakly by uniform chart convergence and continuity of Gibbs cylinder probabilities, and the uniform smoothing errors give \(L^1\) convergence. The chart family is compact, with isolated finite indices and infinite limits. Hence the integral of the pointwise minimum of the base and tilted densities has a strictly positive uniform lower bound. This uses their common support of positive length and equivalence there. It gives \(\Pr_{\mu_r}\{f_q(T_q(z))>\eta\}\ge\eta\) for some \(\eta>0\), by taking \(\eta\) less than half that lower bound. Rescale the good-test thresholds accordingly in §2. In fact (M4) now holds uniformly with **any two** inputs of this compact tilted family in the roles of base and testing law.

In §3, local analyticity around any real \(r\) replaces the neighborhood of 1. Equivalence gives positivity at each fixed local center, so the removable-zero argument applies. The common exceptional set is controlled by using countably many such intervals. This proves (M8) on the whole subcritical-in-order branch \(0\le r<r_f\). The upper bound (M14) uses \(p_*>r_f\) as above. At order zero integrate the number of hulls instead of powers of masses, using \(\sum_{w\in{\cal W}(t)} W_w\asymp t^{\tau(0)}\). Its lower bound follows from the typical tilted construction at zero, whose sampled cylinders have positive \(\pi_y\)-mass by (M8). The arguments of §4 now apply throughout \(0\le r<r_f\).

### Linear branch

For each \(s<r_f,\ s>0\), the largest posterior mass is bounded above by the \(s\)-power sum to the power \(1/s\). This gives the lower limit of its exponent at least \(\tau(s)/s\). Conversely the typical points for that order give upper limit at most \(\alpha_s\). Send \(s\uparrow r_f\) to prove (M16). For \(r\ge r_f\) use the two bounds
\[
             \max_w \pi_y[w]^r
                \ \le\ \sum_w\pi_y[w]^r
                \ \le\ \left(\sum_w\pi_y[w]^s\right)^{r/s}
\]
and send \(s\uparrow r_f\). This proves (M15), with the asserted minimum possible lower local dimension. The upper packing bound at the endpoint \(\alpha_*\) is zero by \(r_f\alpha_*-\tau(r_f)=0\).

## 6. Attainment of the minimum local dimension

The largest cylinders at different depths need not be nested. We show that on almost every fiber there is nevertheless a single code of local dimension \(\alpha_*\). This also gives the endpoint of (M3), with both dimensions zero.

Choose a sequence \(1<r_i\uparrow r_f\) and tolerances \(\epsilon_i\downarrow0\). Put \(\lambda_i=\int\Lambda\,d\mu_{r_i}\) and \(a_i=\lambda_i\alpha_{r_i}\), which converge to \(\lambda_*>0\) and \(a_*=\lambda_*\alpha_*\). For a chart \(p\) and output \(x\), write \(\pi^p_x\) for the posterior of the original input \(\nu\), \(\pi^p_{x,r_i}\) for the tilted posterior.

Call \((p,x)\) ready at index \(i\) and depth \(m\) if a positive fraction under \(\pi^p_{x,r_i}\) of its histories \(z\) satisfy, simultaneously for \(l\ge m\),
\[
 \left|-\frac{\log\pi^p_x[z|_l]}{l}-a_i\right|\le\epsilon_i,
 \qquad
 \left|\frac{S_l\Lambda(z)}l-\lambda_i\right|\le\epsilon_i.      \tag{M17a}
\]
Include also the test that the plus frequency be within \(\epsilon_i\) of \(\mu_{r_i}[+]\). Only countably many charts will be used, so versions can be chosen separately. At a fixed chart this test is measurable by integrating the indicator of countably many inequalities under the conditional law.

For \(x\) sampled from the projection of \(\mu_{r_i}\), failure of readiness has probability at most \(C_i e^{-c_i m}\), uniformly over \(p\). Indeed apply the ordinary Gibbs deviations to \(U,\Lambda\) and the plus indicator. The two density terms in (M11) have exponential log tails under this sampling, by (M4) and the high-density bound used in (M12). For the terminal density, condition first on the length-\(l\) prefix and use uniform Gibbs domination of the residual law. Sum in \(l\ge m\) and disintegrate. No uniform bound in \(i\) is needed.

The same failure bound, with changed constants, holds under the projection of \(\mu_{r_{i-1}}\), for \(i\ge2\). In fact for any set \(E\) with \(\mu_{r_i}\)-projected mass \(O(e^{-c_i m})\), its portion where the corresponding density is at least \(e^{-c_i m/2}\) has length \(O(e^{-c_i m/2})\). Use the uniform \(L^p\) bound for the preceding projection there. On the remaining portion use (M4) with the \(i\)-th law as base and preceding law as testing law. These two parameters belong to a compact subinterval strictly below \(r_f\), so §5 applies.

Consequently for \(\mu_{r_{i-1}}\)-almost every history in chart \(p\), at **all sufficiently large** depths \(n\) the residual chart and residual reading are ready at index \(i\) and depth \(\lceil\sqrt n\rceil\). Indeed the residual conditional input given any length-\(n\) word is uniformly dominated by \(\mu_{r_{i-1}}\), and the exceptional probabilities are summable in \(n\). Disintegrate at the initial reading. The resulting almost sure continuation assertion holds under \(\pi^p_{x,r_{i-1}}\) at length-almost every \(x\) of the support by equivalence to length.

Fix an initial \(q\) and exclude the null sets just described for all \(i\) and all charts obtained by finite prefixes, pulling them back to original output coordinates by the respective affine maps. Exclude also the null sets of the following comparison, for every \(w,u\):
\[
         \frac{\pi^q_y[wu]}{\pi^q_y[w]}
                        \asymp \pi^{q_w}_{y_w}[u]               \tag{M18}
\]
whenever the denominator is positive. This follows from the bounded likelihood ratio of the continuation given \(w\) to the original input, by disintegration at the residual reading. The bounds are independent of \(w,u\).

Begin with an \(r_1\)-typical conditional sample satisfying (M17a) eventually and the continuation assertion for \(r_2\). End this first segment at a sufficiently large length \(n_1\) so the residual chart is ready for \(r_2\) at depth \(\lceil\sqrt{n_1}\rceil\). Take a continuation there satisfying the readiness tests and the almost sure continuation assertion for \(r_3\), possible by positive conditional mass. Continue indefinitely, ending segment \(i\) at length \(n_i\ge 2 n_{i-1}\) chosen sufficiently large for the next step. All individual segment prefixes have positive base posterior by (M17a), monotonicity of cylinder probabilities and (M18). Compactness and shrinking hulls give a code on the exact original fiber.

By (M18) every complete segment contributes \(n_i(a_i+O(\epsilon_i))+O(1)\) to the base posterior log loss. The analogous cost and frequency statements follow from (M17a) and bounded variation of Hölder sums under changes after a prefix. Inside the next segment the same bounds apply at any length \(l\ge\lceil\sqrt{n_i}\rceil\); earlier its additional log loss is \(O(\sqrt{n_i})\) by monotonicity and the bound at that cutoff. Thus the limiting loss and cost per sign are \(a_*,\lambda_*\) at every depth, not just the segment ends. The code has local dimension \(\alpha_*\). Its limiting plus frequency is \(\mu_{r_f}[+]\in(0,1)\).

## 7. Actual rank and state distances

For \(\Lambda=-\psi\) the results also describe the posterior pushed to the ordinary stationary rank interval, with Euclidean balls and mesh power sums. Indeed the stopping cylinders have rank lengths comparable to \(t\), disjoint interiors, and bounded overlap with grid cells in both directions. At almost every \(y\) the posterior gives no mass to the countably many ambiguous rank endpoints, by disintegration. Splitting into boundedly many pieces and regrouping changes the positive-order sums, and the number of positive entries at order zero, by at most a fixed factor per order. The upper dimension bound uses the same counts on cells enlarged by one neighbor on each side, since such a triple contains the ball of radius \(t\) about any center in the middle cell. For the lower bound the typical codes in (M8), and the code in §6, have sublinear constant runs because the plus frequency has a limit strictly between zero and one. At depth \(n\) their distance to the nearer rank edge is therefore at least the rank cylinder length times \(e^{-o(n)}\), by the uniform lower bound on child ratios. This preserves their local exponents and the lower mass-distribution dimensions in the ordinary rank metric.

For \(\Lambda=-\xi\), on each fixed newest-sign part of the fiber the ultrametric and the actual predictive state distance are bi-Lipschitz equivalent by [January (D3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). The two parts have disjoint state images: at an opposite-sign collision the inner endpoint computation in the proof of (D3) gives third-coordinate difference \(4C_0\epsilon^2+O(\epsilon^4)\), with \(C_0>0\), since the ordered cone term has first component \(O(\epsilon^4)\). Hence the two compact parts, when present, have positive mutual distance. The local spectra transfer to the state metric as well.

These results determine the nonnegative-order branch. They do not assert a negative-order formalism for points of exceptionally small posterior mass, or any common null set for uncountably many initial charts. The strict input entropy excess is essential to the projected density and residual estimates used here.
