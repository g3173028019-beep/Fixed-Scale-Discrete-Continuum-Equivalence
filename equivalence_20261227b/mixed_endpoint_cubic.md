# Cubic lower growth at the rank-two endpoint in dimension four

This note addresses \(d=4,r=2\), the equality case missed by (MA1) in [the moving-window theorem](lead_mixed.md). There is a universal [linear ceiling](mixed_endpoint_rank.md) on stable heat translates at inverse cost \(e^{O(R)}\). We attain this count along infinitely many scales for one fixed smooth source, simultaneously with high output windows and square cyclicity. To retain a fixed exponential cost through infinitely many metric perturbations, we make the losses in the determinant exponents summable.

## 1. Results

**Theorem EC3.** Fix any finite list of positive times of rational rank two. There exists a smooth metric on the four-torus with a simple first positive eigenvalue, normalized first eigenfunction \(f\) and cyclic square \(f^2\), such that every common stationary reversible comparison through five observations at positive mixed gaps has
\[
                      \limsup_{D\to\infty}
                            \frac{|B_D(o)|}{D^3}>0               \tag{C1}
\]
at every site. The hypotheses are those of MA, including a bounded identified eigenprobe \(g\) at every step and an upper spectral gap off constants at some step. One may take the complete first band or a larger finite complete band embedding the torus. The metric may depend on the chosen list.

There is a stronger localization obstruction. Let \(U\) denote the propagated pair isometry of [FM](five_mixed_lower.md), so \(U K_\alpha f^2=P_\alpha g^2\) for all nonempty mixed gaps. For a scalar vector on the comparison space put
\[
             \operatorname{tail}_o(w,D)=
                       \|\mathbf 1_{B_D(o)^c}w\|_{L^2(\pi)} .
\]
**Theorem EC4.** For the same metric, suppose at one site \(o\) and for one of the two independent times used in the construction, say \(\tau_1\), the vector \(P_{\tau_1}g^2\) is a sum of \(w\) and a vector with finite-dimensional span under the mixed products. If
\[
                 \lim_{D\to\infty}
                      \operatorname{tail}_o(w,D)^{1/D}=0 ,        \tag{C2}
\]
then \(\limsup_D |B_D(o)|/D^3=\infty\), excluding bounded jumps on a separated subset of \(\mathbb R^3\). The same conclusion holds if this hypothesis is imposed on \(g^2\) itself. More quantitatively, if the tail is \(O(\exp(-cD^\alpha))\) for some \(\alpha>1\), the exponent three in (C1) can be replaced by \(2+\min(\alpha,2)\).

The second theorem permits subtraction of any fixed finite sum of transported smooth eigenvectors. It also permits a constant and the observed eigenprobe. Its extra assumption is not derived from the original comparison hypotheses. The results narrow the remaining issue to a possible cubic model with genuinely extended pair residuals. They do not decide its existence.

## 2. Actual times and one scale of input energies

Take two rationally independent times \(\tau_1,\tau_2\) from the list. There are unbounded integers \(q\) and coprime \(p,q\) with \(|\tau_2/\tau_1-p/q|<q^{-2}\). For example the elementary pigeonhole approximation with denominator at most \(Q\) gives error at most \(1/(qQ)\), and irrationality forces the reduced denominators to be unbounded. Put \(R=\lfloor q^2/100\rfloor\). Use \(R\) distinct times
\[
             s_j=\tau_1+n_1\tau_1+n_2\tau_2,\qquad
                 \lceil q/4\rceil\le n_1,n_2\le\lfloor q/2\rfloor .
\]
There are more than \(R\) pairs for large \(q\). Their times are in \([c_1\sqrt R,c_2\sqrt R]\) and have spacing at least \(c_3/\sqrt R\). Indeed for a nonzero difference \(h\) of the second coordinates one has \(|h|<q/2\), and distance of \(h\tau_2/\tau_1\) to the integers is at least \(1/q-|h|/q^2\). A zero second-coordinate difference is immediate. All sums have length \(O(\sqrt R)\), with one specified step applied first to the scalar square. We take \(P_{s_j}=P_{\alpha_j}P_{\tau_1}\) for a fixed choice of the other factors.

