# The shape of fifth moments at the exact spectral threshold

## 1. The endpoint statement

Fix \(0<b<1\), \(-1\le\ell\le0\), \(p=5/2\), and write \(\kappa=K_p^\ell(b)\) for the sharp constant of [SPF](review_spectral.md). Take a stationary reversible Markov step \(P\) and a real \(g\in L^5\) such that
\[
     Pg=bg,\quad \|g\|_2=1,\quad \|g\|_4\le C,\quad
     P\ge\ell I,\qquad P|_{\{1,g\}^{\perp}}\le\kappa I .           \tag{E1}
\]
The space and the step may vary. Define \(u,h\) and \(a_0\) as in (SP2), so
\[
    \ell_0=\max(\ell,-D_p(b)),\quad
    \rho=e^{-2u},\quad r=e^{u/p},\quad
    a_0=(1-h)/(1+\rho),\quad
    L_s=h+a_0(r^{-s}+\rho r^s).
\]
These satisfy \(L_0=L_{2p}=1,\ L_1=b,\ L_p=\kappa\). Put
\[
                      \gamma=L_2=L_3.
\]
All these constants depend only on \(b,\ell\). In particular \(\gamma>0\).

**Theorem EP.** For fixed nonnegative integers \(i,j\) one has
\[
   \left|\int g(P^i g^2)(P^j g^2)\,d\pi
            -\gamma^{i+j}\int g^5\,d\pi\right|
                     \le C_{i,j}(C,b,\ell).                        \tag{E2}
\]
The estimate includes signed probes, two unbounded tails and steps with negative spectrum. There is no upper bound on \(\int |g|^5\) in its hypotheses. With \(|g|\) in the central position and \(|g|^5\) as reference, the same estimate holds.

Consequently unbounded fifth arrays on any fixed square have only one possible direction, the matrix \((\gamma^{i+j})\), up to scalar and a bounded remainder. No spatial assumption is needed. This is stronger than bounding the compression to the orthogonal complement of that direction.

## 2. The edge deficit

