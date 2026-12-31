# The dimension of a forecast and the dimension of its support

Use [the binary experiment and its notation](prediction.md), especially the spectral isolation (2). Fix \(0<r\le1/2\). All statements about geometry hold at sufficiently small **positive** strength \(\epsilon\), in ordinary distance on the probability line. Write
\[
   \ell=|\log r|,\qquad \alpha=\frac{\log2}{\ell},\qquad
   m=\int f^3,\qquad d=f^2-1-mf,\qquad
   c_k=\langle d,(T/r)^k d\rangle\quad(k\ge1).
\]
Let \(D\) be the Hausdorff dimension of the closed forecast set. Write \(D_{\rm law}\) for the almost sure local dimension of the stationary forecast distribution.

**Theorem 5.** The distribution is exact dimensional. For every normalized letter satisfying the hypotheses on a closed connected Riemannian manifold,
\[
                       0<D_{\rm law}<D<1 .
\]
More precisely, the two dimensions satisfy
\[
\begin{aligned}
 D&=\alpha+\frac{\alpha}{\ell}
              \left[-1+\frac{(\alpha-1)m^2}{2}\right]\epsilon^2+O(\epsilon^4),\\
 D_{\rm law}&=\alpha-\frac{\alpha}{\ell}
              \left(1+\frac{m^2}{2}\right)\epsilon^2+O(\epsilon^4).
\end{aligned}                                                     \tag{8}
\]
When \(m=0\) the first difference comes later,
\[
 D-D_{\rm law}=
 \frac{\epsilon^4}{2\ell}
   \sum_{k\ge1}\left[\alpha c_k-(1+2\alpha)r^k\right]^2
   +O(\epsilon^6).                                                \tag{9}
\]
The series is strictly positive. One continuous function of the observed four-letter data therefore detects a dimension gap even for symmetric eigenfunctions. Here continuity of the sum uses a fixed uniform bound below one on \(\|T\|/r\) and a uniform bound on \(\|d\|\) when varying the record.

To recover the coefficients, the two-letter correlation is \(r\). The three-letter moment with gaps \(t,t\) is \(r^2m\). The four-letter moment with gaps \(t,kt,t\) is
\[
     r^2\langle f^2,K^k f^2\rangle=r^2(1+m^2r^k+r^k c_k).
\]
All the gaps are positive. The full prediction set uses the entire word law. Only the displayed leading coefficients require so few letters.

## 1. Cylinder sizes in the real line

Write \(z=(s_0,s_1,\ldots)\) in order of decreasing recency, with \(s_0\) the newest, and let \(v(z)\) be the scaled predicted density in (3). At \(v(\sigma z)\) take the derivative of \(F_{s_0}\). For a vector of slope \(u\in H\), with coordinates \((1,u)\), write
\[
    D F_s(v)(1,u)=J_s(v,u)(1,\mathcal L_s(v,u)).
\]
On the fixed cone of the borderline proof, \(J_s=r+O(\epsilon)>0\). At zero strength \(\mathcal L_s(v,u)=Tu/r\). Thus for small strength the slope map has common Lipschitz constant \(\theta<1\) in \(u\), preserves the fixed slope ball and has uniformly bounded derivatives in \(v\). Iterating from the remote past gives a unique bounded invariant slope
\[
       u(z)=\mathcal L_{s_0}(v(\sigma z),u(\sigma z)),\qquad
       \|u\|_\infty=O(\epsilon).
\]
Define two functions on the full shift
\[
 \phi(z)=\log J_{s_0}(v(\sigma z),u(\sigma z)),\qquad
 \psi(z)=\log\frac{1+s_0\epsilon^2 A(v(\sigma z))}{2}.             \tag{10}
\]
They are Hölder and analytic in strength in a fixed Hölder norm near zero. For detail, the rational maps (3)–(4) and the slope quotient extend to a small complex neighborhood, using the complex linear extension of the real coefficient functionals. The strict inward and contraction margins persist for small complex strength on the corresponding complex balls since at zero the maps are affine with the same norm bounds. Truncating the past gives uniform errors bounded by \(C(j+1)\max(\kappa,\theta)^j\) after \(j\) common letters, by the triangular contraction estimates. These bounds in a complex disk give convergent analytic limits in a slightly weaker exponential variation norm by Cauchy's formula. Logs use the branches at \(r\) and \(1/2\).

