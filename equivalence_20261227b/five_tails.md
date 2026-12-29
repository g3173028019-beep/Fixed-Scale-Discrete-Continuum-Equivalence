# The visible square controls the critical moment of an unbounded eigenprobe

## 1. Result at one fixed step

The obstruction [F5](five_lower.md) applies once a putative exact line comparison has an \(L^{6+\varepsilon}\) probe. For stability of fifth moments a uniform \(L^{5+\varepsilon}\) estimate is much easier to obtain. This note bridges the two exponents under a condition on the **observed fourth-order spectral measure**, even if the rest of the chain has much higher unobserved spectrum.

Let \(P\) be a stationary reversible Markov operator on a probability space, \(Pg=bg\), \(0<b<1\), \(\|g\|_2=1\), and write
\[
           m=\mathbb E g^3,\qquad F=g^2-1-mg .
\]
Assume \(g\in L^p\) for some \(p>4\). The spectral measure of \(F\) is assumed supported in \([0,\lambda]\), \(0\le\lambda<1\), with finitely many support points above each positive threshold. An atom at zero is allowed. No compactness or positivity in quadratic form of the full operator is required.

For \(s>2\) let \(t>0\) solve the strictly decreasing equation
\[
     b=\frac{\cosh((s-1)t)}{\cosh(st)},\qquad
     H_s(b)=\frac{\cosh((s-2)t)}{\cosh(st)}=2b\cosh t-1 .       \tag{T1}
\]
The function \(H_s(b)\) decreases strictly with \(s\) at fixed \(b\). Indeed the ratio defining \(b\) equals \(\cosh t-\tanh(st)\sinh t\), decreasing in \(s\) and \(t\), so \(t\) decreases. The limit for \(s\to\infty\) is \(b^2\), since \(t\to-\log b\). To see the latter, the ratio lies between \(e^{-t}\) and \(2e^{-t}\), and converges uniformly to \(e^{-t}\) on the resulting compact \(t\)-range. In particular \(H_s(b)>b^2\).

**Theorem FT.** If the critical moment \(p_*=\sup\{p:g\in L^p\}\) is finite, then
\[
                            \lambda\ge H_{p_*/2}(b).             \tag{T2}
\]
This includes the case in which \(g\in L^{p_*}\). In particular \(\lambda\le b^2\) forces every finite moment. If \(\lambda<H_3(b)\), then \(g\in L^{6+\varepsilon}\) for some \(\varepsilon>0\).

At \(s=3\), \(H_3(b)\) is the unique \(h\in(0,1)\) satisfying
\[
                    b^2=\frac{h(1+h)^2}{1+3h}.                 \tag{T3}
\]
This follows from the triple-angle identities and \(h=1/(4\cosh^2 t-3)\).

## 2. Spectral support of one orbit

Suppose \(p_*=2s<\infty\). Then \(F\in L^q\) for all \(q<s\). For every \(\lambda<\rho<1\) and \(2\le q<s\),
\[
                          \|P^n F\|_q\le C_{q,\rho}\rho^n .     \tag{T4}
\]
The fact that \(\rho\) can be fixed as \(q\) increases to \(s\) is essential.

To verify (T4) first take \(2<q<u<s\), \(1/q=\vartheta/2+(1-\vartheta)/u\). For a fixed positive spectral atom \(a\) of \(F\), choose \(0<d<a\) with \(d^\vartheta<a\). Let \(Q\) be a real polynomial equal to 1 at \(a\) and zero at every other support point above \(d\). The vectors \(V_n=a^{-n}P^n Q(P)F\) converge in \(L^2\) to the projection at \(a\). Consecutive differences have \(L^2\) norm \(O((d/a)^n)\) by the spectral theorem, and \(L^u\) norm \(O(a^{-n})\) by Markov contraction. Their \(L^q\) norms are summable by interpolation. The projection at \(a\) thus belongs to every \(L^q,\ q<s\).

