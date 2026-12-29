# Independent review of the shared path on the product of two surfaces

**Verdict.** [Theorem NM](next_metric.md) passes. I found no gap in the path normalization, moving tensor rows, fifth compression or mixed products. The separate finite-rank property in each factor is essential to the proof.

## 1. Product structure and moving rows

The first product cluster ends below \(2.1(1+1.01)<5\), while a higher single-factor level costs at least \(0.99\cdot5.6>5\). Every tensor of two local pair products is the product of two observed tensors. The simple active sums therefore recover the entire product of the factor pair spaces. Coincidences with inactive levels cannot change these projections. Even-even occupies the quotient product of Weyl coefficient one quarter of the ambient value. The remaining strips have count \(O(E)\). The two observed triples already give the embedding.

The compressed odd letter sends the odd triple into the fixed even products \(h_{pq}\) and acts on even inputs by the adjoint of that map. This proves (NM6), including the unit. On an active low tensor every component going outside the low rectangle contains a high tail of one of these fixed products, with all remaining factors uniformly bounded. An identity factor keeps its input index. Thus (NM9) follows once the product coordinates have the stated finite initial supports.

The quotient argument of [FMU §5](five_mixed_upper.md) applies in each factor because a nonzero polynomial can kill only finitely many levels of finite multiplicity. The lifts and polynomial representation degrees are fixed before the cutoff. Independence modulo finite support gives independence of the ordered list, and the coordinate vectors give density. The swaps fix every marked item permanently once it joins the isolated prefix. Under the heat, an ordinary item advances one power, hence at most \(b+1\) positions. The symmetric matrices thus have the required bandwidth. Taking tensor products gives bounded displacement in each coordinate, even when both factors change together.

## 2. Exactly equal terminal coefficients

Write \(\tau_*=\min(\tau_1,\tau_2)\) and \(\lambda=\lambda_{ij}\). Since \(\lambda\ge R-1\) and \(\lambda\ge c(R+i+j)\),
\[
 \vartheta=e^{-\tau_2\lambda+\tau_* R/4}
           \le e^{\tau_*/4}e^{-3\tau_*\lambda/4}.
\]
First fix \(C_0\) for isolation, then \(4\zeta C_0<3\tau_*c/8\), and finally \(\epsilon_0\) for the alphabet slack. This proves (NM8) after absorbing \(l\epsilon_0^{-4}\).

