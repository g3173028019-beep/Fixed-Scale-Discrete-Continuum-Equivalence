# Exponential mass on both sign tails in any five-order line fit

## 1. Result

Let \(L\) be the positive Laplacian of a closed connected smooth manifold of dimension \(d\ge2\), and \(K=e^{-\tau L}\) at a fixed positive time. Use probability volume, the unit and one real normalized nonconstant eigenfunction \(f\) with \(Kf=bf\). Use all strictly positive integer waits through five insertions. The following necessary condition strengthens [the absolute compression obstruction FC](five_tails_sign.md). It concerns the genuine smooth fifth record, including the surface case.

**Theorem SM.** On a residual set of smooth metrics, including residually in any fixed surface conformal class, the following holds for every such \(f,\tau\). Suppose a stationary reversible probability chain on a separated line with bounded jumps, an upper spectral gap off constants and a normalized real eigenprobe \(Pg=bg\), \(g\in L^p(\pi)\) for some \(p>5\), agrees through order five. Take the simple smooth eigenbasis \(\phi_j\) with energies \(\lambda_j\), and let
\[
        t_j=e^{-\tau\lambda_j},\qquad
        \psi_j=\frac{{\bf1}_{\{t_j\}}(P)g^2}
                       {\|{\bf1}_{\{t_j\}}(P)g^2\|_2},\qquad
        A_j^\pm=\int g^\pm |\psi_j|^2\,d\pi ,
                                                                    \tag{SM1}
\]
where \(g^\pm=\max(\pm g,0)\). The vectors are all defined and both numbers finite. There is \(c>0\) and an unbounded sequence of integers \(N\) for which at least \(cN\) distinct eigenvalues in \([N^2/2,5N^2]\) satisfy
\[
                \min(A_j^+,A_j^-)\ge e^{cN},\qquad
                     |A_j^+-A_j^-|\le\|f\|_\infty .              \tag{SM2}
\]
One may take the eigenvalues in distinct intervals with mutual gaps bounded below by a positive constant times \(N\). In particular neither sign of the compression has even subexponential growth in the square root of energy. For each such index the part of each integral on \(\{g^\pm>e^{cN}/2\}\) is at least \(e^{cN}/2\), although each of these sets has stationary mass at most \(2^p\|g\|_p^p e^{-pcN}\).

Section 4 gives an analogous necessary condition on the **finite-fit candidates themselves**, including at the critical complementary spectral cap. It permits the controlled sign to vary from one spectral interval or one model to another. These conclusions do not exclude every possible two-sided singular fit in dimension two.

## 2. Access to individual weighted spectral lines

Choose the residual set of [SW](surface_fifth_windows.md) with the cyclicity of [EC](../dimensions_20261227/generic_cyclicity.md). The fourth-order Gram construction of [F5](five_lower.md) gives an isometry \(U\) into the chain space with
\[
             PU=UK,\qquad U K^i f^2=P^i g^2\quad(i\ge1).
\]
In particular \({\bf1}_{\{t_j\}}(P)g^2=U{\bf1}_{\{t_j\}}(K) f^2\ne0\). The spectral measure of \(g^2\) is supported on the heat multipliers and possibly zero, since \(P(g^2-Uf^2)=0\). Choose signs so \(U\phi_j=\psi_j\). On the real span \(\mathcal D\) of the positive translates of \(f^2\), the fifth words give
\[
         \int g\,(Uv)(Uw)\,d\pi=\langle v,M_f w\rangle
                               \quad(v,w\in\mathcal D).           \tag{SM3}
\]

One needs this identity on each eigenline even though \(gP^i g^2\) may not belong to \(L^2\). Put \(q=2p/(p-1)\), so \(2<q<p/2\). Fix \(j\). Write \(1/q=\eta/2+(1-\eta)/(p/2)\), \(0<\eta<1\). Choose \(0<\delta<t_j\) with \(\delta^\eta<t_j\). A polynomial \(Q\) equal to one at \(t_j\) and zero at every other occupied multiplier above \(\delta\) exists by local finiteness off zero. The vectors
\[
                  v_k=t_j^{-k}P^k Q(P)g^2,\qquad k\ge1,
\]
lie in \(U\mathcal D\) and converge in \(L^2\) to the desired projection. Their consecutive differences have \(L^2\) norm \(O_j((\delta/t_j)^k)\) and \(L^{p/2}\) norm \(O_j(t_j^{-k})\), by spectral calculus and Markov contraction. Interpolating gives summable differences in \(L^q\), as in [FT, Section 2](five_tails.md). Thus each \(\psi_j\) is an \(L^q\) limit of \(U\mathcal D\). No uniform quantitative interpolation estimate in \(j\) is used. Hölder with \(1/p+2/q=1\) extends (SM3) to include each such vector. This proves the finiteness and signed difference estimate in (SM2), as well as
\[
                \langle \phi_j,fK^i f^2\rangle
                           =\int\psi_j\,g P^i g^2\,d\pi .       \tag{SM4}
\]