Now choose \(d>0\) with \(d^\vartheta<\rho\) and split off all finitely many atoms above \(d\). Their contribution to (T4) follows from the previous paragraph. The remainder belongs to \(L^u\), by that same paragraph with exponent \(u\), and its \(L^2\) norm after \(n\) steps decays as \(O(d^n)\). Interpolation proves (T4), including the easy \(q=2\) case by the original spectral bound.

## 3. A positive supersolution up to a more integrable error

Fix \(\lambda<\rho<\eta<1\). Put \(X=1+|g|\), so \(PX\ge bX\). By (T4),
\[
                Y=\sum_{n\ge0}\eta^{-n}P^n F
\]
converges in every \(L^q,\ 2\le q<s\), and \(PY=\eta(Y-F)\). The positive part \(Z=(X^2-Y)_+\) belongs to \(L^{s+\delta}\) for some \(\delta>0\). Indeed, retaining the \(g^2\) contribution for \(n=0\) and using \(P^n g^2\ge0\) at later times gives for every integer \(k\ge1\)
\[
           Z\le C\eta^{-k} X+
                       \left|\sum_{n>k}\eta^{-n}P^n F\right| .
\]
Here \(P^n(1+mg)=1+mb^n g\), so the indicated negative terms cost only the first power of \(X\). The remainder has \(L^q\) norm \(O_q((\rho/\eta)^k)\). Set \(k=\lfloor e\log T\rfloor\) for a small constant \(e>0\). Markov's inequality on the first term using \(X\in L^{3s/2}\) and on the second term using (T4) gives
\[
  \mathbb P(Z>T)\le C T^{-(3s/2)(1-e\log(1/\eta))}
                      + C_q T^{-q(1+e\log(\eta/\rho))}.
\]
Choose \(e>0\) sufficiently small for the first exponent to exceed \(s\), and then \(q<s\) sufficiently close to \(s\) for the second to exceed \(s\). This proves the claim by tail integration.

Thus \(V=Y+Z=\max(Y,X^2)\) has
\[
   V\ge X^2,\qquad V\in L^q\ (q<s),\qquad PV\le \eta V+R,
                       \quad 0\le R\in L^{s+\delta}.             \tag{T5}
\]
Indeed \(F\) is bounded below and \(PZ\in L^{s+\delta}\). In particular no positivity of an inverse operator on the full chain is being assumed.

## 4. The reversible pair estimate

Let \(t\) be as in (T1), and set \(w_0=st\), \(x_0=(s-1)t\), \(z_0=(s-2)t\). Choose \(d>0\) and define
\[
       A=2s+2d,\qquad \alpha=1-(2+d)/A,\qquad\gamma=d/A
\]
so that
\[
                    \coth x_0=\alpha\coth w_0+\gamma\coth z_0. \tag{T6}
\]
This is possible by continuity. At \(d=0\) the right side is \((1-1/s)\coth w_0<\coth x_0\). At infinity its limit is the average of the two exterior values, strictly greater than \(\coth x_0\) by strict convexity. We have \(\alpha,\gamma>0\), \(\alpha+\gamma<1\), and \(x_0=\alpha w_0+\gamma z_0\).

