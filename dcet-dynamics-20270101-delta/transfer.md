# The pressure function in the Hausdorff dimensions of one innovation

One binary innovation, read at \(k\) different discounts, almost fills \(k\) dimensions vertically, for **every** sufficiently large discount along each fixed ray. The error in the Hausdorff dimension of its rank graph is exponentially small compared with the entire analytic pressure expansion. Thus a sequence of graph dimensions determines the pressure germ without access to any individual point on the graphs. Neither random discounts nor nonarithmetic assumptions are needed. The proof uses finite-resolution Fourier cancellation followed by an exact iteration over conditional laws.

## 1. Statement

Use the stationary binary setup of [L2 in the January edition](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity2.md). In particular the normalized log conditional probability \(\psi(sz)=\log p_s(z)\) is Hölder and both symbol probabilities are uniformly positive. Let \(\nu\) be its stationary law, \(X\) its lexicographic rank, and let
\[
 U(sz)={\bf1}_{s=+}-p_+(z),\qquad
 R_\lambda=(1-\lambda)\sum_{j\ge0}\lambda^j U\circ\sigma^j .
\]
The transfer equations \({\cal L}R_\lambda=\lambda R_\lambda\) and \(R_\lambda(+z)-R_\lambda(-z)=1-\lambda\) determine this function among bounded functions. The constant contrast and the discount are choices.

Fix any positive integer \(k\) and distinct positive numbers \(\beta_1,\ldots,\beta_k\). Put \(B=\sum_i\beta_i\), \(\lambda_i=e^{-a\beta_i}\), and let \(\Gamma_a\) be the graph of \((R_{\lambda_i})_{1\le i\le k}\) over stationary rank. Write
\[
              P(u(t)\psi)=t,\qquad u(0)=1 .
\]
Here \(P\) is full-shift pressure. Constants below can depend on the fixed process and ray.

**Theorem T.** There are \(C,c,a_0>0\) such that for every \(0<a<a_0\),
\[
 k+u(aB)-Ce^{-c/a}
 \ \le\ \dim_H\Gamma_a
 \ \le\ \overline{\dim}_B\Gamma_a
 \ \le\ k+u(aB).                                             \tag{T1}
\]
For the measure sampled at uniform rank, almost surely,
\[
 k+1-\frac{aB}{h_\nu}-Ce^{-c/a}
 \ \le\ \underline{\dim}_{\rm loc}
 \ \le\ \overline{\dim}_{\rm loc}
 \ \le\ k+1-\frac{aB}{h_\nu}.                                \tag{T2}
\]
The vertical distribution satisfies a ball bound \(C_a s^{k-Ce^{-c/a}}\) at every radius \(s\le1\). The bound applies to all normalized restrictions defined below, uniformly over finite prefixes and nearby Gibbs tilts.

Both conclusions about graph dimensions also hold for any fixed Hölder observable \(V\) in place of \(U\) with positive asymptotic variance under \(\nu\). A constant mean need not be subtracted. For \(U\) the variance condition is automatic since distinct shifts are orthogonal and \(\int U^2\,d\nu=\int p_+p_-\,d\nu>0\). In particular, the theorem for the innovation holds for biased independent symbols as well. In that example the raw conditional probability is constant and fails the variance test.

## 2. Exact restriction and Fourier cancellation

Let \(D=\operatorname{diag}(e^{-a\beta_i})\), and use the unnormalized sums \(S_i(z)=\sum_{j\ge0}e^{-a\beta_i j}V(\sigma^j z)\). The omitted factors are a nonsingular linear change for each fixed \(a>0\). For a finite prefix \(p\), write \(v_j\) for its last \(j\) letters. Fix a reference tail \(o\) and put
\[
 F_{p,i}(z)=S_i(z)+H_{p,i}(z),\qquad
 H_{p,i}(z)=\sum_{j=1}^{|p|}e^{a\beta_i j}
                   [V(v_j z)-V(v_j o)] .
\]
If \(\operatorname{var}_n V\le C\theta^n\), \(\theta<1\), then the corrections have uniformly bounded Hölder norm in the metric \(\theta^{|x\wedge y|}\) for all sufficiently small \(a\). Enlarge \(\theta\) if needed for the potential. Splitting the series at a word \(w\) of length \(m\) gives
\[
                 F_p(wz)=A_{p,w}+D^m F_{pw}(z),                \tag{T3}
\]
with \(A_{p,w}\) independent of \(z\).

