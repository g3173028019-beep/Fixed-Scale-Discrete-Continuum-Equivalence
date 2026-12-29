# FW. Quantitative rank on every large selection of high-energy windows

## 1. The reference argument

Use the 17-mode cutoff on the fixed four-manifold of [U4+](../dcet2/upper_four.md), one fixed finite positive time list of rational rank two and the five-observation comparison of [RMx](../dcet21/ranktwo_final.md). In counting coordinates let \(U\) be the isometry on the recovered pair space, and let \(h_x=U^*e_x\). Write \(\mathcal B_R\) for the union-support ball about a fixed site. The cubic assumption is \(|\mathcal B_R|\le C(1+R)^3\) there. No uniform spectral incidence at a site is assumed.

**Audit.** RMx holds with its stated quantifiers. Its proof uses propagated pairs, so their suprema after lifting follow from bounded labels and stochasticity even though the original smooth pair itself need not have bounded atomic image. The chosen positive-in-both-factors subspace avoids the constant first-factor kernel of U411. The error from projection to a radius-\(d\) support ball is at most the lifted supremum times \(\|\widehat g\|_\infty\) times the square root of the stationary tail. The separation of the high intervals remains valid after adding energies through \(D^2\) on the second factor. The normalized polynomial variation is controlled by a real Gaussian hyperplane argument on each finite ordered sample, including when all nonzero vectors are collinear. The exceptional windows carrying a common zero cost at most \(J-1\), by applying the real exponential zero count to any one nonzero coordinate. Finally the incidence count uses disjoint energy sets and only a spanning test on each. Replacing the ball basis by any other orthonormal one leaves that test unchanged. The annular conclusion needs only the matching lower input power and the upper bound on the omitted inner ball.

We strengthen the proof to a bound on the sizes of the entries. For arithmetic with exceptionally large gaps between convergents, very small differences of time sums can be treated by divided differences or by explicit dependence on those gaps. We use the latter here.

## 2. Windows and time sums

