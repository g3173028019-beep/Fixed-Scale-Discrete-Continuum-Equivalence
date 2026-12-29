# Essential spectrum of the hidden two-clock discrepancy

There are two restrictions at opposite ends of the spectrum. A cubic comparison for the [TX source](focus_rank_lower_exact.md) must have a uniformly large discrepancy on linearly many disjoint shells at selected radii. It must also have arbitrarily many hidden directions on which both squared steps are small but do not jointly vanish. Thus the hidden discrepancy is noncompact and fails to be Fredholm even after removing the entire measured space and the common nullspace. The second assertion cannot be obtained just by adding states killed by every step.

## 1. Statement

Fix a finite rank-two list and the source in TX, with normalized first probe \(f\), and use the assumptions of [LP](focus_rank_lower.md). In particular the identified atomic eigenprobe \(g\) is bounded, and all positive mixed gaps are compared through five factors. Let \(\Pi=UU^*\) be the projection onto the propagated pairs. Suppose
\[
                     |B_R(o)|\le \Gamma(1+R)^3
                                                               \tag{ED1}
\]
at one center in the union graph. Write \(d(x)\) for distance to \(o\), \(\chi_R=\mathbf1_{\{d\le R\}}\), \(\mathcal H=(I-\Pi)L^2(\pi)\). Choose any two independent listed times \(t_1,t_2\), at least one of whose steps is gapped above off constants. Set
\[
 \xi=t_2/t_1,\quad A=P_1^2,\quad B=P_2^2,\quad
 C=B-A^\xi,\quad S=(A+B)/2,\quad
 \mathcal H_*=\mathcal H\ominus(\ker P_1\cap\ker P_2).
\]
The common kernel lies in \(\mathcal H\) by injectivity of smooth heat. These subspaces reduce \(S,C\), and \(C\) vanishes on both \(\Pi L^2(\pi)\) and the common kernel. There is no commutation assumption on \(A,B\). With complete cutoffs every independent listed pair qualifies.

**Theorem ED.** There are positive constants \(c,\eta\) and radii \(r\to\infty\) such that with \(J_r=\mathbf1_{\{r/4\le d\le r\}}\),
\[
                  s_{\lfloor c r\rfloor}(J_r C J_r)\ge\eta/2,
             \qquad \|C|_{\mathcal H_*}\|_{\rm ess}\ge\eta .       \tag{ED2}
\]
Here \(s_k\) are singular values in decreasing order. The constant \(\eta\) can be chosen from the source, list, \(\Gamma\), and an upper bound \(\rho<1\) for the lazy gapped norm off constants, independently of the atomic probabilities and the bound on \(g\). Section 2 gives a finite formula.

At the larger successful radii \(D\asymp K^6\) of LP and TX, there are fixed \(b,M,c_1>0\) such that
\[
       \dim\mathbf1_{[e^{-M\sqrt D},\, bD^{-2/3}]}
                          (S|_{\mathcal H_*})\ge c_1 D .          \tag{ED3}
\]
The dimension denotes the rank of the spectral projection. On its entire range,
\[
 \|P_i v\|\le \sqrt{2b}D^{-1/3}\|v\|\quad(i=1,2),\qquad
 \|Cv\|\le C_0 D^{-\min(1,2\xi)/3}\|v\| .                         \tag{ED4}
\]
Consequently
\[
             0\in\sigma_{\rm ess}(C|_{\mathcal H_*}),\qquad
       \sup\{|\tau|:\tau\in\sigma_{\rm ess}(C|_{\mathcal H_*})\}
                                                        \ge\eta . \tag{ED5}
\]
In particular the restricted essential spectrum cannot be a singleton. If \(C|_{\mathcal H_*}\) has finite-dimensional kernel, its range is not closed and there are nonzero spectral values tending to zero. Without this last hypothesis an infinite-dimensional kernel of the discrepancy itself remains possible.

## 2. A quantitative version of the stationary-tail argument

First work solely with the two reversible Markov steps and the graph, as in [HC](focus_review_smooth.md). It is enough for the graph to contain both step graphs, be connected and have finite balls. Assume that at some unbounded integers \(r\)
\[
              u_r:=\|\mathbf1_{\{d>r\}}\|_2\ge e^{-L r}           \tag{ED6}
\]
for a finite fixed \(L>0\). The next calculation proves (ED2) under (ED6), without a floor or the smooth hypotheses.