Use ordered stationary pairs \((X,Y)\) and abbreviate \(a=|g(X)|,\ d=|g(Y)|,\ \sigma=\operatorname{sgn}g(X),\ \sigma'=\operatorname{sgn}g(Y)\). Write \(H=a^p\), \(m=\mathbb E a^5\). Estimates \(O(1)\) below are independent of \(m\). The projections of \(H\) and \(\sigma H\) on \(1,g\) have bounded norm, by the fourth moment bound. Therefore
\[
      0\le\langle H,PH\rangle-\kappa m\le O(1).                  \tag{E3}
\]
The lower bound is SPF, the upper bound follows by splitting off the two modes. Let \(x=p\log(d/a)\) when \(ad>0\), \(c=1-1/p\).

We claim there is an even function \(W\ge0\), with zeros only at \(0,\pm u\) or only at \(\pm u\), such that
\[
 \begin{split}
  &\mathbb E[(ad)^p W(x){\bf1}_{ad>0}]
    +\mathbb E[(a^5+d^5){\bf1}_{ad=0}]\\
  &\qquad +\mathbb E[a^4d(1-\sigma\sigma')]\le O(1).             \tag{E4}
 \end{split}
\]
At each zero \(W\) dominates a positive constant times squared distance locally. For large \(|x|\) it dominates a positive multiple of \(\cosh x\).

If \(\ell\ge-D_p(b)\), apply the proof of [PS](lead_spectral.md) to the shifted stochastic step \(P_+=(P-\ell I)/(1-\ell)\). Its eigenvalue is \((b-\ell)/(1-\ell)\), its sharp number is \((\kappa-\ell)/(1-\ell)\), and its slack in (E3) is divided by \(1-\ell\). The integrated scalar gap
\[
                W(x)=A+B\cosh x-C_0\cos(\pi x/u)-\cosh(cx)
\]
of (PS2), the zero-endpoint deficit and the triangle deficit are nonnegative summands in \(A\) times that slack, with positive coefficients. Here \(C_0\) denotes the constant called \(C\) in (PS2). The added diagonal contributes zero to all three. To check the quadratic lower bound, use the PS proof with \(t=x/u\). The gap dominates a positive multiple of
\[
                  (1-t^2)^2-\cos^2(\pi t/2).
\]
This is strictly positive away from \(0,\pm1\), by strict convexity on the chord and the slope bound outside it. Its quadratic coefficients at zero and one are \(\pi^2/4-2\) and \(4-\pi^2/4\), respectively. At infinity use \(B>0\) directly.

For \(\ell<-D_p(b)\) one has \(h=0,\ \kappa=\operatorname{sech}u\), \(b=\cosh(cu)/\cosh u\). Use the tangent to the strictly concave function \(\phi(z)=\cosh(c\operatorname{arcosh}z)\) at \(\cosh u\). Thus
\[
     W(x)=A+B\cosh x-\cosh(cx),\quad
     B=c\sinh(cu)/\sinh u,\quad A=\cosh(cu)-B\cosh u>0 .
\]
Strict negativity of \(\phi''\) at \(\cosh u>1\) gives the quadratic bound there. Integrating and using \(A\kappa+B=b\) proves (E4) as before. This argument covers the breakpoint too.

Call an edge good if \(ad>0\), \(\sigma=\sigma'\), and \(|x|\le u+1\). All other edges are bad. Equation (E4), compactness on bounded intervals away from the zeros and symmetry yield
\[
 \begin{split}
     \mathbb E[(a^5+d^5){\bf1}_{\rm bad}]&=O(1),\\
     \mathbb E[a^5 \operatorname{dist}(x,\{0,u,-u\})^2
                              {\bf1}_{\rm good}]&=O(1).
                                                                    \tag{E5}
 \end{split}
\]
On good edges the endpoint amplitudes have bounded ratio in both directions. Both properties are needed. Write \(Q\) for the self-adjoint substochastic restriction to good edges.

A fixed-length stationary path containing any bad edge contributes \(O(1)\) to every product of amplitudes along the path with nonnegative exponents totaling five. In fact, select a vertex of largest amplitude and the nearest bad edge. The fifth power of that maximum is bounded by a constant depending on the length times the sum of the endpoint fifth powers of the bad edges. Take expectations and use stationarity. In particular replacing \(P\) by \(Q\) in both powers of (E2) costs \(O_{i,j}(1)\). Reversibility puts the two powers on a single path of length \(i+j\), with the central observation at their junction.

## 3. The bounded residual and its signed average

Work on \(a>0\) with finite measure \(d\mu=a^5d\pi\), and put
\[
          T_s v=a^{-s}Q(a^s v),\qquad e_s=T_s1-L_s .
\]
Then \(T_s^*=T_{5-s}\) on \(L^2(\mu)\) by reversibility, and \(T_s\) commutes with multiplication by \(\sigma\). For \(0\le s\le5\) the row bounds for \(T_s,T_{5-s}\) are uniform by the good-edge ratio bound, so the \(L^2(\mu)\) norms are uniformly bounded.

First we show \(\|e_s\|_{L^2(\mu)}=O(1)\) for \(s=0,1,p,2,3\). This is immediate for \(s=0\) by (E5) and conditional Jensen. At \(s=1\) use the exact eigenfunction and the common sign on good edges. The discarded terms cost at most
\[
                  \mathbb E[a^3d^2{\bf1}_{\rm bad}]=O(1)
\]
in squared norm. At \(s=p\) the analogous cost is at most \(\mathbb E[d^5{\bf1}_{\rm bad}]\). For the full step, \(\|(P-\kappa)H\|_2^2=O(1)\) by (E3). Indeed on the complement of \(1,g\) use \(0\le(\kappa-P)^2\le(\kappa-\ell)(\kappa-P)\) and the bounded low projections.

For \(s=2,3\) interpolate \(z^s\) at \(r^{-1},1,r\) by a linear combination of \(1,z,z^p\). The evaluation matrix is invertible by strict convexity of \(z^p\). Its error on good edges \(z=d/a\) is bounded by a constant times the distance in (E5). Its expectation in the probability law with weights \(a_0,h,a_0\rho\) at these three nodes vanishes. Thus the same combination of \(L_0,L_1,L_p\) is \(L_s\), and conditional Jensen proves the claim.

The linear terms need stronger control. For \(\xi=1\) or \(\xi=\sigma\) put \(m_\xi=\int\xi\,d\mu\). We prove
\[
                      \int \xi e_s\,d\mu=O(1)\qquad(s=2,3).
                                                                  \tag{E6}
\]
The corresponding facts for \(s=0,1\) follow from (E5), the eigenfunction equation and \(\mathbb E[a^4d{\bf1}_{\rm bad}]=O(1)\). For \(s=p\), the good-edge expression is \(\langle \xi H,QH\rangle\). It differs from \(\langle \xi H,PH\rangle\) by \(O(1)\). Also
\(\langle \sigma H,P\sigma H\rangle=\langle H,PH\rangle+O(1)\)
by (E5). The quadratic forms of \(\kappa-P\) on \(H,\sigma H\) therefore are \(O(1)\). Split off \(1,g\), whose contributions are bounded, and apply Cauchy–Schwarz for the nonnegative form on the complement. This gives
\(\langle \xi H,PH\rangle=\kappa m_\xi+O(1)\), as needed.

On good edges the measure \(\xi(X)(ad)^p\,d\mathbb P\) is symmetric. Hence
\[
      \int \xi T_s1\,d\mu
          =\mathbb E[\xi(X)(ad)^p \cosh((1-s/p)x){\bf1}_{\rm good}].
\]
Interpolate the even function \(\cosh(x/5)\) by a linear combination of \(1,\cosh(cx),\cosh x\), matching at \(0,u\) and matching the derivative at \(u\). The matrix is nonsingular since \(\phi\) is strictly concave, so its secant slope from 1 to \(\cosh u\) differs from its derivative there. The error vanishes to order two at all three nodes, hence costs \(O(1)\) by (E5). Use the identity
\[
               L_s=h+2a_0\sqrt\rho\cosh((1-s/p)u)
\]
to see the same linear combination of \(L_p,L_1,L_0\) is \(\gamma\). This proves (E6) for both indices. The second interpolation, using the symmetric law, is what keeps the linear terms bounded even if \(m\) diverges.

Finally \(T_s^k1-L_s^k\) has bounded \(L^2(\mu)\) norm for every fixed \(k\), by telescoping. For \(s=2\) its \(\xi\)-average is bounded as well. In each term of the telescoping sum use
\[
    \int \xi T_2^l e_2\,d\mu
        =\gamma^l\int \xi e_2\,d\mu
            +\int \xi (T_3^l1-\gamma^l)e_2\,d\mu=O_l(1)
\]
by (E6) and Cauchy–Schwarz. Expand \(\int \xi(T_2^i1)(T_2^j1)d\mu\). The constant term gives \(\gamma^{i+j}m_\xi\), both linear terms are bounded, and the quadratic term is bounded by Cauchy–Schwarz. Restore the bad paths as in Section 2. This proves EP. \(\square\)

## 4. An exact open or closed threshold

**Theorem EP5.** Use [PS5](lead_spectral.md) with \(w_2=b_2\), the prescribed floor \(\ell\) of [SPF5](review_spectral.md), and a non-strict complementary bound \(P|_{\{1,g\}^\perp}\le\theta I\), \(\theta<b\). Free prescription of the reduced fifth matrix on every finite square, with the exact lower records and uniform geometry, probability and sub-fifth moment bounds of PS5, is possible exactly when
\[
                   \boxed{\theta\ge b_2\quad\hbox{and}\quad
                                  \theta>K_{5/2}^\ell(b).}        \tag{E7}
\]
In particular the infimum is attained precisely when \(b_2>K_{5/2}^\ell(b)\).

For necessity the fourth measure gives \(\theta\ge b_2\) as in SPF5. For \(\theta\le\kappa\) the fixed entry \(X_2\) gives \(\|g\|_4^4\le b^{-4}X_2\) by Jensen. Apply EP to entries 11 and 12. The difference \(T_{12}-\gamma T_{11}\) stays bounded independent of the chain. This contradicts arbitrary prescription already on the square of size two. It also precludes arbitrarily close approximation of every such choice while keeping the normalized \(b\)-eigenprobe condition, spectral floor and cap exact. Indeed the estimate for the fourth norm needs only a common bound on \(X_2\).

For sufficiency the only new case is \(\theta=b_2>\kappa\). Use the construction in PS5 for the floor zero and in SPF5 otherwise, keeping every strict small-sector inequality there with this value of \(\theta\). The only use of \(b_2<\theta\) was on the other retained low modes. In the half-step construction each is the compression of \(\beta_i B_0\) to the core, with \(\beta_i\le\sqrt{b_2}\). It is a separate reducing block with norm at most \(\sqrt\theta\), unaffected by the junction bonds, the orthogonal change of conditional labels or tuning of the residual Jacobi block. Squaring gives the required closed bound. For the direct construction with negative floor the corresponding positive blocks have norm at most \(b_2\) and the same argument works without squaring. Retain the entire \(b_2\)-eigenspace, possible by finite multiplicity, and truncate far enough that the tuned residual block still has strict slack. All operations of [F5e](review_escape.md) therefore preserve the non-strict cap. This proves (E7). \(\square\)

EP5 concerns arbitrary fifth data. For one given smooth array the entries on each square are bounded already. Its individual approximation problem requires additional arguments. The endpoint estimate identifies which directions can escape a fixed fifth moment bound, without by itself excluding that particular array.
