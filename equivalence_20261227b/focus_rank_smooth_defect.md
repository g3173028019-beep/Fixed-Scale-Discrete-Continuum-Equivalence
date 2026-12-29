# A necessary size of the hidden two-clock discrepancy in a cubic model

The stable input count in [ER](mixed_endpoint_rank.md) concerns **actual** nonnegative sums of two times. One can get past this count if the hidden motions are even approximately related by fractional powers. The proof exploits zeros of an analytic matrix element supported outside a graph ball. It does not posit that fractional powers are stochastic. In fact the analytic continuation in this note acts only in the proof.

## 1. Statement

Take the smooth four-dimensional targets with the simultaneous successful input and output tests 1 and 2 of [MA, Section 2](lead_mixed.md), with input energy exponents
\[
                  \tfrac12<\beta_-<\beta_+<\tfrac23 .
\]
These are the admissible parameters of MA with auxiliary rank three. Its smooth-side construction is independent of the two **actual** times below. Intersect with the simple-spectrum cyclic-square condition there. Fix a finite list of positive times of rational rank two, an identified normalized bounded eigenprobe \(g\), a common reversible comparison through five on all positive mixed gaps, and an upper stationary gap for one listed step. Use \(P_1,P_2\) for two of the independent listed steps at times \(t_1,t_2\), put \(\xi=t_2/t_1\), and let \(U\) be the isometry supplied by the paired observations. The measured identities are
\[
       P_j U=U e^{-t_j L},\qquad U^*M_g U=M_f,\qquad
                         P_1g^2=Ue^{-t_1L}f^2 .                 \tag{H1}
\]
Define the self-adjoint contractions \(A=P_1^2,\ B=P_2^2\) and
\[
                         C=B-A^\xi .                            \tag{H2}
\]
These two squared steps are positive semidefinite. They need not commute. The operator \(C\) vanishes on \(U L^2\) and has range in its orthogonal complement, by the measured action and self-adjointness. Let
\[
         \mathcal F_N=\operatorname{span}\{U^*M_g B^j C v:
                       v\in L^2(\pi),\ 0\le j<N\}.
                                                                  \tag{H3}
\]
This is the part of the hidden discrepancy seen through the subsequent observed multiplication. Write \(H_R=\log\log R\) and take the successful scale integers \(R\) in MA, with \(R\) sufficiently large for all logarithms to be positive.

**Theorem HD.** If \(|B_D(o)|=O((1+D)^3)\) at even one site in the union support graph, then for some fixed \(C_0,c_0>0\) and all sufficiently large successful \(R\),
\[
        N_R=\lceil C_0 R^{\beta_+} H_R\rceil,\qquad
                        \dim\mathcal F_{N_R}\ge c_0 R\log R .   \tag{H4}
\]
In particular the measured comparison cannot have \(P_2^2=(P_1^2)^\xi\), even modulo finite rank. The same exclusion holds when \(U^*M_g\) annihilates the entire \(B\)-orbit of the discrepancy. Neither a sign assumption on the original steps nor global commutation is needed.

For the quantitative strengthening define
\[
             \Omega(n)=\max_{1\le j\le n}
                \log^+\frac1{\operatorname{dist}(j\xi,\mathbb Z)} .
\]
There are fixed constants \(c_1,C_1>0\) such that the operator-norm approximation numbers of \(C\) obey
\[
     s_{\lfloor c_1 R\log R/N_R\rfloor}(C)
       \ \ge\ \exp[-C_1(N_R^2+N_R\Omega(N_R))]
                     \qquad(R\text{ sufficiently large successful}). \tag{H5}
\]
Here \(s_k(C)=\inf_{\operatorname{rank}C'<k}\|C-C'\|\). For example if \(\Omega(n)=O(n)\), (H5) excludes a compact discrepancy with \(s_k(C)\le C' e^{-c' k^{2+\delta}}\) for any fixed \(\delta>0\), upon choosing \(\beta_+\) sufficiently close to \(1/2\). Countably many of these choices can be imposed on the smooth residual set from MA. A quadratic irrational ratio satisfies the stated arithmetic bound by clearing its rational minimal polynomial at nearest rational approximants. This gives a rank-two test on the hidden relation in addition to the amplitude obstruction in [TE](mixed_two_escape.md).