Choose \(a>8(L+1)\), \(0<\delta<1/2\) with \(a\delta<-\frac12\log\rho\), and a large fixed integer \(m\). Put \(h=\lfloor\delta m\rfloor\), \(N=\lfloor c_\xi h\rfloor\) with fixed \(c_\xi>0\) small enough that \(8N<h-1\) and \(2(1+\xi)N\le h\min(1,\xi)/4\). Write
\[
 \begin{split}
   \mathcal A&=\{j+\xi k:N\le j,k<2N\},\qquad T=\max(1,\xi),\\
   \sigma&=\exp\left(-\frac4{Tm}\sum_{v\in\mathcal A}v\right),\\
   H&=\sum_{v\in\mathcal A}\prod_{w\in\mathcal A\setminus\{v\}}
                                      \frac{v+w}{|v-w|}.
 \end{split}
\]
The finite constant \(H\) uses only irrationality. As \(\sigma\le e^{-c_{\xi,\delta}m^2}\), we may fix \(m\) sufficiently large that \(h,N\ge1\) and
\[
        2\rho^m e^{ah}+4\sigma e^{am}<1 .
          \qquad \text{Set}\qquad
                 \eta=\frac{\sigma}{m+4NH}.                     \tag{ED7}
\]

Call an integer \(R\) good if
\[
               \|C\mathbf1_{\{R-3m<d\le R+m\}}\|\le\eta .
\]
For a good \(R\) let \(J=\mathbf1_{\{R-m<d\le R-h\}}\). The operator-valued function
\[
                     F(z)=\chi_{R-1}^\perp A^z J
\]
is a holomorphic contraction on the right half-plane. At \(v=j+\xi k\in\mathcal A\) the word \(B^k A^j\) vanishes between these cutoffs by propagation. In replacing the \(B\)'s by \(A^\xi\) from the left, the suffix to the right of each occurrence of \(C\) still has propagation at most \(8N\). It maps \(J\) into the good shell, whence \(\|F(v)\|\le 2N\eta\).

Let \(P\) be the gapped member of the pair. For \(h<l\le m\), take \(s=\lfloor l/2\rfloor\) for \(P=P_1\) and \(s=\xi\lfloor l/2\rfloor\) for \(P=P_2\). Then \(s\) is larger than every node and \(s\le Tm/2\). The finite Blaschke product at \(s\) has modulus at most
\[
                  \prod_{v\in\mathcal A}e^{-2v/s}\le\sigma .
\]
The cardinal interpolant in [HD, (H6)](focus_rank_smooth_defect.md) has norm at most \(2NH\eta\) in the half-plane. Subtract it, divide out the zeros, and restore the interpolant to obtain \(\|F(s)\|\le\sigma+4NH\eta\). For the second step the extra replacement of \(B^{\lfloor l/2\rfloor}\) costs at most \(m\eta\), since its original suffix still stays inside the good shell. A possible final odd step costs one unit of propagation already included in \(\chi_{R-1}^\perp\). The terms \(l\le h\) cannot cross. Hence
\[
          \max_{0\le l\le m}\|\chi_R^\perp P^l J\|\le2\sigma .
\]
The lazy kernel \(Q=(I+P)/2\) satisfies the same estimate at power \(m\). In \(\chi_R^\perp Q^m\mathbf1\) the part from \(d\le R-m\) is zero. The part from \(J\) costs \(2\sigma u_{R-m}\). The exterior part costs at most \(u_{R-h}^2 u_R+\rho^m u_{R-h}\) after splitting off constants. For large enough \(R\), \(u_{R-h}^2\le1/2\), so at every good such \(R\)
\[
                   u_R\le2\rho^m u_{R-h}+4\sigma u_{R-m}.
\]
At all other radii use \(u_R\le u_{R-1}\).

