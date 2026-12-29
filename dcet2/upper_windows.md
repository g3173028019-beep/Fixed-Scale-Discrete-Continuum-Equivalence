# A conformal sphere with simultaneous visibility and high multiplication windows

This chapter constructs the surface for [the fixed four-dimensional theorem](upper_four.md). The metric is chosen once. The point is to obtain the high windows and the quantitative ordering of the low spectral data on the same surface, with gaps between successive successful stages bounded on a logarithmic frequency scale.

Use the round probability measure \(\sigma\) and nonnegative round Laplacian \(L_0\) on the unit two-sphere, an even positive density \(\rho\), the conformal metric \(\rho g_0\) and \(L_\rho=\rho^{-1}L_0\). Work in the even sector unless stated otherwise.

**Theorem UW.** There is a smooth even density arbitrarily close to the round density in the fixed low norms needed below with the following properties.

1. The first odd cluster of three lines is simple, and its eigenfunctions together embed the sphere. Write \(f\) for the first normalized odd mode. Every even energy is simple in the even sector. For all \(X\ge2\) the even eigenvalues \(\lambda_i\le X\) and their normalized eigenfunctions obey
\[
     |\lambda_i-\lambda_j|\ge e^{-C\log^2(2+X)}\quad(i\ne j),\qquad
     |\langle f^2,\phi_i\rangle|\ge e^{-C\log^2(2+X)}.           \tag{UW1}
\]
The first odd cluster lies in \((1.95,2.05)\), the first positive even cluster of dimension five in \((5.9,6.1)\), and every subsequent level exceeds 11.
2. Let \(g_1,\ldots,g_5\) be an orthonormal eigenbasis of that even cluster. There are fixed \(\delta>0\), integer \(K>1\), and a sequence of dyadic frequencies \(B\to\infty\) with next frequency \(B^K\). At each such sufficiently large \(B\) there exist at least \(c B^{1/16}\) spectral multipliers \(G_j\), \(0\le G_j\le I\), with ordered enclosing intervals of support in \([B^2/2,5B^2]\) separated by gaps \(\gtrsim B^{3/2}\). With \(a_B=e^{-10\log^2 B}\), every vector \(v\) in the positive even spectrum through \(B^\delta\) satisfies simultaneously
\[
      c\,a_B B^{-2}\|v\|
       \ \le\
           \left(\sum_{i=1}^5\|G_j(g_i v)\|^2\right)^{1/2}
       \ \le\ C\,a_B B^{-2+1/64}\|v\|.                            \tag{UW2}
\]
All statements hold for probability volume. Five letters remove the need for a lower bound for differentiation along a single gradient field.

## 1. Fixed open conditions and the finite perturbations

Use the norm
\[
         \|\rho\|_{\log}=\sum_{\ell\ {\rm even}}
                   e^{\log^2(2+\ell)}\|P_\ell\rho\|_{2,\sigma}
\]
of [LC](../equivalence_20261227b/last_coeff.md), with \(P_\ell\) round harmonic projection. Fix a small ball with room for a slightly larger one throughout the argument. Uniform bounds in every fixed smooth norm follow from the round harmonic estimates. Require \(\|\rho-1\|_\infty<1/4\). Simple first odd lines and the stated cluster and embedding conditions hold on such a ball by the splitting and openness arguments of [NM §1](../equivalence_20261227b/next_metric.md). Require also
\[
      \sum_{i=1}^5|\langle dg_i,\xi\rangle_{g_0}|^2\ge c|\xi|_{g_0}^2
                                   \qquad(\xi\text{ a covector}).   \tag{UW3}
\]
At the round metric the degree-two harmonics are the restrictions of traceless quadratics. For a unit tangent \(u\) at \(p\), the quadratic \((p\cdot x)(u\cdot x)\) has derivative one along \(u\) there. Compactness and continuity of the cluster projection into \(C^1\) preserve the estimate. The sum is invariant under an orthogonal change of the cluster basis.

