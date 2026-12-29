# Review of NR and a polynomial improvement on its lower bound

[Theorem NR](next_ranks.md) passes the smooth-side review. The proposed harmonic norm \(\sum_\ell e^{\log^2(2+\ell)}\|P_\ell r\|_2\) works. In fact one can obtain the following stronger estimate on one fixed product, using the same density on both spheres up to constant scaling.

**Theorem NG.** A smooth metric and complete embedding band as in NR can be chosen with the even conformal density in the above Banach space, so that there is an unbounded sequence of integers \(P\), fixed before the choice of time list, with the following property. For every nonempty finite positive time list of rational rank \(r\ge1\), every common comparison through five as in NR and every fixed center \(o\), one has
\[
                 |B_{2P^3}(o)|\ge c_{\mathcal P,r,o}\,
                                      (P^3)^{r+1/3}               \tag{NG1}
\]
at every sufficiently large member of the sequence. The positive constant and starting index may depend on the comparison and the list. In particular this implies the proposed \(D^r\exp(c\sqrt{\log D})\) lower bound along corresponding scales. The upper construction and the integer minimum \(r+1\) are unchanged. No optimality of the fractional exponent \(1/3\) is claimed.

The proof uses two packet scales on the single surface. At the smaller scale \(P\), order \(P\) well-separated square coefficients yield order \(P\) independent directions obtained by positive heat powers with controlled cost. At the much larger scale \(Q=\lceil\exp((\log P)^{3/2})\rceil\), the same square supplies more disjoint output tests than any fixed polynomial in \(P\). The product makes these output tests simultaneous on the smaller input family. The key is to transport a whole space of heat polynomials instead of extracting growing lists of individual eigenlines with uncontrolled constants.

## 1. Audit of NR

The even smooth density space is a closed linear subspace of a Fréchet space, and the open simple-triple, gap and embedding conditions persist on a nonempty Baire neighborhood by [NM §1](next_metric.md). Even spherical polynomials are dense in every fixed smooth norm by the indicated harmonic projection estimates. The argument for even simplicity and square nonvanishing differentiates only in polynomial directions dense in the even \(L^2\) space. The compactness of the differentiated terms in the identity for \(XQ\) is unchanged. This proves the corresponding open dense finite-prefix conditions in the smooth topology as well.

For fixed \(r\), the factor \(e^{-N^{1/(24r)}}\) still dominates the analytic-background tail \(e^{-cN}\) and beats every inverse power in the smooth perturbation cost. The calculation in [the NM review](next_review_metric.md) gives square norm at least \(c e^{-N^{1/(24r)}}N^{-7/3}\) on each prescribed interval, sufficient for strict (NR3) with probability normalization included. The countable intersection over \(r\) and lower cutoffs requires no choice of a dense set of time lists. In a finite rank range \(r\le r_0\) one can also use the harmonic Gevrey norm of order \(s>24r_0\), since the perturbations there have degree \(O(N)\).

At \(D_N=\lfloor N^{1/(12r)}\rfloor\) the translate count is \(O_r(N^{1/12})=o(N^{1/6})\). The exterior errors of any fixed finite list decay faster than \(e^{-2N^{1/(24r)}}\). Choosing its size after the hypothetical growth constant is legitimate, since the same square windows serve every fixed second-factor list eventually. The tested subspaces have ordered disjoint sets of total energies after adding the bounded second-factor shifts. The Gaussian direction variation and the telescoping argument therefore apply for every fixed \(r\), including \(r=1\). The order-four use of [FTS](five_mixed_four.md) also checks out, since \(1/(6n)>1/(24r)\) for \(1\le n<r\). The upper construction uses no new smooth-side assumption. In particular the linear lower count of even lines implies \(i+j\gtrsim R\) on high pairs for the estimate at the adjustable final edge.

## 2. A common two-scale property in the logarithmically weighted space

