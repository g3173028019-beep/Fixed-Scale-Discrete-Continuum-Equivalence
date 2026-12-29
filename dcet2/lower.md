# Compact measured vectors and exact long-range rank through five observations

Fix a finite list of positive times of rational rank two. Take the smooth four-torus source of [TX](../equivalence_20261227b/focus_rank_lower_exact.md) for this list, with the first normalized positive eigenfunction \(f\) and its cyclic square. A common reversible comparison through five at all positive mixed gaps uses a bounded identified eigenprobe \(g\), positive stationary masses and an upper gap off constants at one listed step. Complete cutoffs suffice. Write \(K_t=e^{-tL}\), \(P_t\) for the listed steps, \(U\) for the measured pair isometry on the full smooth space and \(\Pi=UU^*\). The balls \(B_D\) are in the union support graph from a fixed site, and \(\chi_D\) denotes restriction by its indicator. We use the same notation for an operator followed by inclusion by zero.

**Theorem L1.** There are \(c,C,\eta>0\) and arbitrarily large integer radii \(R\) for which
\[
\begin{split}
 m_R&\ge cR^3,\qquad m_R\le CR^3,\\
 \operatorname{rank}\big((1-\chi_D)\Pi\chi_R\big)
   &\ge m_R-C\,\frac{R^2}{D^4}|B_{3D+1}|
       \qquad (R\le D\le \exp(\eta R^{1/3})).
\end{split}                                                     \tag{L1}
\]
The same \(m_R\)-dimensional input subspace, supported in \(B_R\), works throughout this range. The balls in use may be assumed finite. No commutation or positivity of the hidden restrictions is required.