Computing through \(l-1\) uses only the current equations at \(0,\ldots,l-2\). The total drop is \(O(l\vartheta p_l^{-2})\). Consequently
\[
 r_*=\frac{p_l^2}{1-e^{-2\zeta}}+\sum_{u<l}p_u^2(1-y_u^2)
      =\frac{p_l^2}{1-e^{-2\zeta}}+o(p_l^2)
\]
uniformly. The unique positive root is
\[
 p'_l=\frac{\sqrt{r_*}+\sqrt{r_*+4y_{l-1}b_*}}{2y_{l-1}} .
\]
Thus \(p_l\le p'_l\le C p_l\), and \(p'_l y_l=\sqrt{r_*}\) exactly. The last two equations are
\[
 (p'_l)^2(y_{l-1}-y_l)=b_*,\qquad
 (1+d_I)p'_ly_l-p'_ly_{l-1}=\vartheta p'_ly_l .
\]
The proposed \(d_I=\vartheta+b_*/((p'_l)^2 y_l)\) is in \([0,1]\) for large \(R\), since \(y_l=1-o(1)\). The ratio \(b_l\) is bounded, the scaled positive form has norm \(O(\eta)\), and the squared norm of the path is exactly \(S\). Its depth-zero coefficient is \(F=S^{-1/2}\) independently of both indices.

The column \(I\) is isolated at both \(l_I-1\) and \(l_I\). Its exceptional last edge and the two affected diagonal entries remain local. When a slice drops columns, their coordinate slots are already fixed. The row changes therefore restrict to unitaries on the surviving sets. The first motion on such a set is a principal restriction of the banded tensor heat. Before the layer changes it is scalar on each entire second-motion path. Simultaneous unitary conjugation proves commutation on the full high slot space.

## 3. Localization, the fifth insertion and products

For \(v<l_I\) the scalar profile error is at most \(C l_I\vartheta p_{l_I}^{-2}\). At the last depth it is at most \(C p_{l_I}\). Both are \(O(e^{-c'(i+j)})\). Each surviving contributing index satisfies \(\max(u_1,u_2,v)\le C(i+j+1)\). The unit row bound therefore gives the stated slot error. For the leading term, removed columns vanish on surviving rows. The initial support of \(O_0 z\) expands by at most \(v\) per coordinate, and \(p_v\) absorbs this cost after grouping. The cell loss \(O(L_R^{3/2})\) is polynomial and (NM9) gives (FE14).

Both row and column support of \(O_{a,0}T_{a,p}O_{a,0}^*\) lie in the first \(n_a+C\) positions. In a strip term the other coordinate remains fixed, even arbitrarily far from the root. Product terms change only the two initial prefixes. Removing the low rectangle creates no edge because its projection commutes with \(O_0\). Each block fits inside one cell and the terminal compression is
\[
       (FO_0)^*(S O_0 A_H^b O_0^*)(FO_0)=A_H^b .
\]
This uses the same \(F\) at both indices, including entries between different energies. Compressing the simultaneous positive effects separately to terminal cells is legitimate because the **tuple** preserves those cells. The individual effects can have off-cell entries. Choose \(\delta_0\) with \((1+\delta_0)(1+\delta/4)\le1+2\delta\). This gives the [RD §6](focus_rank_dilation.md) representation with the zero tuple on other slots.

All omitted ambient modes have energy at least \(R-1\), so the absolute heat tail bounds the low rectangular error. The high contribution is exponentially small times polynomial label costs against the fixed mean-edge floor of [FE §2](five_max.md). At the root there is no high coordinate. The low-high identity is \(Q^*Qz_{b,u}=z_{b,u}\) on active inputs. For observed pairs the high coefficients themselves agree, so their discrepancy lies in the common zero channel. Inactive low inputs need no secondary coefficients. These are exactly the identities needed before propagation and across the central letter.

The conditional channels are common to both generators. Their actions on means and low coefficients are one mean step and scalar multiples thereof. The high motions commute by §2, and both vanish on the unused complement. Each listed product is therefore reversible and positive semidefinite with the strict complementary norm bound obtained by multiplication. Holds preserve nearest-neighbor edges. Each positive product entry has a positive path of bounded length for the finite list. Every nonempty mixed inner gap kills the common pair discrepancy at its first factor.

## 4. Surface and lower-bound checks

For \(P(z)=(z-2\lambda)^2(z-2\mu)\), applying \(P(X)\) to \(F\) gives coefficient \(\mu^2(2\lambda-\mu)+2\lambda\mu(2\lambda-\mu)+\mu^3=4\lambda^2\mu\). The compactness argument uses the fixed reduced resolvents in the given parity spaces and the even polynomial directions dense in even \(L^2\). In (NM4) the leakage loss is \(N^{3\alpha/2-2\beta}=N^{-5/12}=o(N^{-1/3})\). The background leakage is \(O(\varepsilon/N^2+e^{-cN})\) since the separated integral has fixed \(L_rA\) on the input. The \(H^1\) difference of gradient squares gives the further \(O(\varepsilon/N)\) loss. These errors are all below the signal in (NM5).

For the lower bound \(f\otimes f_{2,1}^2\) is the observed product of \(f\otimes f_{2,1}\) and \(1\otimes f_{2,1}\). The active sums and nonzero second-factor coefficients justify the single-input spectral filters. Fixed second-factor shifts preserve disjointness and ordering of the windows. With \(D=\lfloor N^{1/14}\rfloor\), \(D^2/m_N\to0\) and \(e^{-c_\ell D}=o(e^{-2N^{1/16}})\) for every fixed \(\ell\). Thus the projected scaled isometries and direction-variation argument exclude quadratic growth without a uniform estimate in \(\ell\).