Write \(\rho\) for the even conformal density on the unit round sphere, \(L_\rho=\rho^{-1}L_0\), and \(P_\ell\) for the round degree projections. Take
\[
             \|\rho\|_{\log}=
                \sum_{\ell\ {\rm even}}e^{\log^2(2+\ell)}
                                      \|P_\ell\rho\|_{2,\sigma},
\]
where \(d\sigma\) is round probability measure. This Banach space embeds continuously into \(C^k\) for each fixed \(k\), by the harmonic derivative estimates in NM. Even spherical polynomials are dense. Take a small nonempty open ball satisfying the initial geometric conditions of NR. The same variation argument gives simplicity in the even sector and nonvanishing of all even square coefficients on a residual set in this ball.

Let \(\varphi_\rho\) be a normalized first odd eigenfunction, and put \(A_\rho=|d\varphi_\rho|^2_{\rho g_0}\). Shrink the ball around a polynomial center to arrange a fixed coordinate box disjoint from its antipode where \(A_\rho\ge c_0>0\), with the densities bounded above and below and the simple first line isolated by a fixed gap. All finitely many coefficient and eigenfunction norms used in the packet estimates below can be bounded uniformly there, by the continuous embeddings and elliptic estimates. For each background \(\rho\) in this ball choose a real phase \(\phi\) on a common smaller box with \(|d\phi|_{\rho g_0}=1\). For example use signed distance from a fixed short transverse arc via its unit normal geodesics. At the center metric the normal coordinate map on a small closed rectangle is a diffeomorphism onto its image. For sufficiently small perturbations it still contains a fixed smaller box and has uniformly bounded inverse derivatives through the finitely many orders needed below, by the geodesic equations and the inverse function theorem. Thus the phase estimates have uniform constants. Choose a nonzero smooth real cutoff \(\chi\) supported inside that common box.

We will choose a single sufficiently large integer \(J\), fixed on the ball. For \(B=P\) and \(B=Q=\lceil e^{(\log P)^{3/2}}\rceil\), put
\[
      m_B=\lfloor B/(4J)\rfloor,\qquad k_{i,B}=B+Ji,\qquad
      I_{i,B}=(k_{i,B}^2-JB/4,\ k_{i,B}^2+JB/4)
                       \quad(1\le i\le m_B).
\]
The intervals lie in \([B^2,2B^2]\) and consecutive ones have gaps at least \(JB\) for large \(P\). We claim the following condition is residual in the ball. For arbitrarily large integers \(P\), at both scales simultaneously, the probability-normalized first square satisfies
\[
              \|\mathbf1_{I_{i,B}}(L_\rho)\varphi_\rho^2\|_2
                            >e^{-9\log^2 B}
                           \quad(1\le i\le m_B).                 \tag{NG2}
\]
For fixed \(P\) it is open by retaining compact inner intervals at off-spectrum endpoints as in NM. We prove density of the unions over \(P\ge P_0\).

Take an even positive polynomial density \(\rho\) in an arbitrary subneighborhood, with its phase \(\phi\) as above. Let \(U_{i,B}\) be \(\chi\cos(k_{i,B}\phi)\) plus its antipodal translate, extended by zero. Put
\[
    H_B=\mathbf1_{\{\ell\le B^2\}}^{\rm round}
                       \sum_{i=1}^{m_B}U_{i,B},\qquad
    \varepsilon_B=e^{-8\log^2 B},\qquad
    \rho'=\rho+\varepsilon_P H_P+\varepsilon_Q H_Q .             \tag{NG3}
\]
Here the round cutoff is in **degree**. We have
\[
  \|H_B\|_\infty=O(B),\qquad \|H_B\|_{2,\sigma}=O(\sqrt B),\qquad
             \|H_B-\sum_i U_{i,B}\|_\infty=O(B^{-2}).           \tag{NG4}
\]
Indeed two integrations by parts in the noncritical phase bound the absolute inner product for \(i\ne j\) by \(C(1+J|i-j|)^{-2}\), including the sum-frequency term. The Gram row sums are bounded. For the tail, the \(L^2\) norm of \(L_0^s\sum_i U_{i,B}\) is \(O_s(B^{2s+1})\). At degree \(\ell>B^2\) use \(\sqrt{2\ell+1}(\ell(\ell+1))^{-s}\) times this bound for the supremum, and sum with \(s=3\). This yields \(O(B^{-2})\). The estimates also imply that every fixed derivative norm of \(H_B\) grows at most polynomially in \(B\). By Cauchy–Schwarz in degree, \(\|H_B\|_{\log}\le C B^{3/2}e^{\log^2(2+B^2)}\). The displacement in (NG3) tends to zero in the prescribed Banach norm.

