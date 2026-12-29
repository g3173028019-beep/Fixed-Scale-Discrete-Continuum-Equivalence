# RGQ. Polynomial slot profiles for arbitrary cometrics

## 1. A partial extension and its limitation

For a single positive definite real quadratic cometric the following profile construction removes the dependence on resolved slot coordinates from a bounded list of polynomial coefficient types. It preserves the error budget
\[
          s_j(M_{Uf}U-U M_f)\ \le\ C_f j^{-1/d}/\log(2+j)
\]
in the sense of the **frame estimates** of [RM §2](route_mesh.md) and [RL §3](route_long.md). The full Lorentz upper construction on the 15-lattice remains proved by [RFQ](route_frozen.md) under its rational-direction hypothesis in dimension four. The partial result here imposes no arithmetic hypothesis but does not finish the reversible transport needed for that extension. In dimension 16 the earlier [RL](route_long.md) already handles all real cometrics for this rate in dimension four.

The first-coordinate circuit in RFQ removes a central exponent which becomes scalar. In a general cometric a possible substitute is to absorb each newly known raw coordinate into the velocity and center together by a left group translation. Such a translation automatically respects the forward products. Below are the profile lemma and the exact algebraic transformation underlying this idea. The final section identifies what is missing.

## 2. Candidate scales for a staged transform

Let \(Q(q)=q^{\mathsf T}Aq\), with \(A>0\) absorbing the prescribed half-time. Let
\[
  p_*=2d+1,\qquad k=2d+2,\qquad n=d+1+k.
\]
The \(d\) velocity axes and one depth axis of \(\mathbb Z^n\) are reserved and the remaining \(k\) axes will be supplied by EF.

Choose
\[
 \epsilon=\frac1{100d},\qquad a=1+\epsilon,\qquad
 t_i=\frac54+\frac{i-1}{2d}\quad(1\le i\le d),\qquad
                 \theta=0.96 .
\]
Here \(a\) is a frequency exponent. Write \(\eta=a-1+\epsilon=2\epsilon\), so \(d\eta=0.02\). The useful inequalities are
\[
 a+d\eta<\theta t_1,\qquad
          a<\frac{p_*+\theta}{2d},\qquad
           p_*t_i+(j-i+1)a+d\eta<(p_*+\theta)t_j
                        \quad(1\le i\le j\le d).                \tag{RGQ2}
\]
The first two give the last by subtraction. To check the second, \(a=1+0.01/d < 1+0.98/d\).

Use the wide windows of RM §2, with lower radii \(R=\exp(\kappa^{l-1})\), \(\kappa=\sqrt a>1\), and centered cyclic cubes of side the least power of two \(M\ge 8R^a\). Let the first and last layers be 0 and \(L\), with \(d\) consecutive stages of durations \(L_i=\lfloor R^{t_i}\rfloor\) and \(L=\sum_i L_i\). Thus \(L\asymp R^t\) for \(t=t_d<7/4\). The heat-walk estimate in RL6 continues to hold for this depth, since that estimate uses only \(L\le C R^t\) and we may decrease the normalization constant there by a fixed factor. Every active window starts far above the common low cutoff \(H\). We use a ramp starting at a sufficiently large fixed multiple of \((1+H)^a\), and take \(H\) large last.


## 3. Principal profiles with locally finite tensor rank

Use a smooth nonnegative cutoff \(\varphi\) supported in \([-1,1]\) with \(\sum_{j\in\mathbb Z}\varphi(s-j)^2=1\). For example normalize a smooth bump positive on \((-1,1)\) by the square root of the periodic sum of squared translates. The ideal scale profiles of [KL-log](../dimensions_20261227/kernel_lattice.md) are now
\[
                 f_l(q)=\varphi(\log_\kappa\log |q|-l),
                               \qquad R\le |q|\le R^a .
\]
Extend by zero at the support boundaries. Their derivatives through every fixed positive order \(j\) are bounded by \(C_j R^{-j}\), and the unit vector of profiles has neighboring differences \(O(1/(|q|\log |q|))\) by the first derivative bound at the actual radius. Multiply by the common radial sine ramp \(\sin\psi\) from RM §2, now with smooth cutoff in the ramp and \(\mathcal L(r)=r\log r\), and write \(w_l=f_l\sin\psi\). The derivatives of \(w_l\) obey the same bounds. Indeed derivatives of the smooth ramp cutoff of order \(j\) on its transition are \(O_j(r^{-j})\). There \(r\log r/R_0^2\) is bounded, and beyond it the function \(x\mapsto x/\sqrt{1+x^2}\) has bounded iterated logarithmic derivatives for \(x>0\). The chain rule gives the stated estimates including at the transition ends.