* With \(|B_D|=O(D^4)\) the lost rank is \(O(R^2)\) at most. Thus every separated comparison in **three or four** Euclidean dimensions must transfer order \(R^3\) independent directions beyond \(\exp(\eta R^{1/3})\). This includes the actual four-coordinate comparisons of [MD](../equivalence_20261227b/mixed_device.md).
* With \(|B_D|=O(D^3)\), the restriction to this input subspace is injective even at the largest tested \(D\), by integrality. The conclusion then holds at all smaller radii. Conversely, losing a fixed positive fraction of the \(m_R\) directions at a tested \(D\) forces at least \(c'R D^4\) sites at radius \(3D+1\). In particular a subcubic transfer rank at a fixed multiple of \(R\) forces growth at least of order \(R^5\) there along the sequence.
* The estimate counts nonzero singular values only. They may be very small. The lower bounds on singular-value magnitudes in [LP](../equivalence_20261227b/focus_rank_lower.md) and TX apply to fewer directions over shorter distances.

**Theorem L2.** In any cubic comparison of this source, at every center with cubic growth, all smooth vectors \(v\) with \(Uv\) supported in \(B_D\) together involve at most \(C(1+D)\) different spectral lines. Hence the smooth vectors whose images are finitely supported form exactly the algebraic span of the eigenvectors with finitely supported images. A single finitely supported image with infinitely many energies would force at least quartic volume at all sufficiently large radii. More generally, in the abstract setting of Section 2, the threshold for this last obstruction is twice the rational time rank.

**Theorem L3.** A separate restriction uses label differences. For every listed step \(P_t\), at the successful \(R\) of L1,
\[
\operatorname{rank}\big((1-\chi_D)[M_g,\Pi]P_t\chi_R\big)
       \ge m_R-1-\frac{|B_{2D}|}{\binom{D+2}{2}}
                         \qquad(D\ge R+1).                       \tag{L2}
\]
Thus in a cubic comparison the projection must also exchange order \(R^3\) independent directions **between unequal label values** from radius \(R+1\) to beyond \(c_0 R^3\) for small fixed \(c_0>0\). For quartic volume, \(c_0R^{3/2}\) works. Here the matrix of the commutator in counting coordinates has entries \((g(x)-g(y))\Pi_{xy}\). If the label has a fixed finite image, one ordered pair of distinct label values carries that order of rank on a subsequence.

## 1. A smooth heat-range test

Put \(\mathcal A=\bigcup_{t>0}\operatorname{ran}K_t\), a linear space. On the source of TX,
\[
                  h\in\mathcal A,\quad f h\in\mathcal A
                         \quad\Longrightarrow\quad h\in\mathbb R1 .
                                                                    \tag{L3}
\]
Indeed the output tests [(MA3)](../equivalence_20261227b/lead_mixed.md) hold for arbitrarily large integers \(S\) on this very source. They provide a cut \(b_S\in(S^2,2S^2)\), \(N=\lceil e^{S^{1/3}}\rceil\), and \(\lfloor N^{1/16}\rfloor\) disjoint windows in \((N^2/2,5N^2)\). On every window \(I\) the map
\[
        \mathbf1_I(L) M_f\big|_{\operatorname{ran}\mathbf1_{(0,b_S)}(L)}
\]
has least singular value greater than \(e^{-\sqrt S}\) and condition number less than \(e^{S^{1/4}}\). Subtract the mean of \(h\), which does not affect the test because \(f\) itself is an eigenvector. If \(h=K_t v\ne0\) now has mean zero, its tail at the cut is at most \(e^{-t S^2}\|v\|\). Thus on each window the product \(fh\) has norm at least \(\tfrac12 e^{-\sqrt S}\|h\|\) at large successful \(S\). A representation \(fh=K_s w\) with \(s>0\) gives an upper bound \(e^{-sN^2/2}\|w\|\), a contradiction. Complex coefficients work by complexification.

From four and five observations [FM](../equivalence_20261227b/five_mixed_lower.md) gives
\[
 P_t U=UK_t,\qquad U^*M_g U=M_f,\qquad
       U K_s f^2=P_{\alpha}g^2                                 \tag{L4}
\]
for every listed \(t\) and nonempty mixed word \(\alpha\) of total time \(s\). Use only these identities. In particular no equality \(M_gU=UM_f\) is assumed.

## 2. A support inequality at any rational rank

This section works for any finite positive time list of rational rank \(r\), any Hilbert space with nonnegative discrete generator, distinguished unit at energy zero, and bounded measured multiplier satisfying (L3) and (L4). Use one choice of \(r\) rationally independent listed times and define
\[
  J_r(k)=\binom{k+r}{r},\qquad X^\alpha=K_{\sum_i\alpha_i t_i}.
\]
The zero multi-index means the identity. Put \(E(B)=U^*\ell^2(B)\), using the stationary norm, and \(V(B)=\{v: Uv\text{ is supported in }B\}\). Write \(B^{+k}\) for the \(k\)-neighborhood. By self-adjointness of each step and (L4), both spaces propagate to the corresponding space at \(B^{+k}\) under \(X^\alpha\), \(|\alpha|\le k\), and \(M_f V(B)\subset E(B)\).

For any linearly independent mean-zero \(h_1,\ldots,h_q\in\mathcal A\), all the vectors
\[
                    X^\alpha M_f h_j
                 \qquad (|\alpha|\le k,\ 1\le j\le q)             \tag{L5}
\]
are independent. In a putative relation group by time. Divide out the smallest time by injectivity of its heat. The first term is \(M_f h\) for a nonzero mean-zero heat vector \(h\). Every later term lies in \(\mathcal A\), and the empty sum is also there. This contradicts (L3). The division takes place only in the equality after a common factor has been extracted.

Consequently for every \(k\ge0\)
\[
\begin{split}
 J_r(k)\dim\{h\in\mathcal A\cap1^\perp:M_f h\in E(B)\}
                                      &\le \dim E(B^{+k}),\\
 J_r(k)(\dim V(B)-1)                 &\le \dim E(B^{+(k+1)}).
\end{split}                                                      \tag{L6}
\]
For the second inequality impose mean zero and apply a single listed heat before multiplication. The relevant vector belongs to \(V(B^{+1})\) by the first identity in (L4). Both bounds allow arbitrary choices of hidden components in the projected representatives.

Suppose \(|B_D|\le C(1+D)^n\) with \(n<2r\). For \(v\in V(B_D)\) having \(m\) distinct energy components, possibly infinitely many, the vectors \(X^\alpha v\) with \(|\alpha|\le D\) span a subspace of dimension \(\min\{m,J_r(D)\}\) in \(V(B_{2D})\). This follows because a nontrivial combination of \(j\) exponentials with distinct real rates has at most \(j-1\) distinct real zeros, by factoring out the first exponential, differentiating and using Rolle's theorem. Equation (L6) with \(k=D\) gives
\[
              \min\{m,J_r(D)\}\le 1+\frac{|B_{3D+1}|}{J_r(D)}.
                                                                    \tag{L7}
\]
The right side is \(o(J_r(D))\) as \(D\to\infty\). Thus all these vectors have at most \(O(1+D^{n-r})\) distinct energies. The union of their supports obeys the same bound, since a generic combination of a finite basis realizes its finite union of supports. For small radii use inclusion in one sufficiently large ball. The same conclusions hold for every fixed center in a connected graph by changing the growth constant.

For a given finitely supported image, the finitely many energy components are obtained by ordinary polynomial interpolation in one fixed heat, so each also has finitely supported image. For simple spectrum these components are individual lines. Conversely finite sums preserve finite support. If even one such image has infinitely many energies, using (L7) for all larger \(D\) forces \(|B_{3D+1}|\ge (J_r(D)-1)J_r(D)\). This proves L2 and its generalization. At fixed nonzero spacing a uniform jump cap transfers the latter exponent to a Euclidean dimension bound by packing.

## 3. Many local columns whose heat translates remain independent

We now return to TX. At its common successful \(S=K^4\), there are \(q\asymp S\) orthonormal mean-zero vectors
\[
             v_j=\sum_s d_{js}K_s f^2,\qquad
                  \sum_s |d_{js}|\le e^{C_1 S},\qquad
                  s\asymp\sqrt S .                             \tag{L8}
\]
All the \(s\) are actual positive mixed sums. For detail, use the isometry of [(TR1)](../equivalence_20261227b/focus_rank_lower_fourier.md) with the improved cost of TX. It has at least \(cS^{3/2}\) columns at coefficient norm \(e^{C S}\), constructed from \(K_u M_f K_s f^2\) with \(O(S^{1/2})\) distinct outer times and \(O(S)\) inner times. If the inner map \((K_s f^2)_s\) had fewer than \(c'S\) singular values above \(e^{-C' S}\), truncate it at that rank in each outer block. The new combined map has rank at most \(O(c'S^{3/2})\), and operator error after the isometry's coefficient matrix at most \(O(S^{1/4})\|f\|_\infty e^{(C-C')S}\). For \(c'\) small and \(C'\) large this cannot approximate an isometry to error less than one. Invert on a good subspace, impose mean zero at cost one dimension, and absorb the square root of the column count into the exponential cost. This gives (L8).

Choose \(R=\lceil A S\rceil\) with \(A\ge4\) sufficiently large for the fixed comparison. Write \(\chi^0=\chi_{\lfloor R/2\rfloor}\). Let
\[
              b_j=\chi^0 M_g Uv_j,\qquad y_j=U^* b_j .
\]
Then \(\|y_j-fv_j\|\le e^{-2S}\) at all large successful scales. Indeed (L8) and (L4) bound the lifted functions by \(e^{C_1 S}\|g\|_\infty^2\). For a gapped step the lazy operator has norm \(\delta<1\) on the mean-zero part. Apply its \(k\)-th power to \(\mathbf1_o/\pi_o\) at the chosen center \(o\). The image vanishes off \(B_k\) and has distance at most \(\delta^k/\sqrt{\pi_o}\) from 1, giving the required exponential mass tail. Also \(\|\mathbf1_{[b_S,\infty)}(L)v_j\|\le C e^{C_1 S-c S^{5/2}}\). Thus on every output window the column map
\[
             Y_I=(\mathbf1_I(L)y_j)_{1\le j\le q}
\]
has least singular value at least \(\tfrac12e^{-\sqrt S}\) and condition number at most \(4e^{S^{1/4}}\). To see the relative estimate, the cut vectors differ from an isometry by an operator of norm \(O(\sqrt q e^{C_1S-c S^{5/2}})\), and the remaining operator error is \(O(\sqrt q e^{-2S})\). Both errors are negligible relative to the stated least singular scale.

**Claim.** For a sufficiently small fixed \(\eta>0\), the family
\[
               X^\alpha y_j,\qquad |\alpha|\le 3\exp(\eta R^{1/3}),
                                 \quad 1\le j\le q               \tag{L9}
\]
is linearly independent at every sufficiently large successful \(S\).

Indeed a relation gives a nonzero vector of exponential polynomials \(p(\lambda)\) of two-variable degree at most \(H=\lfloor3\exp(\eta R^{1/3})\rfloor\), evaluated at \(e^{-t_1\lambda},e^{-t_2\lambda}\) for the two independent times. Distinct pairs give distinct rates. There are at most \(J_2(H)-1\) common real zeros. Outside these zeros put \(u=p/\|p\|\). The total variation on the complementary intervals is \(O(q(1+H)^2)\). For each coordinate, the numerator of its derivative, up to a nonvanishing scalar, is
\[
            p_j'\sum_l p_l^2-p_j\sum_l p_l p_l'.
\]
It has at most \(J_2(3H)\) rates, since differentiation leaves the exponents unchanged. If it vanishes identically the coordinate is constant on each interval. Otherwise Rolle's bound and the common zeros give \(O((1+H)^2)\) monotonicity pieces with variation at most two each. Summing over coordinates gives the estimate. It suffices to test real coefficients since all columns are real.

Choose \(\eta\) so that \(2\eta(A+1)^{1/3}<1/16\). Then the number of windows dominates \(q(1+H)^2 e^{2S^{1/4}}\). Some entire window avoids the zeros and has variation at most \(e^{-2S^{1/4}}\). At each spectral level in this window, the relation says \(\sum_j u_j(\lambda)\mathbf1_{\{\lambda\}}(L)y_j=0\). Subtract these equalities from a combination at one fixed unit direction \(u_0\) on the window, and use orthogonality across levels. This gives
\[
          \sigma_{\min}(Y_I)\le\|Y_I u_0\|
                 \le e^{-2S^{1/4}}\sqrt q\,\|Y_I\| ,
\]
contradicting the relative bound. This proves (L9). Very large coefficients of a putative relation cause no loss.

## 4. Amplifying the rank of a confined subspace

Let \(k=\lfloor R/2\rfloor\). Use the physical columns \(P_1^{\alpha_1}P_2^{\alpha_2} b_j\) for \(|\alpha|\le k\), with \(P_1,P_2\) denoting the chosen steps. These columns are supported in \(B_R\). Their \(U^*\)-images are the corresponding family in (L9), so their span \(F_R\) has dimension \(m_R=q J_2(k)\asymp R^3\), and \(U^*\) is injective on it.

For \(R\le D\le\exp(\eta R^{1/3})\) let \(W\) be the \(U^*\)-image of the kernel on \(F_R\) of \((1-\chi_D)\Pi\), with \(h=\dim W\). Thus \(W\subset V(B_D)\). Each element has a unique representation as a polynomial vector of degree through \(k\) applied to the \(y_j\)'s. Translate \(W\) by all \(X^{(k+1)\beta}\) with \(|\beta|\le\lfloor D/(k+1)\rfloor\). The resulting subspaces are in direct sum. Indeed their multi-index boxes \((k+1)\beta+[0,k]^2\) are disjoint, and every occurring degree is at most \(D+k\), within (L9). All translates belong to \(V(B_{2D})\). Consequently
\[
          h J_2(\lfloor D/(k+1)\rfloor)
                 \le \dim V(B_{2D})
                 \le 1+\frac{|B_{3D+1}|}{J_2(D)}                 \tag{L10}
\]
by (L6). The first factor on the left is \(\gtrsim(D/R)^2\), apart from \(h\). Also \(|B_{3D+1}|\ge J_2(D)\), using the physical translates of even one \(b_j\) in (L9). Solving for \(h\) yields (L1), including the assertion on the same input subspace. The estimate for the largest \(D\) uses \(\lfloor\exp(\eta R^{1/3})\rfloor\) if necessary.

## 5. The commutator and label changes

Put \(C_g=[M_g,\Pi]=M_g\Pi-\Pi M_g\). If \(w\in F_R\) is such that \(C_gP_t w\) is supported in \(B_D\) with \(D\ge R+1\), then
\[
          M_f K_t U^*w=U^* C_g P_t w+U^* M_gP_t w\in E(B_D).
\]
On this kernel the map \(w\mapsto K_tU^*w\) is injective into \(\mathcal A\). Mean zero costs at most one dimension. Apply the first bound of (L6) with \(k=D\) to get (L2). Since \(P_t\chi_R\) has image supported in \(B_{R+1}\), the same lower rank holds for \((1-\chi_D)C_g\chi_{R+1}\). For a finite image of \(g\), partition this rectangle by ordered label pairs. Equal-label blocks vanish. The sum of ranks of the remaining blocks bounds the full rank from above, proving the assertion by finite pigeonholing.

This proof uses only the forced compression and the locality of two actual steps. It allows arbitrarily many unmeasured modes, small transition entries and unlimited algebraic complexity of the rows. The unrestricted worst-case minimum through five at time rank two is still between three and four on this evidence. To obtain four from this argument alone one would have to exclude the possibility of full exact rank carried by extremely small tails.