Sample the input by the equilibrium law \(\xi\) of \(\tau\psi\) for \(\tau\) near 1, keeping \(V\) and the rank fixed. Denote by \(\xi_p\) the residual tail law conditional on \(p\), and by \(\mu_p=(F_p)_*\xi_p\). All \(\mu_p\) are supported in the Euclidean ball of radius \(M=C/a\), chosen at least 1. If \(g_\tau\) is the normalized log potential, \(d\xi_p/d\xi\) is proportional to \(\exp(S_{|p|}g_\tau(pz))\), where here \(S_n g\) denotes a Birkhoff sum. Summability of the geometric variations gives a uniform bound for these densities in Hölder norm. All constants can be uniform in a small closed interval of tilts by the full-shift Ruelle spectral gap and perturbation of its simple eigenvalue.

**Frequency estimate.** For fixed \(\delta>0\) sufficiently small there is \(\gamma>0\) such that
\[
       \sup_{p,\ |\zeta|\ge\delta}
            |\widehat\mu_p(\zeta)|\le C e^{-\gamma/a}.          \tag{T4}
\]
This is a small uniform ceiling, with no assertion of decay to zero as frequency tends to infinity at fixed \(a\).

To prove it, first suppose \(\delta/2\le|\zeta|\le\delta\). On the Hölder space let \(L_b f=L(e^{ibV}f)\), with \(L\) the normalized operator for \(\xi\). For real \(|b|\) small its simple leading eigenvalue \(\kappa(b)\) has modulus at most \(e^{-c_0 b^2}\). Indeed the first two derivatives of \(\log\kappa\) at zero are \(i\int V\,d\xi\) and minus the asymptotic variance. These identities follow by differentiating the logarithm of \(\int L_b^n1\,d\xi\) near zero and dividing by \(n\), using the analytic spectral splitting. The variance stays strictly positive on the chosen tilt interval.

For any finite small real sequence \(b_0,\ldots,b_{l-1}\),
\[
 \|L_{b_{l-1}}\cdots L_{b_0}\|
 \le C\exp\left(C\sum_{j<l-1}|b_{j+1}-b_j|
                         -c_0\sum_{j<l} b_j^2\right).           \tag{T5}
\]
For detail, conjugate the splitting by the invertible map \(P_bP_0+(I-P_b)(I-P_0)\) for the leading projections \(P_b\), mapping the splitting at zero to that at \(b\). On the complementary block use an equivalent norm in which the zero-frequency operator contracts strictly, obtained by taking \(\sup_{n\ge0}q^{-n}\|L^n f\|\) for \(q\) between its complementary spectral radius and 1. The maximum norm of the two blocks then gives a bound \(e^{-c_0b^2}\) after shrinking the interval. Consecutive changes of basis cost \(1+O(|b_{j+1}-b_j|)\). The same construction works locally uniformly by continuity in \(\tau\), or by first identifying all splittings with that at \((\tau,b)=(1,0)\).

Apply (T5) to \(b_j=\sum_i\zeta_i e^{-a\beta_i j}\), \(0\le j<\lceil1/a\rceil\). Total variation is bounded and \(\sum b_j^2\ge c|\zeta|^2/a\), since the limiting Gram matrix of \(e^{-\beta_i t}\) on \([0,1]\) is positive definite. This uses distinct rates, even though the observable is identical in every coordinate. The initial function is \((d\xi_p/d\xi)e^{i\zeta\cdot H_p}\), uniformly Hölder bounded. The remaining phase after these terms is a function of the residual tail of modulus 1. Integrating by the transfer identity proves (T4) on the annulus. For larger frequencies, split by (T3) at the first \(m\) with \(|D^m\zeta|\le\delta\). This norm is at least \(\delta/2\) for small \(a\). Average the conditional estimates with the translation phases to finish (T4).

## 3. Passing from a Fourier ceiling to arbitrarily small balls

This step is needed even for \(k=1\). Direct Fourier inversion of (T4) alone would leave an additive error that eventually exceeds the desired mass bound.

