# A spectral threshold for moment concentration in reversible chains

## 1. A sharp inequality for nonnegative spectrum

Let \(P\) be a reversible Markov step on a stationary probability space. Its entries or Markov kernel are nonnegative. In addition suppose \(P\) is positive semidefinite as an operator. Fix a nonzero real eigenfunction \(g\), \(Pg=bg\) for \(0<b<1\). For \(p>1\) put
\[
      c=1-1/p,\qquad
      \frac{\cosh(cu/2)}{\cosh(u/2)}=\sqrt b,\qquad
      S_p(b)=\operatorname{sech}^2(u/2).
\]
Here \(u>0\) exists uniquely by the strictly decreasing ratio. In the notation of [the five-factor lower bound](five_lower.md), \(S_p(b)=D_p(\sqrt b)^2\).

**Theorem PS.** Whenever \(g\in L^{2p}\), one has
\[
                   \frac{\langle |g|^p,P |g|^p\rangle}
                              {\|g\|_{2p}^{2p}}\ >\ S_p(b)>D_p(b).
                                                               \tag{PS1}
\]
The first constant is optimal even for finite reversible stochastic matrices with nonnegative spectrum. Strict positivity of the transition entries is not required. The inequality uses only one prescribed step and no assumption on a stochastic square root.

### A scalar majorant

For \(u>0\), \(0<c<1\), define
\[
 B=\frac{c\sinh(cu)}{\sinh u},\qquad
 F(x)=\cosh(cx)-B\cosh x,\qquad
 C=\frac{F(u)-F(0)}2,\quad A=\frac{F(u)+F(0)}2 .
\]
Then \(B>0,\ C>0,\ A>0\), and for every real \(x\),
\[
               \cosh(cx)\le A+B\cosh x-C\cos(\pi x/u).          \tag{PS2}
\]
Equality holds at \(x=0,\pm u\).

