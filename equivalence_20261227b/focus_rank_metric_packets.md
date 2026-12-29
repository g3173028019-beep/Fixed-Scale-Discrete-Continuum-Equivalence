# Moving spectral windows with a common input norm in dimension four

This proves the window assertion (RT7) in [the rank-two spatial tail theorem](focus_rank_metric.md). The construction tests a growing input space of dimension comparable to \(X^2\) in more than \(X^4\) disjoint intervals. Two different perturbation estimates are needed for the smooth and Gevrey topologies.

## 1. Generic inputs

Work on a closed connected smooth four-manifold with the smooth topology or on \(\mathbb T^4\) with the weighted Fourier topology (RT2) for the contravariant density \(A=\sqrt{\det g}\,g^{-1}\). In these coordinates \(G=g^{-1}=\mathcal J(A)=(\det A)^{-1/2}A\). The latter Banach norm is submultiplicative up to the chosen fixed matrix norm, by subadditivity of the cube root, and controls every fixed smooth norm. Its positive definite cone is open. The metric need only be obtained by smooth inversion on the real torus.

In either topology generic metrics have simple spectrum, Morse positive eigenfunctions and cyclic squares. In the smooth topology use [EC](../dimensions_20261227/generic_cyclicity.md) and the first-jet argument of [the scalar variation lemma](../reconstruction_20261226/curved_review.md). Here are the details needed in (RT2). For each finite prefix, a smooth perturbation arbitrarily small on the real torus makes the cluster containing the prefix simple, including its whole last multiplicity. Approximate that density perturbation by a real Fourier polynomial in sufficiently many finite smooth norms. Along the segment in the density coordinate the cluster remains isolated if the perturbation on the real torus was small. Its discriminant depends analytically on the segment parameter by the finite Riesz projection. The endpoint is simple, hence there are simple prefixes arbitrarily close to parameter zero even in the weighted norm. On an open simple-prefix set the same argument with \((\int\phi_i^2\phi_j)^2\), using the smooth density from EC, proves each nonvanishing claim. It suffices that the chosen Fourier polynomial direction have finite weighted norm, however large. Finally the pointwise parameter derivatives of the eigenfunction gradient are onto by the first-jet lemma. Finitely many smooth density directions suffice near the compact critical set by continuity. Replacing those by Fourier polynomials preserves surjectivity there, by continuity of the simple projection and its derivatives in sufficiently high fixed smooth norms. The joint zero set of the gradient in parameter and point is then a submanifold. Regular values of its projection to parameters give Morse eigenfunctions by Sard's theorem. Arbitrarily small parameters in the weighted topology suffice. All these finite conditions are open in the indicated simplicity regions. Taking countable intersections proves the claims.

In a given open neighborhood choose a base with the selected eigenfunction simple and Morse. For (RT2) take the base density itself a Fourier polynomial by density and openness. Thus its metric and the local normal coordinates below are real analytic. The sign of the chosen eigenfunction is fixed locally. The eigenfunctions and high spectral subspaces appearing in the estimate itself will be those of the perturbed metric.

## 2. Tests and a lower norm independent of the spectral scale

Choose a finite collection of normal coordinate boxes and fixed real elementary symmetric density matrices \(B_\nu\) as in [SW](surface_fifth_windows.md). At each center choose an orthonormal coframe and for each elementary symmetric matrix use a zero column \(p\) and a normal coordinate \(y_\nu\) in that direction. In its own box \(G(dy_\nu,dy_\nu)=1\), \(B_\nu dy_\nu=0\). Choose cutoffs \(\chi_\nu\) positive at the corresponding centers so that the cometrics \(\chi_\nu D\mathcal J_A(B_\nu)\) span pointwise throughout the manifold, using the density coordinate change in each chart. This is possible by invertibility at each center and compactness. Boxes may overlap, and the perturbations are added as densities. In particular there are constants \(c,C>0\) such that for covectors \(\alpha,\xi\),
\[
       c|\alpha|^2|\xi|^2
         \le\sum_\nu|\chi_\nu D\mathcal J_A(B_\nu):
                                      (\alpha\odot\xi)|^2
         \le C|\alpha|^2|\xi|^2.                                 \tag{RP1}
\]
For (RT2) use cutoffs of Gevrey order two in the ambient analytic torus coordinates. They can be taken as products of rescaled one-variable bumps \(e^{-1/(1-u^2)}{\bf1}_{|u|<1}\) supported in smaller rectangles. The derivative bounds \(C^{j+1}(j!)^2\) follow by the Cauchy estimate in a disk of radius a small constant times distance to the endpoints, using the gain \(e^{-c/\operatorname{dist}}\). Only the cutoff must be compactly supported. The coordinate phase and coefficient transformation are analytic on its support neighborhood.