We specify the finite-stage consequence of [LSQ](../equivalence_20261227b/last_spacing.md) and [LC](../equivalence_20261227b/last_coeff.md) that we use. There are an integer \(k>9\), a constant \(C_*>0\) and an energy \(M_0\), fixed on the ball, such that at any sufficiently large dyadic \(B\) one can perturb any density in the smaller ball by two even polynomials with
\[
\begin{array}{c|cc}
 &\text{degree at most}&\text{round }L^2\text{ norm at most}\\ \hline
 1&B^4&e^{-32\log^2 B}\\
 2&B^{2k}&e^{-8k^2\log^2 B}
\end{array}                                                       \tag{UW4}
\]
so the even gaps through \(8B^2\) are at least \(e^{-42\log^2 B}\) and the square coefficients at all even energies in \([M_0,6B^2]\) have modulus at least \(e^{-C_*\log^2 B}\).

For the first perturbation use uniform volume on the first polynomial ball. Exact simplicity through the required finite prefix holds almost everywhere inside it. Indeed on any repeated positive even eigenspace, take two normalized orthogonal vectors. The identity for their squared difference and twice their product in (LSQ2), and the same round truncation estimate, give a degree-\(B^4\) variation whose splitting form is nonscalar. This argument uses the common energy bound and works at a collision. Repeated arbitrarily small splittings give simplicity of any required finite collection of isolated clusters up to the fixed energy range. Locally the discriminant of such a cluster is analytic in the polynomial coefficients by the isolated spectral projection, and is not identically zero. Its zeros have volume zero by slicing in directions of nonzero finite derivatives and taking a countable neighborhood cover. Enlarge the energy range by a fixed factor to include the bordering cluster. The gap argument of LSQ §§1–2 applies directly. Its derivatives and total variation bounds use only uniform smooth bounds on the density, and the volume ratio is \(O(B^4 e^{32\log^2 B})\). The failure probability for reciprocal gap \(e^{-40\log^2 B}\) tends to zero after summing over the polynomially many lines and directions. Choose one successful perturbation giving even energy gaps at least \(e^{-41\log^2 B}\) through \(10B^2\).

For the second perturbation we need the derivative test of LC also for energies below the last octave. At each \(\mu\in[M_0/2,9B^2]\), use (LC13) with its frequency \(\sqrt\mu\), taking \(M_0\) sufficiently large. The unnormalized direction gives derivative of magnitude at least \(c B^{-2}\), with round norm \(O(B^{3/2})\). Its proof through (LC13) needs no inverse-gap bound. In the polynomial approximation of LC §4 use the upper frequency \(3B\) instead, as only \(\mu\le9B^2\) is needed in the recurrence for the high harmonic tail. Truncating through \(B^k\) gives supremum error \(C B^C e^{-c_1 k^2\log^2 B}\) with \(c_1>0\) independent of \(k\). This follows by iterating the inequality for \(T_n\) immediately before (LC14), with numerator \(9B^2\). The derivative loss is at most \(C B^2 e^{41\log^2 B}\), so choose fixed \(k\) sufficiently large. For every tested line there is now a unit polynomial direction in the second ball's underlying space with derivative of modulus \(\ge cB^{-4}\). The second derivative bound (LC15) keeps at least half this magnitude throughout the ball, and min–max preserves all gaps up to a factor two. The line-section argument of LC §4 at threshold \(e^{-8k^2\log^2 B}B^{-(2k+12)}\) has exceptional probability \(O(B^{-6})\) over the \(O(B^2)\) lines. Choose a successful second perturbation. All final energies in \([M_0,6B^2]\) come from the enlarged tested range. This proves (UW4) with, for example, \(C_*=8k^2+2\).

Choose an initial even polynomial density inside the smaller ball with simplicity and square nonvanishing on a prefix past \(2M_0\), using the finite-prefix perturbation in NM §1 and polynomial approximation. Reserve a small open neighborhood preserving these finite conditions.

## 2. Choosing the frequency stages