## 3. Simultaneous windows force exponential absolute mass

Use the line sets \(B_R\) of sites within \(R\) times the jump bound of a fixed center. Then \(|B_R|\le C(1+R)\), \(\pi(B_R^c)\le C e^{-c_0R}\) by the lazy-step estimate, and the cut ranks of the transition across \(B_R\) are bounded by a fixed integer \(r\). Put \(l=r+1\). Take
\[
   y_i=fK^i f^2,\qquad
   y_{i,R}=U^*({\bf1}_{B_R}\,gP^i g^2)\qquad(1\le i\le l).
\]
The latter inputs are square integrable because the sets are finite. From (SM4), Cauchy–Schwarz in \(|g|d\pi\), Hölder and the lazy tail,
\[
 \begin{split}
 |\langle\phi_j,y_i-y_{i,R}\rangle|
 &\le (A_j^++A_j^-)^{1/2}
               \left(\int_{B_R^c}|g|\,|P^i g^2|^2\,d\pi\right)^{1/2}\\
 &\le C (A_j^++A_j^-)^{1/2}e^{-c_1R}
 \end{split}                                                       \tag{SM5}
\]
for \(c_1=c_0(1-5/p)/2>0\). There is no common full \(L^2\) bound on the truncated triples.

For clarity we recall the linear loss estimate from [the lower-bound article, (4) and (9)](lower.tex). In counting coordinates let \(A=P_{B_RB_R}\). For an eigenvalue \(t\) outside the roots of \(\det(tI-A)\), restriction of an eigenvector to \(B_R\) is \((tI-A)^{-1}\) applied to a vector in the range of the cut, of dimension at most \(r\). Therefore the \(l\)-component coefficient column of the \(y_{i,R}\) lies in the range of a single \(l\times r\) polynomial matrix of degree at most \(|B_R|\), by the adjugate formula. The common denominator is absorbed into the input coefficients. At most \(|B_R|\) multipliers were discarded.

On intervals of \(\log t\) with gaps greater than \(2H\), at most \(l|B_R|\) more intervals must be discarded to obtain one unit vector nearly perpendicular to every column throughout each remaining interval, with relative error \(C e^{-H}\) for \(H\ge2\). Indeed take a nonzero exterior product of columns of maximal generic rank, written \(\sum w_k t^k\). The maximum of \(\log\|w_k\|+k\log t\) has at most \(l|B_R|\) breakpoints. Off their \(H\)-neighborhoods the nondominant terms have relative norm sum at most \(2/(e^H-1)\), by comparison at \(\log t\pm H\). Comparing normalized exterior products to the plane at one point of each interval gives the claimed unit normal. The zero-rank case requires no exclusions.

Apply SW to the heat family of length \(l\) at \(t=\tau\) in its notation. For each successful \(N\), choose \(R=\lfloor \delta_0 N\rfloor\) for a sufficiently small fixed \(\delta_0>0\) that \((1+l)|B_R|\le N/(2D)\) eventually, where \(D\) is the fixed spacing integer from SW. The energy intervals in (SW1) have logarithmic multiplier gaps at least \(4\tau DN/3\), so take \(H=\tau DN/3\). At least \(N/(2D)\) intervals remain.

If one such interval \(I\) contains only indices with \(A_j^++A_j^-<e^{c_1R}\), then (SM5) and polynomial counting through \(5N^2\) imply
\[
          \|{\bf1}_I(L)(y_i-y_{i,R})\|_2
                      \le C N^{d/2} e^{-c_1R/2}.
\]
In particular the **projected** norms of the truncated vectors are uniformly bounded on this interval. Use the common perpendicular vector \(u\) for \(I\), sum the squared coefficient estimates there, and restore the untruncated vectors. This gives
\[
       \left\|{\bf1}_I(L)\sum_{i=1}^l u_i y_i\right\|_2
               \le C e^{-H}+C N^{d/2} e^{-c_1R/2}
                        =o\big(e^{-(\log N)^2}\big),
\]
contradicting SW. Every remaining interval must therefore have an index with \(A_j^++A_j^-\ge e^{c_1R}\). The signed bound from (SM3) gives the two separate exponential lower bounds after decreasing the constant. This proves SM. \(\square\)

## 4. A test on the approximating models, including the endpoint