For two distinct pasts with common prefix of exactly \(j\) signs, let \(p(z)=p_+(v(z))\). Then, with constants for each fixed strength, independent of \(j\),
\[
                   |p(z)-p(z')|\asymp
                     \exp\!\left(\sum_{i=0}^{j-1}\phi(\sigma^i z)\right).
                                                                    \tag{11}
\]
Indeed the initial difference at the first split lies in the fixed cone. Its first coordinate in absolute value is bounded above and bounded below by a strictly positive constant depending on strength. For each common sign the secant is transformed by the derivative averaged on the joining segment. After \(i\) common updates the endpoints are within \(C\kappa^i\), so the averaged derivative differs from that at the reference endpoint by at most \(C'\kappa^i\). The slope discrepancy from the invariant slope obeys \(e_{i+1}\le\theta e_i+C''\kappa^i\), with bounded initial discrepancy. Its sum is bounded uniformly in prefix length, as is the sum of the errors in log first-coordinate factors. Finally the forecast coordinate multiplies differences by \(\epsilon^2/2\). This proves (11), including at the borderline where the initial gap is smaller. In particular (11) controls separation from outsiders and the diameter of every cylinder up to fixed factors.

## 2. Pressure and stationary mass

Write \(\mathcal P\) for full binary shift pressure, using the convention \(\mathcal P(0)=\log 2\). For a Hölder function \(a\) this is the growth rate of the partition sums \(\sum_{|w|=j}\exp(\sup_{[w]} S_j a)\), with \(S_j a=\sum_{i<j}a\circ\sigma^i\). We use the full-shift Gibbs theorem, analyticity of pressure, the first derivative as equilibrium average, and its Hessian as asymptotic covariance. See [Giulietti, Kloeckner, Lopes and Marcon](https://arxiv.org/abs/1508.01297), [Ma and Pollicott](https://arxiv.org/abs/2210.16794) and the [full-shift Gibbs formulation](https://personalpages.manchester.ac.uk/staff/thomas.kempton/Factors%20of%20Gibbs%20Measures%20for%20Full%20Shifts.pdf).

Let \(\nu\) be the law of the stationary past in (1). By (3), \(\psi\) is its normalized log conditional probability of the newest symbol given the older ones. The chain rule conditional on the remote past gives cylinder masses comparable to \(\exp(S_j\psi)\), since the sum of the variations is finite. Thus \(\mathcal P(\psi)=0\) and \(\nu\) is its ergodic Gibbs measure. Write
\[
    h=-\int\psi\,d\nu,\qquad \chi=-\int\phi\,d\nu>0.
\]
We obtain
\[
               \mathcal P(D\phi)=0,\qquad D_{\rm law}=h/\chi .     \tag{12}
\]
For the first formula, the pressure decreases strictly since \(\phi<0\). At the root the Gibbs mass of each cylinder is comparable to the \(D\)-th power of its real diameter by (11). Balls centered at a coded point are sandwiched between cylinders of that point with lengths differing by a bounded number of signs. Indeed choose depth by the first crossing of the ball radius by \(\exp(S_j\phi)\). The constants in (11) cost boundedly many steps as \(\phi\) is bounded and strictly negative. This proves \(D\)-regularity for the root Gibbs measure, and hence the support dimension. Apply the same sandwich to \(\nu\) and use the ergodic averages of \(\phi,\psi\) to obtain the second formula and exact dimensionality.

## 3. The spectral coefficients

The invariant slope has first term
\[
   u(\sigma z)=\epsilon\sum_{k\ge1}(T/r)^k d\,s_k+O(\epsilon^2),
       \qquad A(v(\sigma z))=\sum_{k\ge1}r^k s_k+O(\epsilon).
\]
This follows by differentiating the slope quotient at zero. From (4) the first-coordinate derivative is
\[
 J_s(v,u)=\frac{r[1+s\epsilon(m+\langle d,u\rangle)]
                        -s\epsilon^2 A(F_s v)}{1+s\epsilon^2 A(v)} .
\]
Substitution gives the following expansions in the Hölder norm,
\[
\begin{aligned}
 \phi&=-\ell+m\epsilon s_0+
 \epsilon^2\!\left[-1-\frac{m^2}{2}
       +\sum_{k\ge1}(c_k-2r^k)s_0s_k\right]+O(\epsilon^3),\\
 \psi&=-\log2+\epsilon^2\sum_{k\ge1}r^k s_0s_k+O(\epsilon^3).
\end{aligned}                                                     \tag{13}
\]
Both pressures, dimensions in (12), and invariant averages paired with the corresponding law are even in strength by simultaneous sign reversal. The pressure root is analytic by implicit differentiation at \((D,\epsilon)=(\alpha,0)\). This gives analytic extensions of the formulas to zero, where the actual forecast set collapses.

At a constant potential the equilibrium is the fair Bernoulli law. The linear term \(m s_0\) has mean zero and asymptotic variance \(m^2\). Expanding the first equation of (12) gives
\[
 D=\alpha+\ell^{-1}[-\alpha(1+m^2/2)+\alpha^2m^2/2]\epsilon^2
              +O(\epsilon^4).
\]
Under \(\nu\) the signs have unbiased single marginals and the law starts changing at order two in Hölder averages. Hence \(\chi=\ell+(1+m^2/2)\epsilon^2+O(\epsilon^4)\). Expanding the binary conditional entropy at \(1/2\) gives
\[
             h=\log2-\frac{r^2}{2(1-r^2)}\epsilon^4+O(\epsilon^6).
\]
The coefficient is half the fair-sign variance of \(\sum_{k\ge1}r^k s_k\). This proves (8). If \(m\ne0\), the leading dimension gap is \(\alpha^2m^2\epsilon^2/(2\ell)\).

For \(m=0\) put \(V=D\phi-\psi\). By (8) and (13),
\[
 V=\epsilon^2\sum_{k\ge1}[\alpha c_k-(1+2\alpha)r^k]s_0s_k
      +O(\epsilon^3).
\]
Expand \(\mathcal P(\psi+V)-\mathcal P(\psi)=0\). Its linear term is \(-\chi(D-D_{\rm law})\). Its quadratic term to order four is half the fair-sign asymptotic variance of the displayed series times \(\epsilon^4\). The Hessian variation from changing \(\psi\) is \(O(\epsilon^2)\) in operator norm. Distinct ordered pairs \((j,j+k)\), \(k\ge1\), have uncorrelated sign products under the fair law. Thus this variance is the sum of squared coefficients. Evenness removes the degree-five remainder. This proves (9).

## 4. Why the sum cannot vanish for Laplace heat

If the sum vanished, \(\langle d,(T/r)^k d\rangle=(2+1/\alpha)r^k\) for all \(k\ge1\). Already \(k=1,2,3\) give
\[
              \langle d,(T/r)(T/r-r I)^2d\rangle=0.
\]
The heat operator is positive and injective, so \(Td=r^2d\). Since \(m=0\), \(d=f^2-1\), and spectral calculus gives \(L(f^2)=2\lambda(f^2-1)\). But \(L(f^2)=2\lambda f^2-2|\nabla f|^2\). This would give \(|\nabla f|^2=\lambda>0\) at a maximum of \(f\) on a closed manifold. This contradiction forces the strict gap. For \(r=1/2\), (8) gives \(D=1-\epsilon^2/\log2+O(\epsilon^4)\), resolving strict inequality even at the borderline.

**A quantitative certificate from two gaps.** A sharper argument from the independent review uses only \(k=1,2\). Write \(q=2\ell/3,\ M=\|d\|^2,\ x=c_1/r,\ y=c_2/r^2\). Testing the eigenfunction equation against \(f^3\) gives \(\langle d,Ld\rangle=4\lambda(1+M)/3\). Applying \(e^u\ge1+u\) to \(K/r^2=\exp(t(2\lambda-L))\) on \(d\) gives \(x\ge M+q(M-2)\). Also \(M\ge2x-y\) by the squared norm of \((K/r^2-I)d\). Together these give \((1+2q)x-(1+q)y\le2q\). For \(b_k=\alpha c_k-(1+2\alpha)r^k\), the consequence is
\[
   (1+2q)b_1/r-(1+q)b_2/r^2\le-q,\qquad
   \sum_{k\ge1}b_k^2\ge b_1^2+b_2^2\ge
         \frac{q^2r^4}{(1+2q)^2r^2+(1+q)^2}.
\]
This strictly positive certificate uses the two four-letter words with middle gaps \(t,2t\). The complete coefficient in (9) can require more gaps.

For the torus cosine, \(m=0\), \(d=\cos(2x_1)\), \(c_k=r^{3k}/2\). Formula (9) becomes
\[
 D-D_{\rm law}=\frac{\epsilon^4}{2\ell}\left[
    \frac{\alpha^2 r^6}{4(1-r^6)}
   -\frac{\alpha(1+2\alpha)r^4}{1-r^4}
   +\frac{(1+2\alpha)^2r^2}{1-r^2}\right]+O(\epsilon^6).
\]
The strict inequality concerns the real forecast distribution. A full-measure subset has smaller Hausdorff dimension than its support, even though every allowed finite sign word has positive probability.