The estimates below involve only finitely many fixed-order Sobolev bounds on functions with spectrum through \(M=B^\delta\). We denote polynomial bounds in \(1+M\) by \((1+M)^C\), with exponents independent of \(\delta,K\). Take a fixed \(\delta>0\) sufficiently small that each such factor costs at most \(B^{1/128}\) for large \(B\). In particular take \(\delta<1/100\). Choose one integer \(K\) so large that
\[
           2k/K<1/100,\qquad 8K^2>10(C_*+100).
\]
Start at a sufficiently large dyadic \(B_1\) and use \(B_{j+1}=B_j^K\). At the current stage \(B\) the previous density \(\rho_0\) is a polynomial of degree at most \(B^{1/100}\), by (UW4) at the preceding stage. Write \(L_b=\rho_0^{-1}L_0\) for this background operator.

Take a fixed finite number \(b\) of pairs of small antipodally opposite coordinate patches covering the sphere, with smooth cutoffs \(\chi_\nu\), \(1\le\nu\le b\), so \(\sum_\nu\chi_\nu^2\ge c>0\). Each cutoff is supported on its patch pair and even. On each pair choose an even phase \(y_\nu\) having unit differential for the background metric. Use signed distance to a smooth local hypersurface and its antipodal copy. Patches and cutoffs can be chosen on smaller fixed neighborhoods of a near-round initial covering. Normal coordinates for all background metrics then give uniform bounds on every fixed derivative of the phases and a uniform lower bound on their round differential on the supports. This follows from the geodesic equation on the compact patches and the uniform smooth bounds. Disjointness between different pairs is unnecessary.

Set \(m_B=\lfloor B^{1/16}\rfloor\) and
\[
 \xi_{j,\nu}=B+((j-1)b+\nu)\lfloor B^{1/2}\rfloor,\qquad
 \eta=a_B\sum_{j=1}^{m_B}\sum_{\nu=1}^b
                               \chi_\nu\cos(\xi_{j,\nu} y_\nu).    \tag{UW5}
\]
Add the round projection of \(-\rho_0\eta\) through degree \(B^2\) and then apply (UW4) to the result. This is the next polynomial density. The round degree truncation error is \(O_N(a_B B^{-N})\) in every fixed smooth norm for each fixed \(N\), by taking sufficiently many derivatives of the finitely many smooth packets. Indeed their \(H^s\) norms after division by \(a_B\) are \(O_s(B^{s+1/16})\), and a degree-\(B^2\) tail gains \(B^{-2s}\) apart from any fixed target norm. The projected perturbation has logarithmic norm at most
\[
           C B^{1+1/16} e^{\log^2(2+B^2)}a_B.
\]
Both additions in (UW4) are also summable in that norm, using the Cauchy–Schwarz factor \(O(B^2)\) or \(O(B^k)\) on their respective lists of degrees. A sufficiently large first stage retains the chosen open conditions and gives a limit \(\rho\) in the logarithmic space.

All future changes from the end of a stage \(B\) have supremum at most \(e^{-8K^2\log^2 B}\) for large \(B\). This follows from the actual polynomial norm bounds before multiplication by the logarithmic weights. Min–max and the simple-line reduced inverse with inverse gap \(O(e^{42\log^2 B})\) preserve (UW4)'s lower bounds up to a factor two on the smaller final prefix through \(5B^2\), with the initial finite conditions covering the bottom of the list. More explicitly, along the segment from the stage to the limit, energies through this prefix move by at most \(C B^2\|\Delta\rho\|_\infty\), the gaps stay open and (LC8) bounds coefficient changes by \(C B^2 e^{42\log^2 B}\|\Delta\rho\|_\infty\). Taking the first stage with \(B^2\ge X\) and using \(B_{\rm next}=B^K\) proves (UW1), enlarging the constant for bounded \(X\). At any sufficiently large stage we also have, for the final metric,
\[
       \rho^{-1}=\rho_0^{-1}(1+\eta+e_B),\qquad
                 \|e_B\|_\infty=O_N(a_B B^{-N})\quad(N>0).         \tag{UW6}
\]
The two additions in (UW4), the round truncation error, future changes and \(\eta^2\) all have this smallness relative to \(a_B\).