For any such coefficients the function
\[
        \Phi(u,v)=\cosh(\alpha\operatorname{arcosh} u+
                                  \gamma\operatorname{arcosh} v)
                 \qquad (u,v\ge1)
\]
is concave. Indeed at \(u=\cosh w,\ v=\cosh z,\ w,z>0\), put \(x=\alpha w+\gamma z\). In increments \((du,dv)=(\sinh w\,a,\sinh z\,c)\) its second differential is
\[
      \cosh x\,(\alpha a+\gamma c)^2
                  -\sinh x\,(\alpha\coth w\,a^2+\gamma\coth z\,c^2).
\]
This is nonpositive by Cauchy–Schwarz and
\(\alpha\tanh w+\gamma\tanh z\le\tanh x\), using concavity of \(\tanh\) on the nonnegative axis. Continuity covers the boundary. At \((\cosh w_0,\cosh z_0)\) the tangent coefficients are
\[
            C_1=\frac{\alpha\sinh x_0}{\sinh w_0},\qquad
            C_2=\frac{\gamma\sinh x_0}{\sinh z_0}.
\]
The constant term vanishes by (T6), so
\[
         \cosh(\alpha w+\gamma z)\le C_1\cosh w+C_2\cosh z,
                  \qquad b=C_1+C_2 H_s(b).                    \tag{T7}
\]
Taking absolute values of \(w,z\) first proves the inequality for unrestricted real arguments. If \(A\) is replaced by any \(A'\) with \(|A'-A|\le\epsilon\) in the two coefficients \(\alpha,\gamma\), the same upper bound holds with both \(C_i\) enlarged by \(O(\epsilon)\), uniformly in \(w,z\). Indeed the tangent coefficients and constant term at the fixed positive base point vary smoothly, and \(\cosh w\ge1\).

For small fixed \(\epsilon>0\), \(T>1\), define the integrable vertex weight
\[
           W=X^{A-\epsilon}V^{-d}\min(X,T)^{2\epsilon}.
\]
It is at most \(T^{2\epsilon}X^{2s-\epsilon}\) by (T5). Moreover
\[
                         \mathbb E W\longrightarrow\infty
                                             \quad(T\to\infty). \tag{T8}
\]
Otherwise \(X^{A+\epsilon}V^{-d}\) would be integrable. Hölder against \(V^q\), \(q<s\) sufficiently close to \(s\), would give \(X\in L^{(A+\epsilon)q/(q+d)}\). This exponent exceeds \(2s\), contrary to the definition of \(p_*\).

Use the reversible stationary pair measure \(\pi(dx)P(x,dy)\). On a pair write
\[
      Y_1=\log(X_y/X_x),\quad Y_2=\log(V_y/V_x),\quad
      w=\tfrac12\log(W_y/W_x),\quad z=w-Y_2 .
\]
Then \(2w=A'Y_1-dY_2\) for some \(A'\in[A-\epsilon,A+\epsilon]\), by the Lipschitz truncation in \(\log X\). This holds also when \(Y_1=0\). Hence
\[
       w-Y_1=\big(1-(2+d)/A'\big)w+(d/A')z.
\]
Multiply the perturbed inequality (T7) by \(\sqrt{W_xW_y}\) and integrate. By reversibility the integrals with the three factors \(\cosh(w-Y_1),\cosh w,\cosh z\) respectively are \(\mathbb E(W PX/X),\mathbb E W,\mathbb E(W PV/V)\). Thus
\[
     b\mathbb E W\le (C_1+O(\epsilon))\mathbb E W
                   +(C_2+O(\epsilon))\mathbb E(W PV/V).         \tag{T9}
\]
All integrands before subtraction are nonnegative. By (T5)
\[
        \mathbb E(W PV/V)\le\eta\mathbb E W+
                                      \mathbb E(X^{2s-2+\epsilon}R).
\]
The last moment is finite, uniformly in \(T\), for small enough \(\epsilon\), since \(R\in L^{s+\delta}\) and
\((2s-2+\epsilon)(s+\delta)/(s+\delta-1)<2s\). Divide (T9) by \(\mathbb E W\), take \(T\to\infty\) using (T8), then \(\epsilon\downarrow0\). By (T7) and \(C_2>0\), \(\eta\ge H_s(b)\). Let \(\eta\downarrow\lambda\) to prove FT. \(\square\)

## 5. Consequences for exact comparison and finite stability