For the scale \(P\) use the background \(\rho_b=\rho\) and write \(\rho'=\rho_b+\varepsilon_P\widetilde H_P\), where \(\widetilde H_P=H_P+(\varepsilon_Q/\varepsilon_P)H_Q\). The last term tends to zero faster than every inverse power of \(P\) in each fixed smooth norm. At the scale \(Q\) use \(\rho_b=\rho+\varepsilon_P H_P\) and \(\widetilde H_Q=H_Q\). Both effective inputs obey (NG4). Importantly, for **both** scales the distance of \(\rho'\) from the original \(\rho\) in each fixed smooth norm is \(o(B^{-a})\) for any fixed \(a>0\), since \(\log Q\sim(\log P)^{3/2}=o((\log P)^2)\). Thus the same phase \(\phi\) is usable at both scales.

## 3. Distinguishing order \(B\) packets in one octave

Use \(L'=L_{\rho'}\), \(A_b=A_{\rho_b}\), \(D_b=A_b/\rho_b\), and \(\Pi_i'=\mathbf1_{I_{i,B}}(L')\), suppressing the scale subscript on the packets and frequencies. We show
\[
                            \|\Pi_i'(D_b\widetilde H_B)\|_2
                                               \ge c_1>0 .       \tag{NG5}
\]
All weighted norms here use the indicated positive density, uniformly equivalent to round norms. The individual packets \(D_b U_i\) have norm bounded below by a fixed constant for large \(B\), by the lower bound on the patch and nonstationary integration of the double-frequency cosine. Moreover
\[
                      \|(L'-k_i^2)^2(D_b U_i)\|_2\le C B^2.     \tag{NG6}
\]
In fact conjugating \(L'-k_i^2\) by \(e^{\mathrm i k_i\phi}\) gives a second-order term with bounded coefficients, a first-order and zeroth-order transport term of size \(O(B)\), and multiplication by \(k_i^2(|d\phi|^2_{\rho'g_0}-1)\). The last coefficient and its first two derivatives are \(o(1)\) by the two-scale choice. All amplitudes have bounded derivatives through order four. Applying the conjugated expression twice gives (NG6), and the same calculation holds on the reflected box.

By the spectral theorem the part of \(D_b U_i\) outside its own interval has norm at most \(C/J^2\). For \(j\ne i\), the projection to interval \(i\) of \(D_b U_j\) has norm at most \(C/(J^2|i-j|^2)\), using the distance of \(k_j^2\) from \(I_{i,B}\). All constants can be fixed independently of \(J\), as \(B\le k_i\le5B/4\) and the finite smooth bounds were uniform on the initial ball. Choose \(J\) large enough that the sum of these errors is smaller than half the individual lower bound. The spherical projection error in (NG4) tends to zero. This proves (NG5) simultaneously, without an error growing with the number of packets.

## 4. Controlling the background at the second scale