## 3. High-frequency suppression of the background products

Write \(L=L_\rho\), \(M=B^\delta\) and \(P=\mathbf1_{[0,2M]}(L_b)\) in background function coordinates. The round, background and final \(L^2\) norms are uniformly equivalent. For any \(v\) supported in the final spectrum through \(M\),
\[
        \|(1-P)v\|_{H^2}\le C(1+M)^C\|\rho-\rho_0\|_\infty\|v\|_2 .
                                                                    \tag{UW7}
\]
Indeed for a normalized final eigenfunction \(u\) of energy \(\lambda\le M\),
\[
     (L_b-\lambda)(1-P)u=(1-P)\lambda(\rho/\rho_0-1)u .
\]
On the complement of \(P\), \((1+\lambda')/(\lambda'-\lambda)\) is uniformly bounded for large \(M\). Elliptic estimates give (UW7) for a single input, and expansion over \(O(1+M)\) modes gives the general statement. It also applies to \(Lv\) and to the cluster functions and their Laplacians. Every fixed Sobolev norm of all these low inputs is bounded by \((1+M)^C\) times their input norm by elliptic estimates.

For a unit such \(v\) and a letter \(g=g_i\), put
\[
       A=(Lg)v+g(Lv)-2\langle dg,dv\rangle_{\rho_0g_0}.
\]
Let \(A_0\) be the expression obtained by replacing \(g,v,Lg,Lv\) individually by their \(P\)-projections. In particular the projected \(Lv\) is \(P(Lv)\). By (UW7), the product rule and uniform low Sobolev bounds,
\[
 \|A-A_0\|_{H^1}\le C(1+M)^C a_B B^{1/16},\qquad
                   \|L_b A_0\|_2\le C(1+M)^C.                    \tag{UW8}
\]