Partition each raw cube of side \(M\) into Cartesian subcubes of side the largest power of two at most \(R^{1-\epsilon}\). The number of bins in any single coordinate is \(O(R^\eta)\). On each subcube use the Taylor polynomial of \(w_l\) at its midpoint through one fixed order \(D\) with \(\epsilon(D+1)>10a\). For inactive scales below the ramp take the zero polynomial identically. In normalized coordinates \(z_i\) within each bin, centered and divided by the bin side, every coefficient is uniformly bounded and \(|z_i|\le1\). The polynomial \(W_l\) so defined differs uniformly from \(w_l\) by \(O(R^{-10a})\). A subcube carrying any nonzero coefficient is within \(R^{1-\epsilon}\sqrt d\) of the support of the ideal profile. Thus all its points have \(cR\le |q|\le C R^a\), omitting the finitely many small scales. The outer zero guards of the cyclic synthesis still have more than the required width. At the first reversal, \(W_l(q+\zeta)\) uses bins translated by \(-\zeta\). If these are cut by the cyclic endpoints, split each such bin into its ordinary pieces in the centered raw cube. The cut bins have zero profile and may be kept with zero coefficients. All other bins retain their original normalized coordinate and length.

For exact orthogonality retain the same head profile \(\alpha_p\) and define the residual amplitude by the exact nonnegative square root
\[
                  b_p=\left(1-\alpha_p^2-\sum_l W_l(p)^2\right)^{1/2}.
                                                                  \tag{RGQ3}
\]
This definition works after increasing the common \(H\). To see this, only a bounded number of enlarged supports touch any \(p\), and their total approximation error is \(O((1+|p|)^{-10})\) because \(|p|\le C R^a\). They are disjoint from the head and inner transition region except where identically zero. In the far sector the ideal residual is bounded below by \(c/(|p|\log |p|)\) with \(c\) independent of large \(H\). The squared perturbation budget in (RGQ3) is therefore negligible relative to that ideal squared residual. In particular \(b_p\) is comparable to the ideal residual on positive support, coincides with it near the inner boundary, and the relative change tends uniformly to zero on the possibly changed region as \(H\to\infty\). The same estimates hold on the bounded number of neighboring inputs.

The excess over one of (KT3) in the far sector is nonnegative by the squared-distance formula for the unit vectors \((W(p),b_p)\). Its change from the ideal ratio is uniformly \(o(1)\), since the numerator changes by \(O((1+|p|)^{-10})\) and the two denominators have vanishing relative change. Therefore the same Gram reserve and finite-width construction of [KT §3](../dimensions_20261227/kernel_anytime.md) apply. The neighboring variation of the principal profile still costs \(O_H(1/(|p|\log |p|))\). The discontinuity of a Taylor formula between two bins is covered by the uniform approximation estimate. The **new** profiles are used everywhere in the exact equations, including the recombination states. Only the design estimates compare them to the ideal ones.

The algebraic reason for this choice is the following exact splitting identity. When the first \(i\) raw coordinates have been evaluated, keep a label
\[
               \mathcal B=(B_1,\ldots,B_i),\qquad
               \alpha=(\alpha_1,\ldots,\alpha_i),\quad
                         0\le\alpha_j\le D
\]
of bins and powers. Let \(W_{\mathcal B,\alpha}\) be the coefficient of the corresponding normalized monomial in those coordinates of the original translated polynomial, still a piecewise polynomial in the unevaluated ones. Use zero for absent coefficients. If \(u\) in the next coordinate belongs to bin \(B\),
\[
 W_{\mathcal B,\alpha}(u,q')=
       \sum_{j=0}^D z_B(u)^j W_{(\mathcal B,B),(\alpha,j)}(q').  \tag{RGQ4}
\]
There are at most \((D+1)^d\) constant-size coefficient types over a bin tuple. The intended update would discard the exact value of \(u\) after using this identity. For bounds on earlier histories, a nonzero resulting coefficient always puts the **whole** selected subcube in the allowed radial range.


## 4. Translation identity and the unresolved step

Take a history at state \((b,v,T)\) in the one-form quadratic group of [RFQ](route_frozen.md) before freezing, so \(T\) is the full sum of previous velocities. For a resolved frequency coordinate \(u\), write \(w=u e_i\), \(q=w+q'\), with \(q'_i=0\), and put \(D_Q(x,y)=x^\top A y\). Then
\[
\begin{aligned}
 bQ(q)+2D_Q(q,T)
   &=bQ(q')+2D_Q(q',T+bw)+bQ(w)+2D_Q(w,T),\\
             q+v&=q'+(v+w).
\end{aligned}
\]
The new state is \((b,v+w,T+bw)\), namely left multiplication by \((0,w,0)\). It therefore commutes with every right history update. Together with (RGQ4), each fixed resolved slot contribution can be written as a sum of at most \(D+1\) vectors on the remaining slots, with coefficients independent of the remaining raw variables. The scalar factor from the last two terms in the first line is allowed to vary with the incoming state. All these formulas are exact on the masks as well, since the actual input is unchanged.

The issue is that many different old slot and state pairs can give the same new state. Directly identifying them can produce unbounded incoming degree and loses the state-by-state return identity in (RL9). Keeping all incoming tags instead need not fit the required volume. An extension to irrational cometrics by this route requires a simultaneous construction of bounded-degree merging and the reverse adjoint equations, with uniform local growth and controlled Gram costs. The exponent inequalities of Section 2 alone do not supply this construction. No improvement of the unconditional integer bound is claimed here.