We need a quantitative version of the analytic tail in NM because the background at \(Q\) already contains the \(P\)-perturbation. If \(\rho_b\) is an even polynomial density of degree at most \(D_0\ge1\) with the above uniform positive bounds, then
\[
       \|\mathbf1_{(B^2/2,\infty)}(L_{\rho_b}) A_b\|_2
                         \le C D_0^6\exp(-c B/D_0^4)
                          \qquad(B/D_0^4\ \text{large}).         \tag{NG7}
\]
To verify this, the equation \(L_0\varphi_b=\lambda_b\rho_b\varphi_b\) gives, for \(j\ge1\),
\[
   \|P_{>jD_0}\varphi_b\|_2
        \le C(jD_0)^{-2}\|P_{>(j-1)D_0}\varphi_b\|_2
        \le C\,\frac{(C/D_0^2)^j}{(j!)^2}.
\]
In fixed analytic rotation boxes each degree-\(\ell\) harmonic extends to imaginary width \(1/D_0\) with supremum bounded by \(C\sqrt{2\ell+1}\,e^{C\ell/D_0}\) times its round \(L^2\) norm, by exponentiating the two rotation generators. Summing in blocks of length \(D_0\) with the last estimate bounds \(\varphi_b\) by \(C D_0^2\) there. The same bound holds for \(\rho_b\) by its finite degree. Cauchy bounds the first derivatives by \(C D_0^3\) on a half-width tube. On a smaller tube of width \(c D_0^{-4}\) the density is therefore bounded away from zero by comparison to the real point. There \(A_b\) extends with bound \(C D_0^6\), using the bilinear extension of the gradient square. The coefficients of \(L_{\rho_b}=\rho_b^{-1}L_0\) are bounded on this tube. Finitely many nested coordinate boxes suffice to cover the sphere. Shrinking by equal steps in \(k\) successive Cauchy estimates gives
\(\|L_{\rho_b}^k A_b\|_2\le C D_0^6(C k D_0^4)^{2k}\).
Taking \(k=\lfloor c' B/D_0^4\rfloor\) with small fixed \(c'>0\) proves (NG7).

At scale \(P\), \(D_0\) is fixed by the original polynomial background. At scale \(Q\) we can use \(D_0=P^2\) for sufficiently large \(P\). Since \(Q/P^8\) dominates every fixed power of \(\log Q\), the bound (NG7) is \(o(\varepsilon_B)\) at both scales.