## 2. A finite set of zeros outside the spatial support

The elementary estimate needed here is for Hilbert-valued holomorphic \(F\) of norm at most \(C_F\) in the right half-plane. Suppose
\[
              \|F(a)\|\le\epsilon \quad
          (a\in\mathcal A_N=\{j+\xi k:N\le j,k<2N\}).
\]
There are \(N^2\) distinct real nodes. For every \(1\le s\le (1+\xi)N/2\),
\[
       \|F(s)\|\le C_F e^{-cNs}
                   + C \epsilon\exp[C(N^2+N\Omega(N))].          \tag{H6}
\]
If \(\epsilon=0\) only the first term is used, with no arithmetic control required.

For a proof put \(b_a(z)=(z-a)/(z+a)\) and \(B_a(z)=\prod_{d\in\mathcal A_N,\ d\ne a} b_d(z)\). Each factor has norm at most one in the half-plane. We have
\[
               |B_a(a)|^{-1}\le \exp[C(N^2+N\Omega(N))].
\]
Indeed the denominators \(a+d\) are \(O_\xi(N)\). In each of the \(N\) rows of fixed second index, first-index differences are distances of consecutive integers to a translated origin. The closest nonzero distance is at least \(e^{-\Omega(N)}\) in the other rows. The remaining ordered distances are at least \(j/2\) after removing one closest point. In the row containing the reference node the other differences are nonzero integers. Thus the log cost in a row is \(O_\xi(N+\Omega(N))\) by the factorial bound. Subtract \(\sum_a F(a)B_a(z)/B_a(a)\). The resulting bounded function has all the prescribed zeros, so its norm at \(s\) is bounded by its global norm times \(\prod_a|b_a(s)|\), by the disk Schwarz lemma applied to each scalar pairing and division by the finite product. Each factor is at most \(e^{-2s/a}\), and \(a\le2(1+\xi)N\). This proves (H6).

Let \(\Pi_D\) on the sites project to the ball \(B_D(o)\). Put \(D=\lceil A_0 R H_R\rceil\) for a sufficiently large fixed \(A_0\) to be chosen below and
\[
                    w=P_1g^2,\qquad w_0=\Pi_{\lfloor D/3\rfloor}w .
\]
The vector \(w\) is bounded, and the lazy contraction at the gapped step gives \(\|w-w_0\|_2\le C e^{-cD}\). For \(\Re z>0\), \(A^z\) is a holomorphic contraction by the spectral theorem, assigning zero at the spectral point zero. We have the identity
\[
                U^* M_g A^s w= f\,e^{-(2s+1)t_1 L} f^2
                                      \qquad(s>0)                \tag{H7}
\]
from (H1). This identity for the full \(w\) follows entirely from the measured reducing space.

Take the smooth row space \(E_D=\operatorname{ran}(U^*\Pi_D)\) and let \(Q\) project off the closed span of \(E_D+\mathcal F_{2N}\). Apply (H6) to
\[
                          F(z)=Q U^*M_g A^z w_0 .
\]
Its norm is bounded by \(\|g\|_\infty\|w\|_2\). At the stated grid nodes the exact telescoping identity is
\[
          B^k A^j-A^{j+\xi k}
           = \sum_{l=0}^{k-1} B^l C A^{j+\xi(k-1-l)}.             \tag{H8}
\]
This needs no commutation, since consecutive terms cancel in the indicated order. The first term \(B^k A^j w_0\) is supported in \(B_D(o)\) since its additional distance is at most \(2(k+j)<8N=o(D)\) in the application. Multiplication by \(g\) preserves that support. All the remaining terms land in \(\mathcal F_{2N}\) after applying \(U^*M_g\). Thus \(F\) vanishes exactly at every node.