Let \(G(R)\) count good radii through \(R\), starting above the finite threshold for the last inequality. Induction gives \(u_R\le e^{-aG(R)}\). Indeed \(G(R)-G(R-k)\le k\) and (ED7) handles the good case. At a bad radius the count is unchanged. By (ED6), \(G(r)\le Lr/a\) on the stated sequence. In particular at least \(c' r\) radii between \(r/3\) and \(5r/6\) are bad. This is the additional information obtained by allowing bad annuli in HC.

Approximate \(x^\xi\) uniformly on \([0,1]\) by a real polynomial \(p\) to error \(\eta/4\). Then \(C'=B-p(A)\) has fixed finite propagation \(p_0\) and \(\|C-C'\|\le\eta/4\). Select at least \(cr\) of those bad radii separated by more than \(4m+2p_0\), with \(c>0\) fixed. Each corresponding shell supports a unit vector \(v_i\) with \(\|Cv_i\|>\eta\). The \(v_i\)'s are orthonormal and the vectors \(C'v_i\) have disjoint supports, all inside the annulus defining \(J_r\) for large \(r\). Thus on their span \(J_r C' J_r\) is bounded below by \(3\eta/4\), and \(J_r C J_r\) by \(\eta/2\). Taking one such vector at each of a disjoint subsequence of annuli gives an orthonormal sequence on which \(C\) has norm at least \(\eta\). Compacts vanish on it in norm. Since \(C\) is zero on \(\mathcal H_*^\perp\), this proves (ED2).

## 3. Why a cubic comparison supplies (ED6)

Use \(R=K^4\) at the exact TX scales. For clarity, its initially selected independent clock pair need not be the one in the definition of \(C\). Group the \(O(K^6)\) raw smooth triple columns by the \(O(K^2)\) outer times. The inner columns \(K_s f^2\) number \(O(K^4)\). Their map must have at least \(c_2 K^4\) singular values above \(e^{-C_2 R}\). Otherwise truncating that map below this threshold and applying each \(K_u M_f\) would approximate the raw triple matrix by one of rank \(O(c_2K^6)\) with error \(O(K)e^{-C_2R}\). This contradicts (TR1) after its coefficient map, for sufficiently small fixed \(c_2\) and sufficiently large \(C_2\). Repeated raw columns can be represented by a common rectangular array before restricting the column set.

Restrict these good input directions to mean-zero outputs and invert there to obtain \(\ell\ge c_3 R\) orthonormal vectors \(v_i\) in the span of the inner columns at coefficient cost \(e^{O(R)}\). Their tails above \(B_R\in(R^2,2R^2)\) are \(O(e^{O(R)-cK^2R^2})\) since the inner times are \(\gtrsim K^2\). The lifted columns \(M_g Uv_i\) have sup norm at most \(e^{C_3 R}\) for sufficiently large scales. This uses the bounded \(g\), the Markov property for the actual mixed square words, and the square root of the number of coefficients. The fixed probe bound can be absorbed by increasing \(C_3\) by one, independently of its size, for all sufficiently large scales.

Choose \(\alpha>0\) small in terms of \(\Gamma,c_3\) and put \(r=\lfloor\alpha R\rfloor\). Then
\[
                |B_{2r}(o)|<\ell\binom{r+2}{2}
\]
for large scales. If \(u_r<e^{-(C_3+1)R}\), every \(M_f v_i=U^*M_g Uv_i\) is approximated by \(U^*\chi_r M_g Uv_i\) to error at most \(e^{-R}\). The translated dependence argument of [LP, (LP4)](focus_rank_lower.md) applies to these orthonormal inputs because of the mean-zero condition, the stated high tail and (MA3). It gives the opposite inequality. Thus (ED6) holds with \(L=2(C_3+1)/\alpha\). This is also the quantitative tail consequence of the proof of [HC4](focus_review_smooth.md) for TX.

## 4. A necessary shrinking band of positive hidden spectrum

Write \(E_{\mathcal H}\) for the spectral measure of \(S|_{\mathcal H}\), viewed as zero on the measured space. The positive operator \(S\) has propagation at most two and acts on \(\Pi L^2\) as the multiplier
\[
             r(\lambda)=\tfrac12(e^{-2t_1\lambda}+e^{-2t_2\lambda}).
\]
The letter \(r\) here denotes a function only in this section. We exhibit a polynomial \(p_D\) for which \(p_D(S)\) cannot physically cross a long gap, whereas its measured part has large transfer. Its hidden part must cancel that transfer. The polynomial includes a growing power so that even an infinite common kernel cannot help.

Let \(D=\lfloor a_0 K^6\rfloor\), with \(a_0>0\) sufficiently small as in (LP5), and put \(j=\lceil D^{1/6}\rceil,\ n=\lfloor D/4\rfloor\). For fixed \(b>0\) and large \(D\) write \(u=bD^{-2/3}<1/2\). With the Chebyshev polynomial \(T_n\) define
\[
     q_D(x)=
       \frac{T_n((1+u-2x)/(1-u))}
            {T_n((1+u)/(1-u))},
       \qquad p_D(x)=x^j q_D(x).
\]
We have \(|q_D|\le1\) on \([0,1]\) and
\[
 \sup_{x\in[u,1]}|q_D(x)|
             \le 2 e^{-2n\sqrt u},\qquad
           q_D(x)\ge \tfrac12\quad(0\le x\le D^{-3})
                                                               \tag{ED8}
\]
for sufficiently large \(D\). The first estimate follows from \(\operatorname{arcosh}((1+u)/(1-u))=2\operatorname{artanh}\sqrt u\). For the second estimate the derivative of \(\log T_n(y)\) for \(y>1\) has modulus at most \(n/\sqrt{y^2-1}\) by the hyperbolic formula. The logarithmic change from \(x=0\) to \(x\le D^{-3}\) is \(O(nD^{-3}/\sqrt u)=o(1)\).

We give the measured lower estimate explicitly to keep its exponent independent of the later choices \(b,M\). Use the raw lifts \(\mathscr W\) and coefficient map \(T\) of LP at the successful TX scales, set \(V=\mathscr V T\), and put \(R=K^4\). As in [RP](focus_review_projection.md), for \(X=A_0 K^3\) and \(L_0=\lceil A_1 R\rceil\) with sufficiently large fixed \(A_0,A_1\),
\[
   Y=\chi_{L_0}\mathscr W T,\quad Z=U^*Y,\quad
   \|Y\|\le e^{C_4 R},\quad \|Z-V\|\le e^{-3R},\quad
             \|\mathbf1_{(X,\infty)}(L)V\|\le e^{-3R}.
\]
Here \(V\) is an isometry of rank \(\gtrsim K^6\). The high cutoff estimate uses outer times \(\gtrsim K\), and the spatial estimate uses the stationary gap and bounded raw lifts. Restrict the input domain so \(Z\) is orthogonal to all modes of energy \(\le A_2\log D\) for a fixed sufficiently large \(A_2\). Weyl counting costs only \(O((\log D)^2)\) directions. Thus all occupied measured multipliers have \(r(\lambda)\le D^{-3}\). The restricted \(Z\) has minimum singular value at least \(1/2\) after cutting to \(\lambda\le X\).

Set \(Z'=p_D(r(L))Z\). On its low-energy part the multiplier has magnitude at least \(\tfrac12 e^{-2j\max(t_1,t_2)X}\) by (ED8). Consequently the normalization \(G=(Z'^*Z')^{-1/2}\) satisfies \(\|G\|\le e^{C_5 R}\), since \(jX=O(R)\). The isometry \(V'=Z'G\) has mean-zero range and
\[
       \|\mathbf1_{[B_R,\infty)}(L)V'\|
                \le 2 e^{C_5 R-2j\min(t_1,t_2) B_R}.
\]
Thus (LP4)–(LP6) apply to this isometry using (MA3). The cubic upper bound and small \(a_0\) leave at least \(h=\lfloor c_4D\rfloor\) good directions for some \(c_4>0\). In particular
\[
 \begin{split}
   \|g\|_\infty^{-1}e^{-2\sqrt R}
       &\le s_h(\chi_D^\perp U V') \\
       &\le s_h(\chi_D^\perp\Pi p_D(S)\chi_{L_0})\ \|Y\|\,\|G\| .
 \end{split}
\]
It follows that
\[
       s_h(\chi_D^\perp\Pi p_D(S)\chi_{L_0})
                                   \ge e^{-C_6D^{2/3}} .         \tag{ED9}
\]
All constants in this lower bound can be fixed before \(b,M\). The scale threshold may depend on \(b\).

Since \(2(n+j)+L_0<D\), one has \(\chi_D^\perp p_D(S)\chi_{L_0}=0\). The same block with \(I-\Pi\) inserted therefore has the singular values in (ED9). On hidden spectral values \(x<e^{-M\sqrt D}\) we have \(|p_D(x)|\le e^{-M D^{2/3}}\), and for \(x>u\) use (ED8). Fix \(M>C_6+1\) and then \(b\) so large that \(2n\sqrt u>(C_6+1)D^{2/3}\) eventually. For \(I_D=[e^{-M\sqrt D},bD^{-2/3}]\) this proves
\[
      s_h\big(\chi_D^\perp E_{\mathcal H}(I_D)
                              p_D(S)\chi_{L_0}\big)
                              \ge \tfrac12 e^{-C_6D^{2/3}} .      \tag{ED10}
\]
In particular the required rank in that interval is witnessed by a transfer between actual separated balls. The interval omits zero, so it lies on \(\mathcal H_*\), proving (ED3).

For \(v\) in this band, \(\|P_i v\|^2\le2\langle v,Sv\rangle\le2u\|v\|^2\). Hence \(\|Bv\|\le\sqrt{2u}\|v\|\). For a unit \(v\) the scalar spectral measure of \(A\) gives
\[
       \|A^\xi v\|^2=\langle v,A^{2\xi}v\rangle
                             \le (2u)^{\min(1,2\xi)}
\]
by concavity for \(2\xi<1\) and \(x^{2\xi}\le x\) otherwise. This proves (ED4). Along a subsequence the positive intervals \(I_D\) are disjoint and tend to zero. Unit vectors selected in them are orthonormal and have discrepancy norms tending to zero, proving the first assertion in (ED5) by the singular Weyl criterion. The second follows from self-adjointness and (ED2). This completes ED.

The conclusions in (ED2) and (ED10) use different spatial scales and different operators. They do not force either sign of the discrepancy or noncompactness of its image under an observed multiplication. They leave open a cubic model with both the required large and small hidden directions.