Choose \(m=\lceil\kappa/a^2\rceil\) for a sufficiently small fixed \(\kappa>0\). Write \(Q=D^m\), \(d=\det Q\), \(t=\|Q\|\) and \(b=\min_i\beta_i\), so that \(t=e^{-amb}\). Let \(G\) be standard Gaussian in \(\mathbb R^k\). For each prefix let \(f_p\) and \(g_p\) denote the densities after adding independent \(t^2G\) and \(t^2QG\), respectively, to a sample of \(\mu_p\). Then
\[
 \|f_p\|_\infty+\|\nabla f_p\|_\infty\le C,\qquad
                     \|g_p-f_p\|_\infty\le C t^4 .              \tag{T6}
\]
Indeed at \(|\zeta|<\delta\) the Gaussian multipliers differ by \(O(t^4|\zeta|^2)\). Outside this ball the Fourier integrals for the densities and the first derivative of \(f_p\) are bounded by
\[
           C e^{-\gamma/a}\big(d^{-1}t^{-2k}+t^{-2(k+1)}\big)
                  \le Ct^4
\]
by (T4) and a small enough \(\kappa\).

Use the positive linear operator
\[
 ({\cal A}W)_p(x)=d^{-1}\sum_{|w|=m}\xi_p[w]\,
                    W_{pw}(Q^{-1}(x-A_{p,w})).
\]
Equation (T3) gives **exactly** \({\cal A}f=g\). Let \(I\) be the indicator of the radius-\(2M\) ball about zero, for every prefix. The support of \({\cal A}I\) lies in this ball since \(|A_{p,w}|\le M+tM\) and \(t<1/3\). Moreover, with \(B_R\) the radius-\(R\) ball about zero,
\[
 \begin{split}
 ({\cal A}I)_p(x)
 &\le d^{-1}\mu_p(x+QB_{3M})\\
 &\le C d^{-1}\int_{x+QB_{4M}}g_p(y)\,dy\\
 &\le C M^k\big(f_p(x)+C Mt\big).                             \tag{T7}
 \end{split}
\]
The first line includes all continuations of each contributing block. The second uses \(\Pr(|t^2G|\le M)\) bounded below, and the third follows from (T6).

Thus the positive padding \(W_p=(f_p+t)I\) satisfies
\[
                 {\cal A}W\le L W,\qquad
                 L=1+C M^{k+1}t .
\]
Indeed inside the ball the upper bound is \(f_p+Ct^4+CtM^k(f_p+CMt)\), and outside it both sides vanish. Since \(W\ge t I\), iteration gives \({\cal A}^n I\le C t^{-1}L^n\). If a sample lies in \(x+Q^n B_M\), the residual center after \(n\) blocks lies in \(B_{2M}\). Applying (T3) at those blocks shows
\[
              \mu_p(x+Q^n B_M)\le C t^{-1}d^n L^n .
\]
For \(0<s\le1\) choose the least \(n\) with \(Mt^n\le s\). Cover the radius-\(s\) ball by \(C s^k/(M^k d^n)\) translates of \(Q^n B_M\), using the coordinate axes. This proves
\[
 \mu_p(B(x,s))\le C_a s^{k-\varepsilon_a},\qquad
 \varepsilon_a=\frac{\log L}{|\log t|}\le C e^{-c/a}.            \tag{T8}
\]
All these estimates are uniform over prefixes and nearby tilts. Neither a density at infinite resolution nor exact dimension \(k\) is asserted.

## 4. Graph estimates

Write \(l_w=\nu[w]\). The Gibbs bounds imply \(l_w\asymp \exp(S_n\psi(wz))\) at length \(n\), and child ratios are uniformly bounded away from 0 and 1. Also \(l_w\le (1-\eta)^n\) by the conditional probabilities for some \(\eta>0\). Stop at lengths first below \(s\), so \(l_w\asymp s\). Only boundedly many stopped intervals meet a horizontal ball of radius \(s\). For small enough \(a\), all the axes of \(D^n\) are at least \(s\) on this stopping line, up to fixed factors.