Fix one independent pair \((t_1,t_2)\). For \(d\ge1\) define
\[
 \begin{split}
     \mathcal T_d&=\{a t_1+b t_2:a,b\in\mathbb N_0,\ a+b\le d\},
       \qquad J=|\mathcal T_d|=\binom{d+2}{2},\\
     \Omega_d&=\log^+\frac1{\min\{|s-s'|:s\ne s',\ s,s'\in\mathcal T_d\}} .
 \end{split}
\]
At integer input parameter \(D\), take \(d=\lceil A D\rceil\), with \(A\) sufficiently large as in RMx. Use the \(k\asymp K_2(D)\) inputs of [RK](../dcet21/ranktwo.md) and let \(W\) be their span. Here \(K_2\) is RK1. At \(D=q^2\) for a convergent denominator \(q\) one has \(k\asymp D\). The same order holds at every large \(D\) if \(\log q'=O(q^2)\) with \(q'\) the next denominator.

Write \(g\otimes1\) for the simple even next letter. With \(\widehat g\) its bounded atomic representative put
\[
              Y=U^*\mathbf1_{\mathcal B_d} M_{\widehat g}U|_W .
\]
Choose the first UW stage \(B\ge e^{\epsilon\sqrt D}\) for sufficiently small fixed \(\epsilon>0\). Its logarithm is at most \(K\epsilon\sqrt D\), with \(K\) the fixed UW stage exponent. There are at least \(c B^{1/16}\) disjoint ordered enclosing intervals, with gaps at least \(c B^{3/2}\) in energy, carrying window operators \(Q_j\). The intervals lie within \([B^2/2,6B^2]\). These are the first-factor UW windows tensored with the second-factor cutoff through \(D^2\), restricted to the even-even pair sector. Use the estimates of RMx:
\[
    \sigma_{\min}(Q_jY)\ge e^{-C D},
     \qquad \|Q_j Y\|/\sigma_{\min}(Q_jY)\le C_* B^{1/64}.          \tag{FW1}
\]
Indeed the lower bound there before truncation is \(c e^{-10\log^2 B}B^{-2-1/128}\), while the upper bound changes the sign of \(1/128\). The two errors \(e^{-c'A D}\) and \(e^{-cD^2+C D}\) are negligible for small \(\epsilon\).

For any set \(G\) of
\[
                           m=\lceil C_1 J B^{1/64}\rceil
\]
different windows, write \(P_G\) for the orthogonal projection to their spectral support union on the even-even sector. Let \(K_s=e^{-sL}\), \(K_0=I\). Define
\[
                L_G:(w_s)_{s\in\mathcal T_d}\ \longmapsto\
                      P_G\sum_{s\in\mathcal T_d} K_sYw_s
                           \quad\text{on }\ell^2(\mathcal T_d;W).
\]

**Theorem FW1.** Uniformly over every such group \(G\),
\[
 e^{-C(dB^2+J\Omega_d)}
          \ \le\ \sigma_{\min}(L_G)\
          \le\ C e^{-c d B^2}.                                  \tag{FW2}
\]
The constants may depend on the comparison and source but are independent of \(D,G\). In particular when \(\log q'=O(q^2)\) these inequalities give the same order \(d B^2\) for the negative logarithm. This estimate does not use the cubic volume hypothesis.

**Proof.** Let \(w\) have unit norm and put \(p(\lambda)=\sum_s e^{-s\lambda}w_s\). At positive energies with \(p\ne0\) the direction is \(p/\|p\|\). For any ordered sample of nonzero values the sum of successive angular distances is at most \(\pi(J-1)\), since a random Gaussian functional on \(W\) changes sign between successive normalized directions with probability equal to their angle divided by \(\pi\), and its scalar exponential polynomial has at most \(J-1\) zeros almost surely. This bound uses Rolle induction after division by one exponential. Taking finite samples in the windows proves the same estimate on the sum of their internal variations. Omit windows with a common zero of \(p\), at most \(J-1\), and those with internal variation \(>(2 C_* B^{1/64})^{-1}\). For \(C_1\) large, at least \(J\) windows remain.

In any such window \(j\), write \(u_\nu=p(\lambda_\nu)/\|p(\lambda_\nu)\|\) on its contributing energies, in increasing order. Write \(P_\nu\) for the corresponding energy projections on the full sector. For the stacked output with components \(P_\nu Q_j Y u_\nu\), subtract the same expression with \(u_1\) everywhere. Telescoping \(u_\nu-u_1\), each successive difference contributes only on an orthogonal tail projection, with norm bounded by \(\|Q_j Y\|\) times the norm of that difference. Thus
\[
   \left(\sum_\nu \|P_\nu Q_j Y u_\nu\|^2\right)^{1/2}
                     \ge \tfrac12\sigma_{\min}(Q_jY).
\]
Here \(P_\nu Q_j\) need not be an energy scalar when different tensor decompositions share a total energy. Orthogonality by total energy and commutation with heat suffice. Consequently
\[
               \|L_G w\|\ge \tfrac12 e^{-CD}
                                     \min_\nu\|p(\lambda_\nu)\| .
\]
This applies separately in every retained window. Choose one minimizing energy in each of any \(J\) retained windows. Their spacings are at least \(c B^{3/2}\).

Use the normalized-exponential determinant identity [JI §1](../equivalence_20261227b/five_joint_filters.md) on the \(J\)-by-\(J\) matrix of evaluations at these energies and times. The normalized ratio of every deleted minor to the whole determinant is at most \(e^{C d B^2}\), since the time span lies in \([0,Cd]\), the energies in \([B^2/2,6B^2]\), and the interlacing comparison moves the remaining ordered energies by total distance at most \(6B^2\). Restoring factorials and Vandermondes costs at most \((J-1)!\exp((J-1)\Omega_d)\) since all selected energy differences exceed one for large \(D\). This bounds every inverse entry. The extra factors \(J^C\) and \(e^{CD}\), and the factorial, are absorbed since \(J\log J=o(d B^2)\). Applying the inverse on \(W\)-valued columns gives the lower bound of FW2. Its upper bound follows from testing \(s=dt_1\) alone on a unit input, using \(\|Y\|\le\|\widehat g\|_\infty\).

If \(\log q'=O(q^2)\), then \(\Omega_d=O(d^2)\). For example take \(q\le d<q'\). If \(q'>2d\), all nonmultiples of \(q\) in the difference of second coordinates give distance at least \(1/(2q)\) from an integer after multiplication by \(t_2/t_1\), by the convergent approximation. Multiples of \(q\) give at least \(1/(q+q')\). If \(q'\le2d\), use instead the estimate at the best approximant of denominator at most \(d\): for \(1\le h<q'\) one has \(\|h t_2/t_1\|_{\mathbb Z}\ge\|q t_2/t_1\|_{\mathbb Z}\). Directly, decompose the nearest-integer pair in the unimodular basis of the two consecutive approximants. Opposite-sign coefficients give error at least the first error by the opposite signs of the convergent errors. Same-sign nonnegative coefficients with positive second coefficient would force \(h\ge q'\), and both nonpositive would force \(h\le0\). This also proves the estimate in the first case. The bounded scaling by \(t_1\) costs only a constant. Thus \(J\Omega_d=O(d^4)=o(d B^2)\). \(\square\)



## 3. A basis-independent mass threshold

**Theorem FW2.** Assume the cubic volume hypothesis. Let \(R=2d\). In **any** orthonormal basis of the counting coordinates of \(\mathcal B_R\), at least \(cK_2(D)d^2\) rows \(h\) under \(U^*\) have projections of norm at least
\[
                        \exp[-C(d B^2+J\Omega_d)]                \tag{FW3}
\]
on **each** of at least \(\exp(c\sqrt D)\) distinct energies in the common octave of Section 2. At \(D=q^2\), or everywhere when \(\log q'=O(q^2)\), a fixed small relative inner ball can be removed when using bases respecting the two regions.

Moreover, for each group \(G\), at least \(kJ\) singular values of \(P_G U^*\mathbf1_{\mathcal B_R}\) are at least (FW3). In particular an arbitrary rank-\(<kJ\) approximation to this restricted map, even in a basis adapted to \(G\), has error at least (FW3).

**Proof.** For every sum \(s\in\mathcal T_d\) take an actual word of length at most \(d\) realizing it on the measured space, with the identity at zero. These are contractions. By self-adjointness and the measured intertwining,
\[
 L_G=P_G U^*\mathbf1_{\mathcal B_R} H,\qquad
 H(w)=\sum_s P_s^{\rm word}\,\mathbf1_{\mathcal B_d} M_{\widehat g} U w_s,
 \qquad \|H\|\le\sqrt J\|\widehat g\|_\infty .
\]
This proves the singular value assertion, by FW1 and the ideal inequality for approximation numbers. In any fixed orthonormal basis of the large ball, retain the \(kJ-1\) columns of the restricted map having largest norms. The error of that rank-\(<kJ\) approximation is bounded by the next column norm times \(|\mathcal B_R|^{1/2}\), so at least \(kJ\) columns have norm above (FW3) after rescaling \(C\). For each such column one energy in \(G\) carries norm at least this threshold divided by the square root of the total energy count in the octave. That count is \(O(B^4)\) by Weyl counting on the product, again absorbed into \(C\).

Using the disjoint grouping of RMx, the number of complete groups is at least \(c B^{3/64}/J\). Every group has at least \(kJ\) good columns, and one column can occur at most once per group. Thus at least \(kJ/2\) columns are good for at least the total number of groups times \(kJ/(2|\mathcal B_R|)\) groups. This latter number exceeds \(\exp(c'\sqrt D)\) even for \(k=1\). The annular assertion follows as in RMx by removing at most \(C(\eta R+1)^3\) columns. \(\square\)

The explicit \(\Omega_d\) cannot in general be deleted from this proof just by using the successful radii \(D=q^2\) from RK. That step concerns inputs prepared with order \(q\) waits. The output polynomial here uses waits through order \(d\asymp q^2\). Its gap could be exceptionally small on exactly those radii. Here is a replacement statement without that loss for an arbitrary irrational ratio.

## 4. Stable output rank at every arithmetic scale

With \(q\le d<q'\) consecutive denominators, \(B'=\log q'\), define
\[
                      J_*=\min\{d^2,\ d q(1+d B^2/B')\}.
\]
For comparison one may still use the same frequency \(B\) as in Section 2, or any earlier sufficiently large UW stage for which (FW1) holds and \(B^{3/64}\gg d^2\). In the assertions below assume the former choice \(B=\exp(\Theta(\sqrt D))\).

**Theorem FW3.** The conclusions of FW1 and FW2 hold with \(J\) replaced by a comparable-to-\(J_*\) number of selected times, the same maximum word degree, and exponent \(C d B^2\) in place of \(C(d B^2+J\Omega_d)\), using the selection below. A matching upper estimate for the stable time-direction count follows by Taylor approximation. The sharp numerical parameter is
\[
                J_{\rm st}=\min\{d^2,\ d q(1+d B^2/B')\}=J_* .    \tag{FW4}
\]
Specifically the family of scalar functions \(s\mapsto e^{-s\lambda}\) viewed as columns in the variable \(\lambda\in[B^2/2,6B^2]\), with \(s\) the original sums through length \(d\), has least uniform approximation dimension \(\le C_A J_{\rm st}\) at accuracy \(e^{-A dB^2}\) for every fixed \(A>0\). It is \(\ge c J_{\rm st}\) for every sufficiently large fixed \(A\). The same upper bound in the vector-column problem multiplies by \(k\), where the approximation is in output Hilbert norm and the input \(w\in W\) has norm at most one. The lower assertion for vector columns holds on every group \(G\) of \(m\) windows from Section 2.

**Proof.** Put
\[
             l=\max(1,\lfloor c_0 \min(d/q,\ 1+d B^2/B')\rfloor)
\]
with \(c_0>0\) a small absolute constant. Take integer pairs
\[
               d/4\le a\le d/2,\qquad
               b=b_0+h q,\quad 0\le b_0<c_0 q,\quad 0\le h<l .
\]
For large \(d\) their nonnegative sums \(a t_1+b t_2\) have lengths at most \(d\), taking \(c_0<1/16\). Their number \(J'\asymp d q l\asymp J_{\rm st}\). In units of \(t_1\), the centers \(a+b p/q\), with \(p/q\) the corresponding convergent, lie on a mesh of step \(1/q\). Distinct centers have displacement from the true sums at most \(2c_0/q\), since \(d<q'\). At a given center there are at most \(l\) times since \(b_0\) is determined modulo \(q\), and their pairwise gaps are at least \(1/(q+q')\). Thus, for a fixed selected time, the sum of the positive logarithms of the reciprocal distances to every other time is
\[
                  O\big(J'\log(2d)+(l-1)B'\big)=O(d B^2).
\]
Use this sum in the cofactor bound of Section 2 in place of \((J-1)\Omega_d\). This proves the lower singular bound at \(C dB^2\), with the same proof of FW2 now charging \(kJ'\) directions per group. For a scalar approximation use any \(J'\) distinct energy samples spaced by at least one in the octave, with the same inverse estimate. The largest listed time in this selection is at least \(c d\), yielding the matching exponential upper estimate on the least singular value. The approximation lower bound follows from the singular lower bound by projecting the columns onto any proposed space of smaller dimension. The \(\sqrt{J'}\) conversion from the maximal single-column error to an operator bound and the scalar point-sampling norm are both absorbed by increasing \(A\).

For the upper direction, if \(J_{\rm st}=d^2\), use the list itself. Otherwise \(1+dB^2/B'<d/q\) gives \(B'>q B^2\), in particular \(B'\gg \log(d B^2)\). Include the centers \(s_0=t_1(a+b p/q)\) of all actual sums. There are \(O(d q)\) centers, and
\[
        |s-s_0|\lambda\le C d B^2/(qq')\le e^{-B'/2}
\]
on the octave for all large \(D\). Taylor expansion in \(s-s_0\) through \(l_* -1\), \(l_*=\lceil 4(A+1)d B^2/B'\rceil\), gives error \(\le e^{-A dB^2}\) for large \(D\), since \(s_0\ge0\). The span of the approximants has size \(O_A(d q(1+dB^2/B'))\). Acting on \(P_G YW\) by the same multipliers adds the factor \(k\) and an error factor \(\|Y\|\) absorbed by increasing \(A\) by one. This proves FW3. \(\square\)

At \(\log q'=O(q^2)\) this gives \(\Theta(d^2)\) stable output directions per input at every large radius. For arbitrary ratios, the original exact incidence conclusions of RMx hold at all its own stated radii, regardless of the possibly smaller stable count. In particular we do not infer a cubic impossibility from (FW3).