Now split \(A_b\) at energy \(B^2/2\) for \(L_b=L_{\rho_b}\). The moving projection of its low part satisfies
\[
   \Pi'_i A_{\rm lo}
    =\int_0^\infty e^{-tL'}\Pi'_i(L'-L_b)e^{tL_b}A_{\rm lo}\,dt,
             \qquad L'-L_b=-\varepsilon_B(\widetilde H_B/\rho')L_b .
\]
The identity follows by differentiating the product of semigroups on this finite low space. The separation is at least \(B^2/2\). Since \(\|L_b A_b\|\) stays bounded and \(\|\widetilde H_B\|_\infty=O(B)\), this gives \(\|\Pi'_i A_b\|\le O(\varepsilon_B/B)+o(\varepsilon_B)\) including the high term.

Choose consistent signs and use unnormalized volume weights for the following estimates. For the first eigenfunctions \(f'=\varphi_{\rho'}\), \(f_b=\varphi_{\rho_b}\),
\[
     |\lambda'-\lambda_b|+\|f'-f_b\|_{H^2}
                                  \le C\varepsilon_B\sqrt B .   \tag{NG8}
\]
Indeed subtract their equations and pair with \(f_b\) to express the energy difference times \(\int \rho_b f_b f'\,d\sigma\) as \(-\lambda'\varepsilon_B\int \widetilde H_B f_b f'\,d\sigma\). The denominator is bounded below by continuity of the simple line. Use the \(L^2\) bound in (NG4). The fixed-gap reduced resolvent applied to the difference equation then controls the orthogonal component in \(H^2\), and the two normalizations control the remaining component by the same bound. This gain of \(\sqrt B\) over the supremum estimate is useful with order \(B\) packets.

The difference \(|df'|^2_{\rho_b g_0}-A_b\) is \(O(\varepsilon_B\sqrt B)\) in \(H^1\) by (NG8) and the uniform \(C^2\) bounds. Its projection onto \(I_{i,B}\) for \(L'\) therefore costs \(O(\varepsilon_B/\sqrt B)\) by the energy form. Expanding the density ratio now gives
\[
     \Pi'_i |df'|^2_{\rho'g_0}
        =\Pi'_i A_b-\varepsilon_B \Pi'_i(D_b\widetilde H_B)
                   + O_{L^2}(\varepsilon_B/\sqrt B+\varepsilon_B^2 B^2).
\]
The higher products use only the crude \(O(B)\) supremum of \(\widetilde H_B\). By (NG5) the left side has norm at least \(c\varepsilon_B\). The product identity \((L'-2\lambda')(f')^2=-2|df'|^2_{\rho'g_0}\) gives square projection at least \(c\varepsilon_B B^{-2}>2e^{-9\log^2 B}\) at both scales for sufficiently large \(P\). The fixed-factor probability normalization is absorbed, shrinking the initial ball if necessary. This proves density, and hence (NG2) by Baire intersection. The many intervals of (NG2) also imply the individual NR tests, since each wider interval \(I_j\) of (NM2) lies in the range swept by the frequency grid up to \(5B/4\) and contains a full grid window for large \(B\).

## 5. A growing transported input space

Take one such \(\rho\) with all the even simplicity and nonvanishing conditions. Use it on both factors with the relative scale \(s\in(0.99,1.01)\) of NM chosen off the countable exceptional set. Use probability volume throughout this section. Write \(f,h\) for the first odd modes in the two factors, \(L_1,L_2\) for the factor Laplacians and \(\lambda_f\) for the first energy. The band, embedding, active space, positive Weyl density and upper construction are those of NR. Fix any allowed comparison, one center and one listed time \(t_0>0\). Let \(\tilde a\) denote the bounded representative of an observed letter \(a\), and \(U\) the forced isometry on the pair space.

For \(1\le k\le m_P\), define on the second sphere
\[
               W_k=\operatorname{span}\{e^{-j t_0 L_2}h^2:
                                                     1\le j\le k\}.
\]
We claim \(\dim W_k=k\), and if \(\psi=\sum_{j=1}^k a_j e^{-j t_0 L_2}h^2\), then
\[
                     \sum_j |a_j|\le e^{C kP^2}\|\psi\|_2 .      \tag{NG9}
\]
In each of the first \(k\) windows of (NG2) at \(P\), choose one even line with coefficient of modulus at least \(cP^{-1}e^{-9\log^2 P}\), using the \(O(P^2)\) surface Weyl count. After scaling the second sphere, their energies \(\mu_i\) are at most \(2sP^2\) and separated by at least \(sJP\). The nodes \(z_i=e^{-t_0\mu_i}\) have \(z_i\ge e^{-2s t_0 P^2}\) and pairwise distances at least \(\tfrac12 e^{-2s t_0 P^2}\) for all large \(P\). Therefore the polynomial \(\sum_j a_j z^{j-1}\) at \(z_i\) has magnitude at most \(C P e^{9\log^2 P+2s t_0P^2}\|\psi\|_2\). Lagrange interpolation gives (NG9), since the coefficient sum of the numerator of each cardinal polynomial is at most \(2^{k-1}\), and the product denominator is at least \((e^{-2s t_0P^2}/2)^{k-1}\). This proves independence and the bound with a constant independent of \(k,P\).

In particular for \(V_k=f\otimes W_k\), the pair propagation identity applied to the product \((f\otimes h)(1\otimes h)\) gives
\[
         U(f\otimes\psi)=\sum_{j=1}^k a_j e^{jt_0\lambda_f}
                     P_{t_0}^j(\widetilde{f\otimes h}\,
                                         \widetilde{1\otimes h}) .
\]
The input uses positive powers only. Stochastic contraction on bounded functions and (NG9) yield
\[
 \|U|_{V_k}\|_{2\to\infty}\le e^{C_1 k P^2},\qquad
 \|\mathbf1_{(P^4,\infty)}(L_2)|_{W_k}\|
                      \le C e^{-t_0P^4+C kP^2}=o(1) .           \tag{NG10}
\]
The latter estimate uses the first positive wait and holds uniformly over \(k\le m_P\).

## 6. The quantitative ball lower bound

Let \(D=P^3\). As in NM, the stationary mass outside \(B_D(o)\) is at most \(C_o e^{-2aD}\) for some \(a>0\), by lazification of one listed step with the full cutoff. If one ball is already infinite there is nothing to prove. Write \(g=\widetilde{f\otimes1}\). Choose \(k=\lfloor\eta P\rfloor\) with a fixed \(0<\eta<1/(4J)\) sufficiently small that \(C_1\eta<a/2\). Then (NG10) gives
\[
       \|U^*\mathbf1_{B_D(o)}M_g U|_{V_k}
                   -U^*M_g U|_{V_k}\|\le C_o' e^{-aD/2}.       \tag{NG11}
\]
No uniform estimate on individual high eigenline extraction is needed. The exact compression on \(V_k\) is \(f\otimes\psi\mapsto f^2\otimes\psi\), since \(W_k\) is even and the full even-even subspace is active.

For each high-scale interval \(I_{i,Q}\), take the output projection
\[
         R_i=\mathbf1_{I_{i,Q}}(L_1)\otimes
                                    \mathbf1_{[0,P^4]}(L_2)
\]
restricted to the pair space. These projections commute with the product Laplacian and have disjoint ordered enclosing total-energy intervals by \(JQ\gg P^4\). With \(h_i'=\|\mathbf1_{I_{i,Q}}(L_1)f^2\|\), the singular values of each true test on \(V_k\) lie in \([(1-o(1))h_i',h_i']\) by (NG10). The truncation error is \(o(h_i')\) since \(h_i'\ge e^{-9\log^2 Q}\) and \(\log^2 Q=O((\log P)^3)=o(D)\). Thus each truncated test has singular values between \(h_i'/2\) and \(2h_i'\) for large \(P\).

For the \(r\) independent listed times there are \(J_D=\binom{D+r}{r}\) distinct translates, of total degree at most \(D\). All translates of the \(k\) truncated columns lie in the span of images of the sites in \(B_{2D}(o)\) under \(U^*\), by finite propagation. If \(kJ_D>|B_{2D}(o)|\), a dependence gives a nonzero \(V_k\)-valued exponential polynomial with those rates, annihilated by the tested output rows at each smooth energy. The argument of [RT §2](focus_rank_metric.md) gives at most \(J_D-1\) common zeros and total angular variation at most \(\pi(J_D-1)\) at the remaining ordered samples, independently of \(k\). Since \(m_Q\asymp Q\gg J_D\) for every fixed \(r\), some test avoids all zeros and has angular variation \(o(1)\). Subtracting the first unit direction from the varying directions there and telescoping as in NM §4 gives output norm \(o(h_i')\) at that first direction, in contradiction to the lower singular bound. Consequently
\[
            |B_{2D}(o)|\ge k\binom{D+r}{r}
                              \gtrsim_{\mathcal P,r,o} D^{r+1/3}.
\]
The only choice depending on the comparison in the scales is the positive fraction \(\eta\) of available second-factor directions. The sequence \(P\), the metric, the band and the relative scale were all fixed in advance. This completes (NG1). \(\square\)

The fractional gain here uses the spectral structure of the product. It is compatible with the cubic model at rank two and gives no four-dimensional lower bound for that example.