Take \(f\) to be the first positive unit eigenfunction. For all sufficiently high \(j\) use the disjoint midpoint bins
\[
            J_j=((t_j+t_{j+1})/2,\ (t_{j-1}+t_j)/2).
\]
On a candidate with step \(P_a\), probe \(g_a\) and stationary law \(\pi_a\), define
\[
  z_{a,j}={\bf1}_{J_j}(P_a)g_a^2,\qquad
  B_{a,j}^\pm=\frac{\int g_a^\pm |z_{a,j}|^2\,d\pi_a}
                        {\|z_{a,j}\|_2^2}.
                                                                    \tag{SM6}
\]
Set the numbers to zero for zero denominator. Extended nonnegative values are permitted. No matching of individual candidate eigenvectors to smooth eigenvectors is required.

**Theorem SMF.** Suppose a sequence of reversible line models with common separation and jump bounds, exact normalized eigenprobes of multiplier \(b\), and absolutely integrable requested words converges through five to this smooth scalar record. Suppose
\[
          P_a\ge\ell I,\qquad
          P_a|_{\{1,g_a\}^\perp}\le K_{5/2}^{\ell}(b) I,
                        \qquad -1\le\ell\le0 ,
\]
using [SPF](review_spectral.md). Then along one subsequence there are \(c>0\) and arbitrarily large \(N\) such that, for each such \(N\), at least \(cN\) distinct indices with \(\lambda_j\in[N^2/2,5N^2]\) satisfy
\[
                       \min(B_{a,j}^+,B_{a,j}^-)\ge e^{cN}
\]
eventually along that subsequence. In particular a class with
\[
          \min(B_{a,j}^+,B_{a,j}^-)
                      \le C_\delta e^{\delta\sqrt{\lambda_j}}
                    \quad\text{for every }\delta>0              \tag{SM7}
\]
uniformly over candidates and sufficiently high bins cannot fit every finite list, even approximately. It suffices to impose (SM7) eventually for each fixed \(j\) along a proposed exhaustion, with \(C_\delta\) and the starting bin independent of the exhaustion index. The controlled sign may depend on \(a,j\). A common bound on one of the two signs of the probe is a special case. Under the same hypothesis through four and five, \(\theta<b_2\) is already excluded by the fourth spectral measure independently of (SM7).

**Proof.** Use [the compactness theorem IE](five_global_endpoint.md) at the cap, which gives after recentering and passage to a subsequence one exact limiting line with \(g\in L^{5+\epsilon}\). In particular the gap required by SM holds, since the upper bound off constants is at most \(b<1\). We check that (SM6) detects its normalized vectors (SM1) even if candidate \(P_a\) has continuous spectrum in these bins.

In the integer labeling after recentering, regard each symmetric counting matrix on \(\ell^2(\mathbb Z)\), with zero action at unused indices. By finite bandwidth and entry bounds a further subsequence has entrywise limits, hence converges strongly by contraction and density of finitely supported vectors. An edge joining a positive limiting mass and a zero limiting mass has counting entry tending to zero by detailed balance. Thus the limiting counting operator splits over surviving and discarded indices. The initial vectors \(\sqrt{\pi_a}\,g_a^2\) converge strongly to \(\sqrt{\pi}\,g^2\) extended by zero, by the uniform integrability of fourth powers from IE, tightness and convergence on surviving bins. For each fixed continuous spectral test the corresponding images converge strongly by polynomial approximation. The same follows for the indicated open bins, since their endpoints carry no limiting spectral mass of the initial vector. Indeed continuous upper and lower approximants to the indicator make the squared error arbitrarily small by scalar spectral convergence. This argument uses no condition on the operator on discarded indices.

Consequently the counting versions of \(z_{a,j}\) converge strongly to the projection of \(\sqrt{\pi}\,g^2\) at the single multiplier \(t_j\) in that vector's spectral measure. Its norm is nonzero by cyclicity. On dividing by the norms and applying Fatou over the surviving indices, we get \(A_j^\pm\le\liminf_a B_{a,j}^\pm\) simultaneously for every fixed \(j\). Apply SM to the limiting line. Each successful \(N\) requires only finitely many such bins, so after decreasing \(c\) we obtain the asserted eventual bounds on that subsequence. These conflict with (SM7) by choosing \(\delta<c/\sqrt5\). A family admitting arbitrarily accurate fits to every finite list would give such a sequence by exhaustion. The claim about \(b_2\) follows by even-to-odd moment ratios of the square after subtracting the unit and probe contributions, as in [GBF](review_bundle.md). \(\square\)

This is a restriction on how a two-sided unbounded comparison can distribute mass across the measured spectral lines. The conditional tests (SM6) concern the candidate family and are not extra observations added to the smooth record. An unrestricted answer for surfaces in the remaining spectral regime does not follow from this argument.