Take the smooth first nonconstant eigenprobe \(f\), with simple first energy \(\lambda_1\), fixed time \(\tau>0\), and \(b=e^{-\tau\lambda_1}\). Write
\[
           h_\square=\max\{ e^{-\tau\lambda_i}:i>1,\ 
                                      \langle f^2,\phi_i\rangle\ne0\}
\]
with zero for the empty set and any orthonormal continuation of \(1,f\). This number is determined by the fourth words and the cubic. In an exact comparison with a normalized \(b\)-eigenprobe \(g\in L^{4+\epsilon}\) the scalar moments \(\langle g^2,P^k g^2\rangle\) for positive \(k\) agree with the smooth ones by the outer eigenvalue factors. The corresponding spectral measures on \([-1,1]\) agree except possibly at zero, by polynomial density with the zero constant term removed. Equality of the cubic gives \(m=\int f^3\). The projections at 1 and \(b\) are precisely \(1\) and \(mg\), since the prescribed inner products already account for their full squared norms. Hence \(F=g^2-1-mg\) satisfies the hypotheses of FT with \(\lambda=h_\square\), regardless of hidden spectrum.

**Corollary FT1.** At generic smooth metrics of [F5](five_lower.md), in dimension \(d\ge2\), suppose \(h_\square<H_3(b)\). There is no separated bounded-jump line comparison with a gap below the stationary eigenvalue and an eigenprobe in \(L^5\), even allowing unbounded eigenprobes. Indeed FT gives \(g\in L^{6+\epsilon}\), so F5 applies. For the generic simple spectrum and cyclic square, \(h_\square=e^{-\tau\lambda_2}\). A sufficient time-independent condition is \(\lambda_2\ge2\lambda_1\). The criterion \(h_\square<H_3(b)\) is weaker than that ratio condition and depends on the prescribed step.

**Corollary FT2.** Assume the same strict square condition. In the finite stable exclusion [F5c](five_lower.md), for the first probe one may replace the bound \(\theta<D_3(b)\) on the unobserved spectral top by
\[
                               \theta<D_{5/2}(b).                \tag{T10}
\]
Indeed, in equation (12) of F5c choose \(p>5/2\) sufficiently close to \(5/2\) that \(p<3\) and \(D_p(b)>\theta\). The fourth-moment bounds on the whole observed family control its right side. This gives a common \(L^{5+\epsilon}\) bound for the first probe, enough for convergence of all its fifth words and lower words under the tightness and clipping argument of F5b–F5c. The limit, including its fourth spectrum, is exact. FT1 now excludes this limit, without a common \(L^6\) estimate on the approximating models.

For a sole first probe and a complementary spectral top at most \(\theta\), one can therefore use the unconditional sufficient condition
\[
                        \theta<\min(D_{5/2}(b),H_3(b)).
\]
In fact \(h_\square>\theta\) is itself inconsistent with an exact limit having this complementary bound. The bound passes under compactness, since
\[
 \langle u,Pu\rangle\le\theta\|u\|^2+(1-\theta)\langle1,u\rangle^2
                                +(b-\theta)\langle g,u\rangle^2
\]
passes first on finitely supported \(u\), then by density. For higher observed bands, the separate square condition concerns all the modes outside \(1,f\), even if some of them are in the observed band.

A uniform \(L^{5+\epsilon}\) bound may throughout be replaced by direct uniform integrability of the fifth absolute powers when the remaining compactness assumptions of F5b hold. The limit then lies in \(L^5\). To verify convergence of clipped words, on the event that a product has a factor of absolute value above \(T\), its absolute value for a word of length at most five is bounded by the largest absolute factor to the fifth power for \(T>1\). This is bounded by the sum of the fifth powers on the individual exceptional events. Stationarity completes the estimate.

## 6. Sharpness for the spectral integrability problem

The number \(H_s(b)\) in FT cannot be increased for general reversible chains, even for a complete simple first cutoff on a separated line. This is a fourth-order spectral example. Its square has finite spectral support and does not satisfy generic smooth cyclicity.