We need an estimate much smaller than the amplitude \(a_B\) for the background alone. In fact
\[
                \|\mathbf1_{[B^2/2,\infty)}(L_b)A_0\|_2
                                                   \le e^{-B^{1/10}}
                                                                    \tag{UW9}
\]
for sufficiently large \(B\). To check the dependence on the changing background, set \(n=\lfloor B^{1/2}\rfloor\), \(d_0=\max(1,\deg\rho_0)\le B^{1/100}\). For any normalized background mode \(u\) of energy \(\lambda\le2M\), the equation \(L_0u=\lambda\rho_0u\) gives
\[
              \|P_{>m}u\|_2\le C M m^{-2}\|P_{>m-d_0}u\|_2
\]
in round harmonic coordinates. Iterating for \(\lfloor m/(2d_0)\rfloor\) steps at \(m\ge n\) gives exponentially small tails. Summing the bounds with the round polynomial derivative estimates gives \(C^2\) error \(O(e^{-c B^{2/5}})\) on truncating at \(n\), also for low linear combinations in \(A_0\). Since \(\|\rho_0-1\|_\infty<1/4\), a geometric series in \(1-\rho_0\) through order \(\lfloor n/d_0\rfloor\) gives a polynomial \(p\) of degree \(\le n\), uniformly bounded, with
\[
                        \|\rho_0^{-1}-p\|_\infty\le e^{-c B^{2/5}} .
\]
Approximating all factors in \(A_0\) this way gives a polynomial of degree \(O(n)\), with polynomially bounded norm and \(L^2\) error \(O(e^{-c' B^{2/5}})\). For gradients use the ambient polynomial gradient projected by \(I-\omega\omega^{\mathsf t}\) on the unit sphere.

Let \(Q=\mathbf1_{[B^2/2,\infty)}(L_b)\) and start with that polynomial as \(p_0\). Recursively put \(p_{s+1}=2 B^{-2}pL_0p_s\) through \(J=\lfloor B^{1/8}\rfloor\). The degrees are \(O((J+1)n)\), so each step has norm ratio at most \(C B^{-2}(J+1)^2 n^2\le C' B^{-3/4}\), using uniform equivalence of norms. Spectral calculus gives
\[
          \|Qp_s\|_{2,b}\le 2 B^{-2}\|Q L_b p_s\|_{2,b}
                 \le \|Qp_{s+1}\|_{2,b}+C e^{-c B^{2/5}}\|p_s\|_{2,b}.
\]
Iteration and polynomial approximation give (UW9). This argument uses a polynomial background at the previous stage and only a fixed power bound on its degree.

## 4. Window estimates at the final metric

Choose an even real smooth function \(0\le\psi\le1\), equal to one on \([-1/2,1/2]\), supported on \((-1,1)\). Define
\[
     G_{j,\nu}=\psi\big((L-\xi_{j,\nu}^2)/(B^{3/2}/4)\big),\qquad
                         G_j=\sum_{\nu=1}^b G_{j,\nu}.
\]
Use \(G_{j,\nu}^b\) for the identical cutoff with \(L_b\). The narrow supports are disjoint and their enclosing intervals in successive groups have gaps \(\gtrsim B^{3/2}\). The proof of [NO (NO4)–(NO5)](../equivalence_20261227b/next_octaves.md), or the Fourier formula for \(\psi\) and one Duhamel integral, gives
\[
\begin{split}
    \|(G_{j,\nu}-G_{j,\nu}^b)u\|_2
              &\le C B^{-3/2}\|\rho-\rho_0\|_\infty\|L_bu\|_2,\\
               \|G_{j,\nu}u\|_2&\le C B^{-1}\|u\|_{H^1}.
\end{split}                                                        \tag{UW10}
\]
Indeed \(L-L_b=(\rho_0/\rho-1)L_b\), and the two exponential groups have uniformly bounded norms in round coordinates. Combining (UW8)–(UW10) proves
\[
                        \|G_{j,\nu}A\|_2=o(a_B)
\]
uniformly on the specified inputs. This is why a pre-existing high coefficient of unknown size cannot cancel the next packet.

Write
\[
      T_{i,\nu}=\chi_\nu\langle dg_i,dv\rangle_{\rho_0g_0},\qquad
                 W_{i,j,\nu}=T_{i,\nu}\cos(\xi_{j,\nu}y_\nu).
\]
The amplitudes have \(C^2\) norm bounded by \(C(1+M)^C\). For unit \(v\) supported on the positive even levels, (UW3), the covering and the positive spectral gap imply
\[
                   \sum_{i,\nu}\|T_{i,\nu}\|_2^2\ge c>0.
\]
Integration by parts against twice the phase, using a vector field on each patch with derivative of \(y_\nu\) equal to one, gives
\[
         \|W_{i,j,\nu}\|_2^2
                =\tfrac12\|T_{i,\nu}\|_2^2+O((1+M)^C/B).
\]
Since the phase has unit speed for the background and (UW6) changes its squared speed by \(O(a_B B^{1/16})\),
\[
              \|(L-\xi_{j,\nu}^2)W_{i,j,\nu}\|_2
                                                    \le C B(1+M)^C .
\]
Thus \(G_{j,\nu}\) recovers its own packet with \(O(B^{-1/2}(1+M)^C)\) error and sees at most that norm from any other packet of the same letter. There are only \(O(B^{1/16})\) packets. By the product rule and (UW6),
\[
    L(g_i v)=A-2a_B\sum_{j',\nu'}W_{i,j',\nu'}+E_B,\qquad
                          \|E_B\|_2=o(a_B).
\]
Here \(A\) is for \(g_i\). After applying \(G_{j,\nu}\), the right side is \(-2a_B W_{i,j,\nu}+o(a_B)\) uniformly, including the error from its own packet. For each \(j\) some pair \(i,\nu\) has \(\|W_{i,j,\nu}\|\gtrsim1\). The upper bound for the direct sum over \(i,\nu\) is \(C a_B B^{1/64}\) by the choice of \(\delta\). The spectral supports for different \(\nu\) are disjoint, and dividing by the energies in \([B^2/2,5B^2]\) proves (UW2). This completes UW. \(\square\)