Take the reference of [MV, Sections 2–4](mixed_volume.md), with \(G\) in its small fixed three-dimensional horizontal cometric cube. At the single energy scale \(E=A_0\sqrt R\) take all labels (V7). Their number \(M_E\asymp E^2\) exceeds \(100R\) by taking \(A_0\) sufficiently large and fixed. We recall the one-scale selection. For different horizontal indices the probability of an energy difference below \(\delta E/R\) is at most \(C\delta\sqrt E/(R\|k-l\|_\infty)\), by varying one diagonal entry of \(G\). Summing over horizontal differences and angular indices gives at most \(C'\delta M_E^2/R\) expected unordered close pairs. Different angular indices at a common horizontal index are already separated. With \(\delta>0\) fixed sufficiently small, with probability at least one half there are at most \(M_E^2/(8R)\) close pairs. The independent-set estimate \(M_E^2/(M_E+2\,\#\text{pairs})\), obtained from a random ordering by retaining vertices first among their closed neighbors, gives at least \(R\) separated labels.

Consequently some fixed \(G\) works at infinitely many selected \(R\), since the measure of a limsup is at least the limsup of the measures. Restrict to a subsequence with \(E_{\mathrm{next}}>16E\) and choose \(R\) labels at each successful \(R\). The corresponding energy lists lie in \([c_4\sqrt R,c_5\sqrt R]\) and have spacing at least \(c_6/\sqrt R\). On each list, [JI, Section 1](five_joint_filters.md) gives the \(R\times R\) exponential matrix
\[
                        (e^{-s_j\lambda_{k,n}})_{(k,n),j}
\]
least singular value at least \(e^{-C R}\). Here take the time scale in JI to be \(T=\tau_1+(\tau_1+\tau_2)q/4\), so the selected times lie in \([T,2T]\). Take the energy scale in JI to be \(R/T\). Both scales are comparable to \(\sqrt R\), with adjusted fixed interval and separation constants, and their product is exactly \(R\). This argument needs no logarithmically long range of scales.

## 3. Retaining a determinant on an infinite sequence

We use a measure version of the interpolation estimate VT1 in [the transfer note](mixed_volume_transfer.md).

**Lemma EC5.** Suppose \(D\) is holomorphic on \(|s|<L\), \(L\ge16\), with \(\log|D|\le U\) there and \(\sup_{|s|\le1}\log|D|\ge-V\), \(U,V\ge1\). On a fixed interval \(I\subset[-2,2]\) of length \(h>0\), a subset of length at least \(3h/4\) satisfies
\[
       \log|D(s)|\ \ge\
             -V-C_h\left(1+\frac{U+V+1}{\log(L/8)}\right).
                                                                    \tag{C3}
\]
In particular for \(U=O(R\log R)\), \(V=C_0 R^2\) with \(C_0\ge1\), and any \(\epsilon>0\), one can take \(L=L(\epsilon,h)\) fixed sufficiently large to replace the right side by \(-(1+\epsilon)V\) at all sufficiently large \(R\).

**Proof.** Were the bad subset longer than \(h/4\), it would contain \(j+1\) points separated by \(h/(16(j+1))\) by successively discarding intervals of twice that length. Order the points and evaluate Lagrange interpolation at a point of modulus at most one realizing the lower bound. Denominators are bounded below by the separation to power \(j\) times \(i!(j-i)!\). Numerators are at most \(3^j\), so the absolute sum of weights is at most \((C/h)^j\). The Cauchy interpolation remainder on radius \(L/2\) has bound \(2e^U(8/L)^{j+1}\), since \(3/(L/2-2)\le8/L\). Take \(j=\lceil (U+V+\log 8)/\log(L/8)\rceil\). The remainder is less than \(e^{-V}/2\), and (C3) with a sufficiently large fixed \(C_h\) makes the interpolated part smaller than \(e^{-V}/2\), a contradiction. \(\square\)

For any metric \(A\) in the reference charts let \(\mathcal D_R(A)\) be the determinant of the \(R\) actual columns \(K_{s_j}^A f_A^2\) tested against the \(R\) selected flat Fourier functions \(u_{k,n}\) using fixed flat probability measure. On the uniform complex charts of VT, \(\log|\mathcal D_R|\le C R\log(2+R)\), by the same uniform heat bound for \(s_j\ge1\) and Bessel. No coefficient combinations are needed in this determinant.

Use the single smooth function
\[
                   H(x,y)=\sum_{R} e^{-R}
                          \sum_{(k,n)\text{ selected at }R} u_{k,n}(x,y)
\]
over the chosen unbounded sequence. It converges in every \(C^j\) norm since all frequencies in a summand are \(O(R^{1/4})\), and its norm in any fixed finite list of orders can be made arbitrarily small by removing finitely many terms. At the flat cometric \(\operatorname{diag}(G,1)\), deform the last entry to \(1+s H\) and work on the even chart of MV. At each selected label the derivative of a column at zero is exactly
\[
                       e^{-R} w_{k,n} e^{-s_j\lambda_{k,n}},
\]
by (V8). The scale lists are disjoint, and all carriers have angular frequency divisible by eight. No other summand of \(H\) contributes, since the only additional angular changes in (V8) are by two. The derivative computation passes to the smooth sum by continuity on the fixed chart. Every tested entry vanishes at zero. The bounds \(|w_{k,n}|\ge c/E\) and Section 2 therefore prove
\[
                           |[s^R]\mathcal D_R|\ge e^{-C R^2}.
\]
Cauchy's estimate supplies the lower bound in Lemma EC5 on the unit disk. Apply (C3) on \([0,1]\), with a disk of fixed radius 16. For each \(R\) at least three quarters of this interval succeed with a fixed new constant. A single real value of \(s\) succeeds on infinitely many scales.

Continue in the splitting parameter \(\eta\) of (V5), keeping the just chosen angular perturbation. Use the rescaled disk of radius 16 in the even chart and a fixed positive-length interval just below \(\eta_*\), as in MV. By (C3) and the same limsup argument fix one \(\eta>0\) giving infinitely many successes. At that point the first full eigenfunction is the even one by the splitting estimate. Move on the full simple chart to a Morse first probe by adding \(s\delta_*\sum_{i=1}^3\cos x_i\) to the final cometric entry, with \(s\) in a fixed positive-length interval just below one. The choices of the cube of \(G\)'s, the splitting interval and the initial truncation of \(H\) can be made in advance small enough to ensure that the final interval lies in the full Morse neighborhood, with all three disks in their respective analytic charts. This follows from the full-chart margins and the Morse perturbation in MV Section 2. A third application of (C3) selects one such metric \(A^{(0)}\) with
\[
                |\mathcal D_R(A^{(0)})|\ge e^{-C_0R^2}             \tag{C4}
\]
on an infinite sequence, with \(C_0\ge1\) fixed. Choosing a metric once at each transfer is essential. Merely choosing an independent approximating metric at every large \(R\) would leave the cost of shrinking neighborhoods uncontrolled.

## 4. Infinitely many additional perturbations with bounded total loss

Work inside a smaller full simple Morse neighborhood with closure still in a fixed analytic chart of VT. Initially use \(A^{(0)}\) and (C4). Choose \(\epsilon_j=2^{-j}\), \(j\ge1\), and take two transfers at each stage with multiplicative cost \(1+\epsilon_j\) apiece in the exponent constant. Their entire cost is bounded by
\[
                   C_* = C_0\prod_{j\ge1}(1+\epsilon_j)^2<\infty .
\]
At stage \(j\) the current real metric has a lower determinant estimate as in (C4) at infinitely many scales, with the current constant. It lies in the previously chosen open neighborhood. We choose each perturbation small enough for all \(s\in[0,2]\) to remain there. The disk radius \(L_j\) in Lemma EC5 for the two unit intervals below is fixed before choosing the size of these perturbations. It may grow without bound with \(j\).

**Cyclicity on a finite spectral prefix.** At the current metric choose a cut above the first \(j\) eigenvalues, counted with multiplicity, away from the spectrum. In a sufficiently small neighborhood this cut retains its gap and its rank. By [EC](../dimensions_20261227/generic_cyclicity.md) choose a real metric \(A'\) there with simple spectrum and cyclic square, as close as needed. Vary the cometric on the straight line from the current point to \(A'\). By smallness of the displacement this line stays inside the fixed analytic chart for \(|s|<L_j\), and preserves the cut on the real interval \([0,1]\).

For almost every real parameter of this interval the square is cyclic on that prefix. Indeed the Gram determinant of \(e^{-hL}\Pi f^2\), \(h=1,\ldots,\operatorname{rank}\Pi\), is real analytic on the interval, using the cut projection \(\Pi\). At parameter one it is nonzero by Vandermonde and EC. Thus its zero set is null, and nonvanishing forces the desired simplicity and nonzero coefficients on the prefix. On at least three quarters of the interval, infinitely many of the current scales still satisfy (C4) with the exponent multiplied by \(1+\epsilon_j\), by (C3) and the limsup measure bound. Choose a parameter with both properties and call its metric \(A'\!'\).

**A high packet at one retained scale.** Choose a sufficiently small neighborhood of \(A'\!'\) retaining the just obtained prefix property and lying in the preceding open neighborhood. Select the integer \(a\) in the packet perturbation (MA5) after fixing the finitely many required smooth orders. Take a sufficiently large retained scale \(R_j\), larger than every earlier selected one. Apply (MA5) at the fixed metric \(A'\!'\) with \(N=\lceil e^{R_j^{1/3}}\rceil\). The disk of radius \(L_j\) is admissible in the fixed analytic chart, since \(L_j\) is already fixed while the packet perturbation tends to zero in the selected \(C^k\) norm. The real perturbations through \(s=2\) stay in the prescribed neighborhood. The estimates of MA Section 3 apply independently of its input theorem, with a fixed smooth Morse base here. They give, at every \(s\in[1,2]\), a cut \(B_j\in(R_j^2,2R_j^2)\) and at least \(\lfloor N^{1/16}\rfloor\) separated output intervals where multiplication by \(f\) from the whole spectral subspace \((0,B_j)\) has minimum singular value \(>e^{-\sqrt{R_j}}\) and condition number \(<e^{R_j^{1/4}}\).

Apply (C3) to the determinant at \(R_j\) on this packet line, and also to the determinants at all sufficiently large remaining retained scales on the **same** line. The upper bound on every disk is the uniform one from VT, since the metric stays in its fixed chart. The present scale succeeds on at least three quarters of the interval, and the limsup of the successful future scales has measure at least three quarters as well. Their intersection is nonempty. Choose an \(s\) there, giving the new metric \(A^{(j)}\). The common constant for its infinite set of future scales has been multiplied exactly twice by \(1+\epsilon_j\).

Choose an open neighborhood of \(A^{(j)}\) with closure inside the previous one, preserving the prefix cyclicity, the strict packet estimates with fixed cuts, and \(|\mathcal D_{R_j}|> e^{-2C_*R_j^2}\). These are open conditions at fixed finite ranks. Also arrange diameter less than \(2^{-j}\) in a complete metric on smooth symmetric cometric tensors. The initial closure lies inside the positive Morse chart. Nested closed neighborhoods now give one limiting smooth cometric with all selected properties. The growing prefix ranks give cyclicity on the whole spectrum. This proves the simultaneous construction without an assumption of uniform smooth bounds on the sequence of all new packet directions.

## 5. The lower bounds

At this fixed metric and along the retained sequence write \(R=R_j\). The tested matrix has determinant \(>e^{-2C_*R^2}\), and its operator norm is \(O(\sqrt R)\) by the heat contraction, the fixed first square and equivalence to flat volume. Thus at least \(R/2\) singular values exceed \(e^{-C_1R}\) with fixed \(C_1\) sufficiently large. The full column map has the same conclusion after increasing the constant, by boundedness of the projection to the flat tests. Restrict the good coefficient space to the zero-sum hyperplane. One can impose any further fixed finite number of homogeneous linear conditions there at a cost of only that many dimensions. Inverting on the restricted space gives \(\ell\ge cR\) orthonormal mean-zero outputs
\[
                  v_i=\sum_{k=1}^R d_{ik}K_{s_k}f^2,\qquad
                         \|d_i\|_1\le e^{C_2 R} .                \tag{C5}
\]
The tail above the selected cut \(B_j\) has norm at most \(C e^{C_2R-c_1R^{5/2}}\). Thus each output window sees the matrix of columns \(\Pi_h(fv_i)\) with minimum singular value at least \(\tfrac12 e^{-\sqrt R}\) and condition number at most \(3e^{R^{1/4}}\), exactly as in MA.

Let \(D=D(R)\) be an integer at most \(O(R)\) and at least \(\sqrt R\). Suppose, for the moment, that the columns \(fv_i\) can be approximated within \(O(e^{-c'R})\) each by vectors in the span of the reached rows of \(B_D(o)\). Then
\[
                       |B_{2D}(o)|\ \ge\
                                     \ell\binom{D+2}{2} .        \tag{C6}
\]
Indeed assume the strict reverse inequality. The maximal independent translates and cofactors of [MA, Section 4](lead_mixed.md) use only the polynomial bound on \(|B_{2D}|\), here \(O(R^3)\), and the inequality that the number of bases is below \(\ell\). The degree of the common denominator is at most \(D|B_D|\), and the cofactor vector has degree at most \(\ell D |B_D|\). These are polynomial in \(R\) even when \(D=o(R)\). Rational independence makes every nonzero polynomial a nontrivial exponential polynomial on the heat spectrum, so the exceptional set and variation count are polynomial as well. On one of the \(\lfloor N^{1/16}\rfloor\) windows the direction varies by at most \(e^{-2R^{1/4}}\). The resulting relative singular value bound has right side at most \(3\sqrt\ell\,e^{-R^{1/4}}+O(\sqrt\ell\,e^{-c'R+\sqrt R})=o(1)\), impossible. This proves (C6).

For EC3 take \(D=\lceil A R\rceil\) with \(A\) sufficiently large for the comparison. By square cyclicity the fourth and fifth records supply the pair isometry and
\[
           fv_i=U^*\!\left(g\sum_k d_{ik}P_{\alpha_k}P_{\tau_1}g^2\right).
\]
The vector inside has supremum at most \(e^{C_2R}\|g\|_\infty^3\). The upper gap for a lazy step gives exponentially small stationary mass outside \(B_D(o)\) as in (J16). Thus truncation to the ball gives the required approximation, and (C6) yields (C1).

For EC4 write \(P_{\tau_1}g^2=w+u\) with \(u\) as in the statement. Impose \(\sum_k d_{ik}P_{\alpha_k}u=0\) among the fixed finite number of extra constraints in (C5). If the assumption is on \(g^2\), include \(P_{\tau_1}\) in the compositions instead. The remaining word lengths are at most \(A_1\sqrt R\) for a fixed \(A_1\). Choose the least integer \(d_R\) with
\[
                  \operatorname{tail}_o(w,d_R)
                                          \le e^{-(C_2+2)R}.
\]
Condition (C2) implies \(d_R=o(R)\), since any prescribed positive multiple of \(R\) is eventually an upper bound. Replace \(w\) by its restriction to \(B_{d_R}(o)\). Contraction of the transitions and (C5) bound the error in the displayed representation of \(fv_i\) by \(O(e^{-2R})\). The resulting vector before \(U^*\) is supported on \(B_D(o)\) with \(D=d_R+\lceil (1+A_1)\sqrt R\rceil=o(R)\). Formula (C6) gives the claimed divergence of the cubic ratio. Under the stretched exponential bound, \(d_R=O(R^{1/\alpha})\) and \(D=O(R^{1/\min(\alpha,2)})\). Substitution gives the stated stronger exponent. \(\square\)

## 6. Any fixed finite filter and an annular rank requirement

The same localization obstruction holds for any real finite combination
\[
          w_*= \sum_l a_l P_{\beta_l}g^2,\qquad
          p(\lambda)=\sum_l a_l e^{-t_l\lambda}\not\equiv0,
                                                                    \tag{C7}
\]
where \(\beta_l\) are any mixed compositions of total times \(t_l\), including possibly the empty one. The nonzero condition is imposed after combining equal times. No common division of time coordinates is needed.

Indeed take the good coefficient space for the full input map in Section 5 before inversion. Project its outputs to energies through \(A_2\sqrt R\). By \(s_j\ge c_1\sqrt R\), the operator error is \(O(\sqrt R e^{-c_1 A_2 R})\). Choose fixed \(A_2\) large enough to keep a lower bound \(e^{-C_3R}\) on this truncated map. On the retained range impose orthogonality to the constant and to the finitely many eigenvectors at zeros of \(p\), by finitely many extra scalar coefficient conditions. The zeros are finite by Rolle's theorem for real exponentials. The modulus of \(p\) on the other retained energies is bounded below by \(c e^{-C\sqrt R}\): the first nonzero term at the least time dominates for large energies, and the remaining bounded energies form a finite list. Applying \(p(L)\) thus gives a good subspace of dimension \(\ge c'R\) with lower bound \(e^{-C_4R}\), also before energy truncation by orthogonality. Invert the filtered map on that subspace. This yields the analogue of (C5) for the columns \(K_{s_k}p(L)f^2\), with a possibly larger exponential cost constant. The high projection bound for the packet argument still holds because \(p\) is bounded on \([0,\infty)\).

For each time \(s_k\) use a full positive composition \(\gamma_k\) realizing it, including the specified \(\tau_1\). The pair isometry gives \(P_{\gamma_k}w_*=U K_{s_k}p(L)f^2\), including the empty summand of (C7) since \(\gamma_k\) is nonempty. Thus EC4 holds with \(w_*\) in place of \(P_{\tau_1}g^2\), after the same finite-dimensional subtraction.

**Corollary EC5a.** Suppose the model has \(|B_t(o)|\le C(1+t)^3\). For every fixed filter (C7) and any fixed vector \(u\) with finite-dimensional span under all mixed products, set \(w=w_*-u\). There are constants \(0<c_0<C_0<\infty\) and \(c_2,C_2>0\), depending on the model and filter, such that the matrix with columns
\[
       \mathbf1_{B_{\lceil C_0R\rceil}(o)\setminus B_{\lfloor c_0R\rfloor}(o)}
                                  P_{\gamma_k} w,\qquad 1\le k\le R ,
                                                                    \tag{C8}
\]
has at least \(c_2R\) singular values at least \(e^{-C_2R}\) along the successful unbounded sequence, for all sufficiently large \(R\).

**Proof.** First take \(u=0\). On the filtered good coefficient space of dimension at least \(c'R\), the full smooth column map is bounded below by \(e^{-C_4R}\). Choose \(c_0>0\) small enough that \(C(1+2\lfloor c_0R\rfloor)^3 <(c'R/3)\binom{\lfloor c_0R\rfloor+2}{2}\) for large \(R\). If the column map outside \(B_{\lfloor c_0R\rfloor}\) had fewer than \(c'R/3\) singular values at least \(e^{-(C_4+3)R}\), remove its corresponding right singular directions from the filtered good space. At least \(c'R/2\) dimensions remain. Invert there, giving orthonormal smooth inputs whose microscopic representatives have complementary tail at most \(e^{-3R}\). Multiplication by bounded \(g\) and projection by \(U^*\) yield exactly the approximation needed in (C6) at \(D=\lfloor c_0R\rfloor\), contradicting the choice of \(c_0\).

Since \(w_*\) is bounded, the contribution outside \(B_{\lceil C_0 R\rceil}\) has operator norm at most \(O(\sqrt R e^{-\delta C_0R})\) by the stationary tail bound. Choose \(C_0\) large enough to make this smaller than half the just proved threshold. This gives (C8) for \(u=0\). Subtracting the columns involving \(u\) changes the rank by at most its fixed joint orbit dimension, in the sense that one can restrict to the kernel of this extra column map. The assertion follows after adjusting the constants. \(\square\)

Thus any putative cubic realization must supply order \(R\) stable directions already in the distant annulus of radius comparable to \(R\), from time products of length only \(O(\sqrt R)\). This requirement is stronger than a bound on the size of a single residual tail. The ceiling in [ER](mixed_endpoint_rank.md) shows that the order is sharp at this exponential accuracy on the whole space.