Given \(s>2\) and \(b\in(0,1)\), let \(r=e^t\), \(a=r^2\), \(\rho=r^{-2s}\), \(p=(1+\rho)^{-1}\), using (T1). Take levels \(k=0,1,\ldots\) with masses \(\pi_k=(1-\rho)\rho^k\) and a symmetric sign at each level. Put
\[
        p_k=p(1-a^{-k}),\qquad q_k=\rho p_{k+1}.
\]
On level means use the reversible motion \(B\) with inward probability \(p_k\), outward probability \(q_k\) and hold \(1-p_k-q_k=p(1+\rho/a)a^{-k}\). On signs use
\[
        C=B-\operatorname{diag}(c\,a^{-k}),\qquad
                     c=p(1-1/r)(1-\rho/r)>0.
\]
Since \(c<p(1+\rho/a)\), \(0\le C_{kl}\le B_{kl}\) entrywise. The transition between signed sites \((k,\sigma),(l,\sigma')\) is \((B_{kl}+\sigma\sigma'C_{kl})/2\). It is stochastic and reversible for the indicated masses. Consecutive pairs of sign sites can be placed on a line with bounded jumps.

Direct substitution gives, with \(A=\mathbb E_\pi a^k=(1-\rho)/(1-\rho a)\),
\[
 \begin{split}
       C(r^k)&= b r^k,\qquad
                     b=p(r^{-1}+\rho r),\\
       B(a^k)&=H_s(b)a^k+(1-H_s(b))A,\qquad
                     H_s(b)=p(a^{-1}+\rho a).
 \end{split}
\]
The two multipliers are exactly the hyperbolic ratios of (T1). Thus the normalized probe \(g(k,\sigma)=\sigma r^k/\sqrt A\) has critical moment \(2s\), and \(g^2-1\) is a single eigenvector at \(H_s(b)\). Its cubic vanishes. The sixth moment diverges for \(s\le3\).

For completeness, the spectral top outside \(1,g\) is exactly \(H_s(b)\). Write \(D u(k)=u(k+1)-u(k)\) with edge masses \(\pi_k q_k\), so \(D^*D=I-B\). One has \(DB=T D\), where
\[
       (Tv)_k=p_k v_{k-1}+[1-p_{k+1}-q_k]v_k+q_{k+1}v_{k+1}
\]
with the missing term omitted. This is symmetric in the edge masses and has nonnegative entries since \(1-p_{k+1}-q_k=a^{-k-1}\). The positive vector \(v_k=(a-1)a^k\) satisfies \(Tv=H_s(b)v\) by the differentiated identity above. The weighted Schur bound gives \(\|T\|\le H_s(b)\), even when \(v\) is not square integrable. The polar decomposition of \(D\) intertwines \(B|_{1^\perp}\) and \(T\) because \((I-B)^{1/2}\) commutes with \(B\), its range is dense in \(1^\perp\), and the range of \(D\) is dense in the edge space. For the last point the only divergence-free edge flow is zero by induction from the root. This gives the same norm bound for \(B|_{1^\perp}\).

The sign channel has \(C\le B\) in quadratic form, so at most one eigenvalue above \(H_s(b)\) by the codimension-one bound. This is \(b\), since \(b>H_s(b)\). Its negative spectrum is bounded below by \(-2p\sqrt\rho>-H_s(b)\) by the counting-coordinate off-diagonal bound and nonnegative diagonal. Thus the signed chain has a gap and the claimed complete scalar cutoff. If one requires positive semidefiniteness, squaring this chain gives the related example at multiplier \(b^2\) and complementary top \(H_s(b)^2\). No sharpness in the positive semidefinite class is inferred from this last example.

## 7. Remaining distinction

The examples in Section 6 show that no argument depending only on the critical integrability and top support point of a compact square orbit can replace \(H_3(b)\) by an arbitrarily larger number. They do not realize a prescribed generic smooth square law. Likewise [F5e](review_escape.md) matches each finite list but places no uniform fifth-moment integrability on the sequence. The existence or exclusion of exact generic line comparisons with \(g\in L^5\) when \(h_\square\ge H_3(b)\) remains outside FT. For a positive semidefinite step [PFT](five_tails_psd.md) gives the sharp replacement \(H_s(\sqrt b)^2\) for (T2). For probes bounded on one side [FC](five_tails_sign.md) gives a different exclusion mechanism.