For a proof, the quotient \(F'(x)/(x(u^2-x^2))\) on \(x\ge0\) extends to a positive increasing function of \(x\). Indeed, apart from a strictly positive constant \(cu/\sinh u\), it is the sum over \(0\le i<j\) of
\[
   \frac{(c^{2i+1}-c^{2j+1}) x^{2i}u^{2i}}
                   {(2i+1)!(2j+1)!}
              \frac{u^{2(j-i)}-x^{2(j-i)}}{u^2-x^2}.
\]
This follows by pairing the terms in \(\sinh(cx)\sinh u-\sinh(cu)\sinh x\). The divided difference is a polynomial with nonnegative coefficients, and the series converges locally uniformly by the factorial bounds. In particular \(F\) increases on \([0,u]\) and then decreases. Also \(B<c^2\), so \(F(0)>0\).

Put \(t=x/u\ge0\). On \([0,u]\) the fraction of the integral of \(F'\) accumulated through \(x\) is at most that for the weight \(y(u^2-y^2)\) alone. This is the inequality for a nondecreasing change of density, obtained by comparing its averages on the two pieces. Beyond \(u\), the same increasing quotient is at least its average on \([0,u]\), while the polynomial weight is negative. Integrating gives in both cases
\[
        \frac{F(x)-F(0)}{F(u)-F(0)}
                     \le 2t^2-t^4\le\sin^2(\pi t/2).
\]
For the last inequality use \(|\cos(\pi t/2)|\le|1-t^2|\). On \([0,1]\) the function \(z\mapsto\cos(\pi\sqrt z/2)\) is convex, by \(\sin y-y\cos y\ge0\) there, so it lies below its endpoint chord. For \(t>1\) use the derivative bound \(\pi/2\) and \(t+1>2\). Evenness proves (PS2).

### Pair law and the role of operator positivity

Let \(X,Y\) be a stationary step and \(a=|g(X)|,\ d'=|g(Y)|\). Push the measure
\[
             (ad')^p\,d\mathbb P/\mathbb E|g|^{2p}
\]
on \(ad'>0\) forward by \(x=p\log(a/d')\), calling the resulting measure \(\nu\). It is finite and symmetric. Its mass is the left side of (PS1). One has
\[
 \int\cosh x\,d\nu\le1,\qquad
 \int\cosh(cx)\,d\nu=\frac{\langle |g|^{2p-1},P|g|\rangle}
                               {\mathbb E|g|^{2p}}\ge b .
\]
The first inequality allows zero endpoints, the second uses \(P|g|\ge|Pg|\). Moreover
\[
      \int\cos(sx)\,d\nu\ge0\qquad(s\in\mathbb R),
\]
by testing positivity of the step on \(h=|g|^{p+isp}\), with \(h=0\) when \(g=0\). Thus (PS2) gives \(b\le A\nu(\mathbb R)+B\). Since
\[
     b=\frac{1+\cosh(cu)}{1+\cosh u},
       \qquad A=\tfrac12(1+\cosh u)(b-B),
\]
we obtain \(\nu(\mathbb R)\ge2/(1+\cosh u)=S_p(b)\).

Equality would force both the zero-endpoint deficit and the triangle deficit to vanish. Reversibility would then give \(P|g|=0\) almost everywhere on \(g=0\), and the triangle deficit would give \(P|g|=b|g|\) on its complement. Integration contradicts \(b<1\) and \(g\ne0\). For the finite-sector spectrum and the sharp variant at an arbitrary lower spectral floor see [the independent review](review_spectral.md).

To compare with the indefinite-spectrum constant, use strict concavity of \(x\mapsto\cosh(c\operatorname{arcosh}x)\) on \([1,\infty)\), as derived in [F5c](five_lower.md). Averaging its values at \(1,\cosh u\) gives a strict inequality below its value at their average. Dividing by that average gives \(b<S_p(b)\cosh(c\operatorname{arcosh}(1/S_p(b)))\), which is equivalent to the stated strict inequality.

## 2. Extremizers approached by finite chains

Write \(\beta=\sqrt b,\ r=\exp(u/(2p))\), and \(\rho=r^{-2p}\). Put \(a_0=1/(1+\rho)\). Thus
\[
       a_0(r^{-1}+\rho r)=\beta,\qquad
                     2a_0\sqrt{\rho}=\operatorname{sech}(u/2).
\]
Use vertices \((\sigma,k)\) with \(\sigma=\pm1,\ 0\le k\le L\). Keep the sign on every step except at the root level. On \(1\le k<L\) move inward with probability \(a_0\) and outward with \(a_0\rho\). At \(L\) move inward with probability \(a_e=a_0(1-\rho r)\) and otherwise hold. At 0 move outward with probability \(a_0\rho\), and remain at level 0 with probabilities \((a_0\pm a_0/r)/2\) for keeping and reversing the sign, respectively. Denote this half step by \(Q\).

The reversible weights at each sign, before common normalization, are \(\rho^k\) for \(k<L\) and \(\rho^L a_0/a_e\) at \(L\). The vector \(g(\sigma,k)=\sigma r^k\) satisfies \(Qg=\beta g\) including at both endpoints, by the choice of \(a_e\) and the signed split at zero. Hence \(P=Q^2\) is a reversible stochastic positive semidefinite example with the required eigenvalue. With \(H=|g|^p\) one has \(QH=2a_0\sqrt{\rho}\,H\) away from the two end levels. Each interior level has the same unnormalized squared norm mass for \(H\), and both endpoints contribute \(O(1)\) independently of \(L\), also after applying \(Q\). Consequently
\[
           \frac{\langle H,PH\rangle}{\|H\|^2}
             =\frac{\|QH\|^2}{\|H\|^2}
             =S_p(b)+O(1/L).
\]
The finite family certifies the sharpness of an inequality. Every model in it uses a fixed nonzero jump spacing, by placing the signs in consecutive slots on a line. No limiting model is used to claim equality of observations. \(\square\)

## 3. Implication for five observations

**Corollary PS3.** For a positive semidefinite competing step, replace the upper condition \(\theta<D_3(b)\) in [F5c](five_lower.md) by the weaker condition
\[
                           \theta<S_3(b).
\]
All remaining hypotheses and conclusions persist.

Indeed the orthogonal spectral splitting in F5c gives
\[
 (S_p(b)-\theta)\|g\|_{2p}^{2p}\le
    (1-\theta)\left(\|g\|_p^{2p}
        +\sum_i\|g_i\|_4^2\|g\|_{4p/3}^{2p}\right).
\]
The fourth data bound every \(\|g_i\|_4\) by Jensen at the observed positive eigenvalue. First take \(p=3\), then \(p>3\) sufficiently close to 3 by continuity, obtaining the required uniform \(L^{6+\epsilon}\) control. The compactness and limiting argument of F5c now applies. More generally, for each \(2<p\le3\) and \(\theta<S_p(b)\) this procedure gives \(L^{2p+\epsilon}\) control: the first application at \(p\) uses \(4p/3\le4\), and a small increase still has \(4(p+\epsilon')/3<2p\).

The optimal constant of the Rayleigh inequality alone does not determine the optimal threshold for the entire five-observation problem. The latter compares all high spectral coordinates, and tightness of measured fifth powers is weaker than the square-integrability of a cubic state used by the argument of F5.


## 4. Quantitative escape at the fifth-moment threshold

Let \(f\) be a smooth normalized simple first eigenfunction of positive energy \(\lambda\). Use time \(\tau>0\), \(b=e^{-\tau\lambda}\), and write \(b_2=e^{-\tau\lambda_2}\) for the next smooth multiplier below \(b\). Suppose \(f^2\) has infinite spectral support. Let \(w_2\) be the largest multiplier below \(b\) with a nonzero projection of \(f^2\), so \(w_2\le b_2\), with equality in the generic class. Use the full two-dimensional band \(1,f\). Write \(X_i=\langle f^2,K^i f^2\rangle\).

**Theorem PS5.** For every
\[
                 \max\{b_2,S_{5/2}(b)\}<\theta<b                 \tag{PS3}
\]
there are a fixed finite jump bound on the full lattice \(a\mathbb Z\), a fixed positive probability floor on its nonzero jumps, and bounds for every absolute moment of every fixed order less than five, with the following property. For every integer \(M\ge1\) and every finite real symmetric \(M\times M\) matrix \(T\), one positive semidefinite reversible step with those bounds and a bounded normalized eigenprobe \(g\) matches the unit, band action, cubic, fourth entries \(X_i\), \(1\le i\le M\), and has reduced fifth matrix \(T\) on this square. Its complementary spectral top is at most \(\theta\). Each candidate has the entire required cutoff. Thus the choice \(\theta\) can be made before the number and values of the tests are supplied.

Conversely, any class of positive semidefinite steps with fixed upper complementary spectral bound \(\theta<b\) and these interpolation properties must have
\[
                \theta\ \ge\ \max\{w_2,S_{5/2}(b)\}.              \tag{PS4}
\]
When \(w_2=b_2\), the infimum of possible hidden spectral tops for **free interpolation of the fifth array** is exactly the maximum in (PS4). This characterizes a family of problems, not the mere fitting of one fixed smooth fifth array at arbitrary horizons.

**Proof of the upper bound.** Use [F5e](review_escape.md) with the growing segment and the two additional scalar channels of [F5d](five_lower_escape.md), at the endpoint choice \(r=\rho^{-1/5}\). We detail the parameter choices and spectral radii since the issue here is a specific target \(\theta\). Put \(\beta=\sqrt b\). In the notation of F5d set \(p_0'=(1-h)/(1+\rho)\) for its segment transition probability toward the origin. Use \(x=-\tfrac12\log \rho\). For \(z=1-2/5\),
\[
       \eta=h+(1-h)\operatorname{sech}x,\qquad
       R_0=h+(1-h)\frac{\cosh(zx)}{\cosh x}
             =h+p_0'/r+p_0'\rho r .
\]
At \(h=0\), choose \(x_*>0\) with \(\cosh(zx_*)/\cosh x_*=\beta\). Then \(\eta^2=S_{5/2}(b)<\theta\). Take first \(x\) slightly smaller and then \(h>0\) sufficiently small. This gives simultaneously
\[
                     \eta<\sqrt\theta<\beta<R_0 .
\]
In particular the channel scaling \(\beta/R_0\) is strictly below one and all positivity margins used in F5d are available.

Choose the core geometric parameter \(s>0\) and exterior probability \(\delta>0\) sufficiently small that
\[
              \max(6s+s^2,\eta)+s+\sqrt\delta<\sqrt\theta ,
\]
as well as all the strict conditions in F5d Sections 3–4. In particular choose the two local channel multipliers in a fixed interval \((0,u_*)\) with \(u_*<\sqrt\theta\). Choose the core smooth truncation after \(s\) as in CF. All its retained but unobserved channels have half-step norm at most \(\sqrt{b_2}<\sqrt\theta\). The residual Jacobi block has smaller norm. The two connecting bonds, the mean and scalar channels on the root-vanishing subspace and their lower spectrum are controlled by exactly the displayed inequality, as in F5d. The perturbation allowance for the finite Jacobi tuning in F5e can be chosen uniformly small enough to keep its norm strictly below \(\sqrt\theta\), since changing off-diagonals by at most \(\epsilon\) costs at most \(2\epsilon\) in norm. The local cubic rotation does not change the spectrum. Thus squaring gives a positive step with hidden norm strictly below \(\theta\). The other choices and moment bounds are as in F5e. This proves (PS3).

**Proof of necessity.** The prescribed fourth entries after subtracting the stationary and observed contributions are
\[
                    X_i-1-b^i\left(\int f^3\right)^2 .
\]
The corresponding discrete spectral measures have support in \([0,\theta]\). The ratio of consecutive positive moments of any such measure is at most \(\theta\). The smooth ratios tend to \(w_2\) by isolation of their largest occupied atom. Agreement through each finite horizon forces \(\theta\ge w_2\) even when the models vary.

If \(\theta<S_{5/2}(b)\), the fixed \(X_2\) and the one-probe case of Section 3 give a common absolute fifth moment bound. Indeed \(b^2g^2\le P(g^2)\) gives \(\|g\|_4^4\le b^{-4}X_2\). For \(p=5/2\) the right side of the spectral inequality involves only norms through order four. By stationarity and Hölder every fifth entry is now uniformly bounded, contradicting free prescription already at \(M=2\). This proves (PS4). \(\square\)

For a specified generic smooth record the estimates so far give finite stable exclusion below \(S_3(b)\), exclusion already from the fourth data below \(w_2\), and exact finite interpolation above \(\max\{b_2,S_{5/2}(b)\}\). In particular if \(w_2=b_2\ge S_{5/2}(b)\), the infimum for the individual finite-list problem also equals \(b_2\). At the other end the proof leaves a possible gap because uniform integrability of fifth powers need not imply the \(L^2\) bound on a propagated triple used in F5.


The [endpoint theorem](lead_endpoint.md) determines attainment for free prescription. For a specified smooth array, [PFT](five_tails_psd.md) further strengthens the lower bounds using the observed fourth-order spectrum.