For nearby smooth metrics \(g'\) with normalized eigenfunction \(f'\), take mean-zero real \(v\) and define
\[
      T_\nu(v)=\chi_\nu D\mathcal J_A(B_\nu):(df'\odot dv),
      \qquad
      \mathcal N(v)^2=\sum_\nu\|T_\nu(v)\|_{2,g'}^2 .
\]
The coefficients in this test are at the base metric. The Morse hypothesis gives a uniform estimate \(\|v\|_{2,g'}\le C_0\mathcal N(v)\). Indeed away from small disjoint coordinate balls about the critical points \(|df'|\) is uniformly positive. In each ball it is bounded below by a fixed multiple of distance to its displaced critical point, by invertibility of the Hessian and \(C^2\) closeness. The complement of smaller balls is connected. Take \(a\) the average of \(v\) there in one fixed background measure. The ordinary Poincaré inequality there controls \(v-a\) by \(\mathcal N(v)\). In a ball use a cutoff equal to one on the smaller ball and supported in the larger one, and apply
\[
     \|u\|_{L^2(dx)}
        \le \frac2d \||x-x_*|\nabla u\|_{L^2(dx)},\qquad
                        u=\chi(v-a).
\]
This follows by integrating the divergence of \((x-x_*)u^2\) and Cauchy–Schwarz. The cutoff-gradient term is controlled on the previous complement. Uniform coordinate norm comparisons and (RP1) give the estimate on the whole manifold, since \(v\) has zero \(g'\)-mean. Thus \(\mathcal N\) is a Euclidean norm on the tested space, and \(|v|_*=C_0\mathcal N(v)\) dominates \(\|v\|_2\). The norm will be common to all the output windows at the same cutoff.

## 3. Frequencies and perturbation size

Use a large real \(X\) and put \(M=\lfloor X^{17/4}\rfloor\). Let \(N=\lceil X^{11/2}\rceil\) in the weighted topology, with a possibly larger fixed power of \(X\) in the smooth construction. If there are \(b_0\) tests put \(S=\lfloor N/(2b_0 M)\rfloor\) and choose the \(b_0 M\) frequencies
\[
          \xi_{j,\nu}=N+S(b_0 j+\nu),\qquad
                       0\le j<M,\quad 0\le\nu<b_0 .
\]
The spacings satisfy \(S\ge c X^{5/4}\), and \(N\le\xi_{j,\nu}<2N\). For each frequency take a narrow spectral interval about \(\xi_{j,\nu}^2\) of half-width \(NS/4\). Let \(I_j\) enclose the consecutive \(b_0\) intervals of group \(j\), with no additional gap at either end. Change all outer endpoints by less than one if necessary to avoid the final spectrum. These \(I_j\) are disjoint and inside \([N^2/2,5N^2]\).

Use independent copies of the same sign rule within each family of carriers with phase \(y_\nu\). For each \(\nu\) the signs \(\sigma_{j,\nu}\) in that arithmetic progression can be taken with
\[
 \left\|\sum_{j=0}^{M-1}\sigma_{j,\nu}
                   \exp(\mathrm i\xi_{j,\nu} y)\right\|_\infty
                                                \le C\sqrt M .
\]
Use the dyadic Rudin–Shapiro construction in SW separately on successive blocks of the binary decomposition of \(M\). The sum of their square roots is \(O(\sqrt M)\). The derivative bounds are \(C_l N^l\sqrt M\) by the polynomial degree bound as in SW.

Vary the contravariant density by
\[
         A'=A+\eta\sum_{j,\nu}\sigma_{j,\nu}
                           B_\nu\chi_\nu\cos(\xi_{j,\nu}y_\nu),
\]
using the chart transformations on the displayed tensors. In dimension four the principal variation is \(D\mathcal J_A\) applied to this entire sum. No leading derivative hits a phase in the divergence term, because each density perturbation annihilates its own phase differential. On changing charts, derivatives of the tensor transformation and the Jacobian cost only fixed factors. Thus the coefficients of \(L'-L\) and the relative volume change have \(C^l\) norms \(O_l(\eta N^l\sqrt M)\) whenever these perturbations are small through the stated orders.

In the smooth case take an even integer \(m\) above the finite seminorms of the given neighborhood and above 16. Use \(\eta=N^{-m+1/4}\) and \(N=\lceil X^B\rceil\) with \(B\ge11/2\) large enough in terms of \(m\), as specified below. The changes tend to zero through order \(m-1\). In (RT2) take \(\eta=\exp(-A_1 N^{1/3})\) with a sufficiently large fixed \(A_1\) depending on the analytic base and charts. This gives convergence in the required weighted norm. In fact for a single carrier with analytic phase near the cutoff, each pure coordinate derivative of order \(l\ge1\) is bounded by
\[
                       C^{l+1}\max(N,l^2)^l .
\]
For the exponential apply the holomorphic Cauchy estimate on a disk of radius \(c\min(1,l/N)\), using reality on the real axis to bound its growth by \(e^{Cl}\). Then include the Gevrey cutoff and analytic coefficients by Leibniz. At Fourier indices \(|k|>C' N\) take \(l=\lfloor c'\sqrt{|k|}\rfloor\) in the largest coordinate and integrate by parts, choosing \(C'\) large and \(c'\) small. This gives \(C e^{-c''\sqrt{|k|}}\) in the tail. Below that threshold the weighted sum costs at most \(C(1+N)^4 e^{C N^{1/3}}\). Summing over the polynomial number of carriers proves the claim after increasing \(A_1\). The fixed constants in the exponential need not be uniform over analytic bases, since the final window threshold uses a strictly larger power of \(X\).

## 4. Conditioning the group projections

Let \(v\) range over the \(L^2(g')\)-unit sphere of \(V_X'={\bf1}_{(0,X)}(L')L^2\). The following estimates are uniform in \(v\). By the ordinary elliptic estimate through the fixed required orders, \(\|v\|_{H^k}\le C_k X^{k/2}\) for \(0\le k\le m+1\) in the smooth construction, and for any fixed \(k\) in the Gevrey case. At odd orders use the Dirichlet form for the bottom \(H^1\) estimate. The same estimate for \(L'v\) has one extra factor \(X\). The fixed-index \(f'\) and \(L'f'\) have uniform bounds in these norms independently of \(X\). For moving choices of \(X\) a cut off the final spectrum can always be used. More precisely the perturbation can first be made at input bound \(2X\), then any cut in \((X,2X)\) off the finite spectrum may be used. To keep the exact count \(M\) for that final cut instead take a cut just **below** \(X\) in \((X-1,X)\). All strict asymptotic thresholds below have slack under this change.

Set \(W_{j,\nu}=T_\nu(v)\cos(\xi_{j,\nu}y_\nu)\). The amplitude has \(H^l\) norm at most \(C X^{(l+1)/2}\) for \(0\le l\le4\). The same conjugation as in SW gives
\[
  \|(L'-\xi_{j,\nu}^2)^2 W_{j,\nu}\|_2
          \le C\big(X^{5/2}+NX^2+N^2 X^{3/2}\big)
          \le C'N^2 X^{3/2}.
\]
Indeed in the conjugated operator the second-order part has uniformly bounded coefficients, while the lower order terms have \(C^2\) coefficients \(O(N)\), using the unit-speed coordinates and \(N^2\|G'-G\|_{C^2}=o(1)\). The packet squared norm is \(\frac12\|T_\nu(v)\|_2^2+O(X^{3/2}/N)\), by one integration by parts with the moving density and the two amplitude norms. For the packet's own narrow projection the leakage is \(O(X^{3/2}/S^2)\). On another narrow interval at index distance \(l\) its projected norm is \(O(X^{3/2}/(S^2l^2))\). On another group the same estimate uses distance to the closest index of that group. Consequently on the whole group \(I_j\) one has
\[
  \left\|\Pi_{I_j}(L')\sum_{j',\nu}\sigma_{j',\nu} W_{j',\nu}\right\|_2
           =2^{-1/2}\mathcal N(v)+o(1).                         \tag{RP2}
\]
For this equality compare with the sum of the group's own narrow projections, orthogonal by disjointness. The omitted pieces cost \(O_{b_0}(X^{3/2}/S^2)=o(1)\) by summation of the squared inverse index gaps. The uniform lower bound on \(\mathcal N(v)\) absorbs all absolute \(o(1)\) errors.

Write the exact product expansion
\[
 \begin{split}
    L'(f'v)&=B'-2\eta\sum_{j,\nu}\sigma_{j,\nu}W_{j,\nu}+E',\\
    B'&=(L'f')v+f'L'v-2G:(df'\odot dv),\qquad
           \|E'\|_2\le C\eta^2 M\sqrt X=o(\eta).
 \end{split}                                                     \tag{RP3}
\]
Here the old cometric in \(B'\) is essential. In the smooth case \(\|B'\|_{H^m}\le C_m X^{m+3}\) by multiplication and the indicated elliptic estimates. Hence \(\|\Pi_{I_j}(L') B'\|\le C_m N^{-m}X^{m+3}\) by composing \(m/2\) powers of \(L'\), using its coefficients only through \(m-2\). With \(B>4(m+4)\) this is \(o(\eta)\). The Gevrey case is proved next.

## 5. Gevrey topology and the baseline leakage

In this case \(N=\lceil X^{11/2}\rceil\) and \(\eta=e^{-A_1 N^{1/3}}\). A fixed-order inverse-power estimate would be too large. Fix a sufficiently small constant \(c>0\), chosen below for the analytic base, and write \(P_0={\bf1}_{[0,cN^2]}(L)\). All norm comparisons across the two metrics use the identity map on functions. For any unit vector \(v\) from the moving frequency space of energy at most \(X\),
\[
    \|(I-P_0)v\|_{H^j}
       \le C_c\eta\sqrt M\, X\,N^{j-2},\qquad j=0,1 .           \tag{RP4}
\]
Indeed \(L-L'\) on that subspace has operator norm at most \(C\eta\sqrt M X\) by the coefficient bounds and the \(H^2\) estimate. Between the two spectral bands solve the Sylvester identity as in [the lower article, (19)](lower.tex). In the integral for the high projection, the left semigroup has \(L^2\)-to-\(H^j\) norm at most \(C(1+t^{-j/2})e^{-cN^2t/2}\) on \(\operatorname{ran}(I-P_0)\), and the right one has norm at most \(e^{Xt}\). Integration gives (RP4). For \(f',L'f'\) the \(X\) factor can be replaced by a constant by restricting to their fixed energy line. For \(L'v\) include one extra \(X\).

Put \(B'_0\) equal to (RP3)'s baseline with \(f',L'f',v,L'v\) individually replaced by their \(P_0\)-projections. Then
\[
       \|B'-B'_0\|_2
           \le C_c\eta\sqrt M\,(X^2/N+X^3/N^2)=o(\eta).
\]
For the differentiated product, the discarded part of \(f'\) in \(H^1\) costs \(C_c\eta\sqrt M/N\) and \(\|v\|_{C^1}\le C X^2\) by \(H^4\) embedding. The retained \(P_0 f'\) has bounded \(C^1\) norm, and the discarded \(v\) in \(H^1\) obeys (RP4). For the other products use the \(j=0\) estimates and \(\|L'v\|_\infty\le C X^3\). The projections \(P_0\) are uniformly bounded on every fixed-order base Sobolev space by spectral calculus and elliptic norm equivalence. In particular \(\|B'_0\|_{H^2}\le C X^2\), using the \(H^3\) bound on \(v\), the \(H^2\) bound on \(L'v\), and sufficiently many fixed derivatives of the low-index factors.

We next prove that \(\|{\bf1}_{(N^2/8,\infty)}(L)B'_0\|_2=O(e^{-c' N})\). Each normalized eigenfunction of the fixed analytic metric extends to fixed smaller complex charts with sup norm through one derivative at most \(C e^{C\sqrt{1+\lambda}}\), by the harmonic-function argument of [MW, (MW6)](general_metric_wave.md). The fixed low sums through \(cN^2\) have polynomially many terms and polynomial \(L^2\) bounds. Thus on smaller fixed complex charts the products in \(B'_0\) have sup norms at most \(C N^C e^{C\sqrt c N}\), with the coefficient of \(\sqrt c N\) independent of the small \(c\). Nested Cauchy estimates for the analytic operator \(L\) with \(q\) equal radius losses give
\[
              \|L^q B'_0\|_2\le C N^C e^{C\sqrt c N}(C q^2)^q .
\]
Use \(q=\lfloor c_1N\rfloor\) with \(c_1\) sufficiently small that the cost \( (8C q^2/N^2)^q\) decays exponentially, then choose \(c\) small enough to absorb \(e^{C\sqrt c N}\). This proves the tail estimate. These constants depend only on the fixed base, never on \(N\).

It remains to project the base part \(w={\bf1}_{[0,N^2/8]}(L)B'_0\) at moving energies above \(N^2/2\). The same Sylvester integral gives
\[
         \|{\bf1}_{[N^2/2,\infty)}(L')w\|_2
                      \le C N^{-2}\eta\sqrt M\,\|w\|_{H^2}
                      \le C N^{-2}\eta\sqrt M X^2 .
\]
Indeed the right factor \(e^{t L}w\) has \(H^2\) norm at most \(C e^{t N^2/8}\|w\|_{H^2}\) by spectral calculus. The middle difference has \(H^2\)-to-\(L^2\) norm \(O(\eta\sqrt M)\). The left decay is \(e^{-t N^2/2}\). This avoids charging the entire frequency cutoff to the low smooth factor. All errors together are \(o(\eta)\), using \(\sqrt M\le X^{17/8}\) and \(N\ge X^{11/2}\).

## 6. A residual set of successful scales

From (RP2)–(RP3) and the bounds on the baseline, for all sufficiently large chosen \(X\) every group satisfies
\[
       c_2 \eta N^{-2}\mathcal N(v)
              \le\|\Pi_{I_j}(L')M_{f'} v\|_2
              \le C_2 \eta N^{-2}\mathcal N(v)
                    \quad(v\in V_X') .
\]
The ratio \(C_2/c_2\) can be absolute: the projected sum in (RP2) lies between one half and twice \(\mathcal N(v)\) eventually, and all energies used lie in \([N^2/2,5N^2]\). Use \(C_0\mathcal N(v)\) from Section 2 as the norm dominating \(L^2\). Increasing its scale slightly gives strict domination on the unit sphere. The coefficient \(h_X\) can be a sufficiently small fixed multiple of \(\eta N^{-2}/C_0\) with strict slack in both inequalities of (RT7), allowing for example ratio constant 1000. In the smooth argument this exceeds \(X^{-\omega(X)}\) for every sufficiently large \(X\) at the chosen fixed \(m,B\). In the Gevrey argument it exceeds \(e^{-X^{\mu'}}\) whenever \(\mu'>11/6\), since \(N^{1/3}=O(X^{11/6})\).

For rigorous openness fix the input cut off the spectrum slightly below \(X\) as in Section 4. There are still at least the required number of groups for that cut. Keep all group endpoints off the spectrum. State the requested property as existence of a Euclidean norm on the finite input space strictly dominating its ordinary norm and giving both strict bounds with the stated threshold. On nearby metrics the simple probe and these finitely many spectral subspaces vary continuously by their Riesz projections. Transport the chosen norm by a local continuous orthonormal identification and retain the strict estimates by compactness of the unit sphere. The union over cuts above each fixed lower limit is therefore open. The perturbations above prove density of each such union in the relevant topology. Intersect over integer lower limits and probe indices and impose the spectral properties of Section 1. For the Gevrey claim also intersect over a decreasing countable sequence of exponents tending to \(11/6\). This proves (RT7) and completes [RT](focus_rank_metric.md). \(\square\)