By (T3) a stopped graph piece can be covered by \(C_a s^{-k} e^{-naB}\) radius-\(s\) balls. For \(\tau=u(aB)\), the Gibbs bound gives \(\xi[w]\asymp l_w^\tau e^{-naB}\). Summing proves the box upper bound in (T1). Conversely, the conditional probability inside \([w]\) of any vertical radius-\(s\) ball is at most
\[
                         C_a s^{k-\varepsilon_a} e^{naB}.       \tag{T9}
\]
Indeed its inverse image in \(F_w\) coordinates fits in \(C_a e^{naB}\) balls of radius \(s\), and (T8) applies. Multiplying (T9) by \(\xi[w]\) and summing over only the horizontally relevant intervals gives the lower bound in (T1) by the mass distribution principle. The two rank conventions differ only at a countable set of coded endpoints and have the same closure.

For (T2), almost every sample lies at distance \(e^{-nh_\nu+o(n)}\) from the nearer edge of its depth-\(n\) interval, by the Gibbs law, the ergodic theorem and sublinear constant runs. At radius \(e^{-N}\) a graph ball therefore forces agreement through \(n=\lfloor(1-\epsilon)N/h_\nu\rfloor\) for any fixed small \(\epsilon>0\) and sufficiently large \(N\). Use (T9) with this prefix, of mass \(e^{-nh_\nu+o(n)}\), and send \(\epsilon\downarrow0\).

For the matching local upper bound use \(n=\lceil(1+\epsilon)N/h_\nu\rceil\). Restrict to prefixes of mass between \(e^{-n(h_\nu+\delta')}\) and \(e^{-n(h_\nu-\delta')}\), where \(\delta'>0\) is small enough that their lengths are at most \(e^{-N}\). They eventually contain almost every sample. Their graphs need at most \(C_a\exp(n(h_\nu+\delta')+kN-naB)\) balls of radius \(e^{-N}\), by the rectangle bound. Discard balls of mass below the reciprocal of this bound times \(e^{-\epsilon N}\). Their combined masses are summable. Almost every center therefore has at least this much mass within radius \(2e^{-N}\) eventually. Sending both tolerances down to zero proves (T2).

## 5. What can be recovered

For exact dimension readings \(D(a)=\dim_H\Gamma_a\) at **any** sequence of known \(a\downarrow0\) on the fixed ray,
\[
 h_\nu=\lim\frac{aB}{k+1-D(a)},\qquad
 D(a)=k+1-\frac{aB}{h_\nu}
       +\frac{\operatorname{Var}_{\rm as}(\psi)}{2 h_\nu^3}(aB)^2
       +O(a^3).
\]
Indeed \(P'(1)=-h_\nu\) and \(P''(1)=\operatorname{Var}_{\rm as}(\psi)\) for \(P(\tau\psi)\). Successively subtracting the Taylor terms and dividing by the next power recovers every coefficient of \(u\), by (T1). Inverse series then recover the entire pressure germ. Analyticity along the real axis determines \(P(\tau\psi)\) for every real \(\tau\), including all Rényi entropy rates via \(P(\tau\psi)/(1-\tau)\) for \(\tau\ne1\), by Gibbs comparison. This uniqueness argument gives no stable analytic continuation from noisy readings.

Pressure alone cannot recover the law. For \(p\ne1/2\) in \((0,1)\), the independent process with bias \(p\) and the symmetric two-state Markov process with probability \(p\) of repeating have identical pressure \(\log(p^\tau+(1-p)^\tau)\), by the common row sum of the entrywise powered transition matrices. Their one-symbol marginals differ. Consequently their graph dimensions along every fixed ray agree to every algebraic order. This does not assert equality of the smaller residual terms. The local jump inverse in L2 retains more data.

All bounds concern fixed positive discounts and the original unit symbolic step. The inverse varies the chosen eigenvalues, leaving the process and its spacing unchanged. Distinct \(\beta_i\) are essential for the joint result with one scalar observable. Repeated rates give repeated coordinates.

### Background

The classical input is the [Ruelle spectral gap for a mixing finite-state shift and Hölder potentials](https://armj.math.sunysb.edu/html-articles/Files-2015-2024/16-52/), together with simple-eigenvalue perturbation. For comparison, [Kleptsyn, Pollicott and Vytnova](https://arxiv.org/abs/2102.07714) develop dimension bounds by positive test functions for stationary iterated function schemes. Here a whole family of smoothed conditional distributions supplies the test functions, with anisotropic scaling and arbitrary Hölder memory. No priority claim is made.