More generally take any bounded \(C'\) of finite rank and use the corresponding span \(\mathcal F_{2N}'\) formed by replacing \(C\) by \(C'\) in (H3). With \(Q\) now projecting off \(E_D+\mathcal F_{2N}'\), the norm at the nodes is at most \(2N\|g\|_\infty\|w\|_2\|C-C'\|\), by (H8). The use of the truncated input before testing zeros matters. Applying an inaccurate interpolation formula to measured samples of the full orbit and truncating afterward would amplify the stationary-tail error.

## 3. Transferring synthetic inputs with a low-rank error space

Set \(S_R=R H_R\). The input test in MA supplies at least \(\ell=\lfloor c_*R\log R\rfloor\) orthonormal mean-zero vectors
\[
              v_i=\sum_{\alpha} d_{i\alpha} e^{-t_\alpha L}f^2,
                       \qquad \|d_i\|_1\le e^{C_* S_R}.           \tag{H9}
\]
Here the \(t_\alpha\) are the **synthetic** times in test 1 of MA, before any interpolation to actual sums. This follows by singular vector selection and normalizing the output columns. There are polynomially many input columns and thus only a polynomial loss in passing to the coefficient \(\ell^1\) norm. The zero-sum constraints give the mean-zero assertion. In particular
\[
           R^{1-\beta_+}\le t_\alpha\le2R^{1-\beta_-}.
\]
The component of each normalized vector above the smooth energy cut \(B_R\in(R^2,2R^2)\) costs \(O(e^{C_*S_R-R^2})\) for large \(R\). The test (MA3) on the whole low subspace therefore gives (MA8) on all \(\ell\) columns, and on any orthonormal combinations of them. For the latter statement the low projected combinations retain least singular value \(1-o(1)\) and the high operator error loses only \(\sqrt\ell\).

Choose \(A_0\) fixed sufficiently large to pay for the coefficient bound in (H9) out of the stationary-tail decay at \(D=\lceil A_0 S_R\rceil\). Now choose \(C_0\) in (H4) sufficiently large and use \(N=\lfloor N_R/2\rfloor\). For \(s=(t_\alpha-t_1)/(2t_1)\) we have \(s\ge cR^{1-\beta_+}\) and \(s=o(N)\) by \(\beta_-+\beta_+>1\). Thus \(Ns\) is at least an arbitrarily large fixed multiple of \(S_R\) by the choice of \(C_0\). All needed support bounds remain valid, since \(N=o(D)\). Apply (H6)–(H8), then add the error \(\|g\|_\infty\|w-w_0\|_2\) without any interpolation factor. This gives
\[
                   \operatorname{dist}(fv_i,E_D+\mathcal F_{2N})
                                          \le e^{-cS_R}          \tag{H10}
\]
in the exact case. For (H5), take \(C'\) with error below \(\exp[-C_1(N_R^2+N_R\Omega(N_R))]\) and use the primed span in (H10). Such an error pays for the interpolation factor in (H6) and the exponential coefficient cost in (H9) by choosing the fixed \(C_1\) large, because \(N_R^2/S_R\to\infty\). In particular no distortion of the one-center graph radius is introduced by the synthetic times.

Suppose now the supplementary space \(\mathcal F_{2N}\), or its primed version, has dimension below \(\ell/2\). The sum in (H10) is then finite dimensional. Project the \(\ell\) columns \(fv_i\) orthogonally onto that sum and pass to its quotient by \(E_D\). The kernel of this column map has dimension at least \(\ell/2\). Choose an orthonormal basis of the kernel in the coefficient space. For those \(\ell'\ge\ell/2\) combinations, the columns are approximated **in \(E_D\) alone** with operator error at most \(\sqrt\ell e^{-c S_R}\). There is no dependence on a conditioning constant of the sum of the two subspaces.

At a cubic bound the maximal number \(b\) of jointly independent translated rows of \(E_D\) satisfies \(b\binom{D+2}{2}\le |B_{2D}(o)|\), giving \(b=O(D)<\ell'\) for large \(R\). Apply [TE, (T6)](mixed_two_escape.md) or [MA, Section 4](lead_mixed.md) to these new \(E_D\) columns in the two actual clocks. There is a varying unit direction, with polynomial total variation off polynomially many exceptional energies, annihilating the energy-wise columns. Among the \(\lfloor N_{\rm win}^{1/16}\rfloor\) windows of MA, \(N_{\rm win}=\lceil e^{R^{1/3}}\rceil\), one avoids all exceptions and has direction oscillation at most \(e^{-2R^{1/4}}\). On that window the matrix \(Y\) of the corresponding smooth \(fv_i\) combinations satisfies
\[
          \sigma_{\min}(Y)\le
             e^{-2R^{1/4}}\sqrt{\ell'}\|Y\|
                          +O(\sqrt{\ell}\,e^{-c S_R}).
\]
As in (MA8) its smallest singular value is at least \(\frac12 e^{-R^{1/2}}\), and the ratio of its operator norm to that value is at most \(3e^{R^{1/4}}\). The displayed inequality is impossible. Thus the supplementary space has dimension at least \(\ell/2\). This proves (H4) by inclusion, and proves (H5) because the primed space has dimension at most \(2N\,\operatorname{rank}C'\).

Finally if \(\Omega(n)=O(n)\) and \(s_j(C)\le C'e^{-c'j^{2+\delta}}\), choose \(1/2<\beta_+<(2+\delta)/(4+\delta)\), also below \(2/3\), and a smaller \(\beta_->1/2\). The power \((1-\beta_+)(2+\delta)\) then strictly exceeds \(2\beta_+\), contradicting (H5). This completes the proof of HD. \(\square\)

## 4. Additional scope

The entire subspace in (H3) may be replaced, for each use of (H10), by the span of the actual discrepancy terms
\[
           U^*M_g B^l C A^{j+\xi(k-1-l)}w_0,
                \qquad N\le j,k<2N,\quad 0\le l<k .
\]
The proof of (H4) then forces at least \(c_0 R\log R\) dimensions in this particular finite family at the indicated scales. This is a restriction on the hidden motions even if their spectra contain unrelated continuous parts. An exact power relation on the recovered Hilbert space alone is automatic and is not sufficient for the exclusion, since the truncated vector \(w_0\) need not lie in that space. In particular the theorem does not rule out all cubic models or assume a common continuous Markov semigroup.

**Corollary HD-O.** One can measure a single bounded operator in place of the sequence of spaces in (H4). For any fixed \(0<\rho<1\), put
\[
   T_\rho:\ell^2(\mathbb N_0;L^2(\pi))\longrightarrow L^2(M),
     \qquad T_\rho(v)=\sum_{l\ge0}\rho^l U^*M_g B^l C v_l .
\]
It is bounded by Cauchy–Schwarz and contractivity. Under the cubic hypothesis of HD, for constant \(c_2,C_2>0\) and all sufficiently large successful \(R\),
\[
      s_{\lfloor c_2 R\log R\rfloor}(T_\rho)
               \ge \exp[-C_2(N_R^2+N_R\Omega(N_R))].             \tag{H13}
\]
Indeed after \(U^*M_g\), the error sum in (H8) applied to \(w_0\) lies in the image by \(T_\rho\) of a vector with entries \(\rho^{-l} A^{j+\xi(k-1-l)}w_0\) for \(0\le l<k\), zero otherwise. Its norm is \(O_\rho(\rho^{-2N}\sqrt{2N})\). Projecting off the range of any putative approximation of rank below \(\ell/2\) to \(T_\rho\) therefore gives the same small node errors required for (H10), with that range as supplementary space. The additional exponential in \(N\) is absorbed by increasing \(C_2\). The argument after (H10) gives the contradiction. Under \(\Omega(n)=O(n)\) this excludes \(s_j(T_\rho)\le C'e^{-c'j^{1+\delta}}\) for any fixed \(\delta>0\) by taking \(2\beta_+<1+\delta\), on the simultaneous residual set described above.

## 5. A uniform probability floor forces discrepancy on every sufficiently large ball

There is a different conclusion without the smooth tests or any volume exponent if positive transition probabilities admit a uniform floor. It concerns the operator \(C\) itself, even before the observed multiplication. This distinction matters because (H4) only counts directions seen by that multiplication.

**Theorem HD-F.** Let \(P_1,P_2\) be reversible Markov operators with common strictly positive law on a countable set. Assume every positive entry of both kernels is at least \(\epsilon>0\). For any fixed irrational \(\xi>0\), use \(A,B,C\) from (H2). Take the union support graph of the **squared** steps \(A,B\), and write \(\delta_y=\mathbf1_y/\sqrt{\pi_y}\). There exist an integer \(D\) and a number \(c_*>0\), depending only on \(\epsilon,\xi\), such that on every infinite connected component,
\[
             \max_{y\in B_D(x)}\|C\delta_y\|_2\ge c_*
                                    \qquad\text{for every } x . \tag{H11}
\]
In particular \(C\) is not compact on an infinite component. The conclusion holds on any finite component at sites of eccentricity at least \(D\), too.

**Proof.** Positive entries of \(A,B\) are at least \(\epsilon^2\). In the orthonormal site basis, the matrix entry of a reversible kernel across an edge is the geometric mean of the two transition probabilities, hence has the same lower bound. The graph has degree at most \(2\epsilon^{-2}\). Take a geodesic of length \(D\) from \(x\) to \(z\), and select a word \(W\) of length \(D\) in \(A,B\) in order along this path, with the first step on the right. Since all entries are nonnegative,
\[
                    \langle\delta_z,W\delta_x\rangle\ge\epsilon^{2D}.
\]
For any word \(V\) of length \(l\le D\), with \(j\) letters \(A\) and \(k\) letters \(B\), replace the \(B\)'s by \(A^\xi\) starting from the left. In each error term \(C\) acts on a vector obtained by a suffix of the original word, of norm at most one and supported in \(B_D(x)\). Thus with \(M_D=(1+2\epsilon^{-2})^D\), \(\eta_x=\max_{y\in B_D(x)}\|C\delta_y\|\), we obtain
\[
                \|(V-A^{j+\xi k})\delta_x\|
                                      \le D\sqrt{M_D}\,\eta_x . \tag{H12}
\]
Here the degree bound gives \(|B_D(x)|\le M_D\), and the estimate follows from Cauchy–Schwarz on the coefficients of the suffix vector.

Take \(N=\lfloor c_\xi D\rfloor\), with \(c_\xi>0\) fixed sufficiently small that \(4N<D\) and \(2(1+\xi)N\le\min(1,\xi)D/2\). For \(F(s)=\langle\delta_z,A^s\delta_x\rangle\), all the nodes \(\mathcal A_N\) of (H6) have \(|F(a)|\le D\sqrt{M_D}\eta_x\), since the corresponding original words have length less than \(D\). The argument of (H6) applies at the exponent \(s_W=j+\xi k\) for the long word, now to the right of every node. Indeed \(\min(1,\xi)D\le s_W\le\max(1,\xi)D\), so
\[
             \prod_{a\in\mathcal A_N}|b_a(s_W)|
                 \le \exp\left(-2\sum_{a\in\mathcal A_N}a/s_W\right)
                 \le e^{-c'_\xi D^2}
\]
for sufficiently large \(D\). The finite interpolation error in (H6) is unchanged. Combining this with (H12) for \(W\) gives
\[
       \epsilon^{2D}\le e^{-c'_\xi D^2}
                          + C_{\epsilon,\xi,D}\eta_x
\]
with finite \(C_{\epsilon,\xi,D}\) for each \(D\) by irrationality. Choose \(D\) once so the first term is at most \(\epsilon^{2D}/2\). This proves (H11). Disjoint balls in an infinite bounded-degree component now supply an orthonormal sequence whose images under \(C\) are bounded below in norm, which excludes compactness. \(\square\)

In the setting of HD, if all positive entries have a common floor, one may take the first step to be the gapped one and any independent second step. The first support graph is connected by simplicity of its stationary eigenvalue. The square has at most two connected components by parity of walks, each infinite on an infinite connected locally finite graph. In the bipartite case a finite side would force the other side to be finite by local finiteness. Cyclicity makes the atomic model infinite. Therefore (H11) applies everywhere for this choice of the two steps. This sitewise conclusion imposes no cubic bound. The significance of (H4) at cubic growth is that a large part of the hidden discrepancy must also survive passage through \(U^*M_g\).
