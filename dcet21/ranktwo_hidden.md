# RH. Hidden spectra and nonanalytic zero sets

## 1. The two settings

Let a cubic comparison mean one satisfying \(|B_R(o)|=O((1+R)^3)\) at a fixed site, with the original through-five hypotheses and a fixed rational-rank-two list. Write \(\mathcal H=(I-\Pi)L^2(\pi)\) for the orthogonal complement of the measured pair isometry, reducing all listed motions. We treat two cases.

* For the single 17-mode product of [U4+](../dcet2/upper_four.md) take every sufficiently large real \(R\), with \(D=D(R)\) given in [RL3](ranktwo_leakage.md).
* For the four-torus of [TX](../equivalence_20261227b/focus_rank_lower_exact.md), chosen for the list, use the unbounded sequence of successful radii of [HP](../equivalence_20261227b/end_projection.md), taking \(R\) to be the physical radius there and \(D=R^{2/3}\). The letter \(D\) in HP itself instead denotes that physical radius.

In both cases put \(E=\sqrt R,\ T=D/E\). Then \(D=o(R)\) and \(T\to\infty\). For the product \(D=R^{3/4}\) on the sequence \(R=q^4\) of fourth powers of convergent denominators of an independent pair, and \(D\asymp R^{3/4}\) everywhere if \(\log q'=O(q^3)\).

Take \(\nu=2\), or take \(\nu=1\) if all listed steps are positive semidefinite. Put \(H=m^{-1}\sum_{j=1}^m P_j^\nu\) for the complete list of \(m\) steps. This is a positive semidefinite contraction. Use the hidden projection
\[
         E_R=\mathbf1_{[e^{-A E},\,B(D/R)^2]}(H|_{\mathcal H})
\]
with sufficiently large fixed \(A,B\), extended by zero elsewhere.

**Theorem RH1.** In the 17-mode case, fix any independent pair of listed times \(\tau,\tau\alpha\), calling their steps \(P_1,P_2\) and using that pair in RL3. For every sufficiently large \(R\) there exists a set \(\mathcal J_R\) of at least \(cE\) pairs of nonnegative integers, each of sum at most \(C T\), such that for every polynomial
\[
        p(x,y)=\sum_{(a,b)\in\mathcal J_R} c_{ab}x^a y^b,\qquad
                   \max|c_{ab}|=1,
\]
one has
\[
                    s_{\lfloor cR\rfloor}
                    \big(E_R p(P_1,P_2) E_R\big)
                                    \ge e^{-C D}.               \tag{RH1}
\]
Here terms use the indicated order. The assertion holds equally for any choice of word ordering for each monomial. This does not require hidden commutation. The quantities \(s_j\) are approximation numbers.

One can take **all** the monomials through degree \(cR^{1/4}\) at \(R=q^4\), and at every large \(R\) under \(\log q'=O(q^3)\). If the hidden steps commute, the hidden joint spectral projection with
\[
      e^{-A E}\le |x_i|\le C(D/R)^{2/\nu}\ (1\le i\le m),\qquad
                          |p(x_1,x_2)|\ge e^{-CD}                 \tag{RH2}
\]
has rank at least \(cR\). The shape of \(\mathcal J_R\) may depend on the arithmetic. No degree-\(cR^{1/4}\) claim is made for arbitrary clocks at the scales of exceptionally good rational approximations.

**Theorem RH2.** Suppose the hidden steps commute. At any independent pair their joint spectral support near the common origin cannot, even modulo a finite-rank exception, lie in the zero set of a smooth real germ \(F\) with nonzero Taylor jet and of Gevrey order
\[
 \begin{array}{c|cc}
       &\text{arbitrary reversible steps}&\text{positive semidefinite steps}\\ \hline
      \text{17-mode product}& s<3/2 & s<2\\
      \text{TX four-torus}& s<5/3 & s<7/3 .
 \end{array}                                                      \tag{RH3}
\]
The endpoint itself is included for minimal type, meaning that on a fixed neighborhood the derivative bound
\(\sup|\partial^\beta F|\le C_\epsilon\epsilon^{|\beta|}(|\beta|!)^s\)
holds for every \(\epsilon>0\). Below the endpoint one fixed constant in place of \(\epsilon\) suffices. The conclusion includes finite unions by multiplying the germs, since a product of nonzero formal power series remains nonzero. The condition on the Taylor jet is essential to the argument.

More precisely at good scales \(D\asymp R^\sigma\), where \(\sigma=3/4\) on the product and \(2/3\) on TX, the hidden joint spectral projection on the box in RH2 with
\[
                             |F(x_1,x_2)|\ge e^{-C_F E}
                                                                    \tag{RH4}
\]
has rank at least \(cR\). In the product proof use at least the sequence \(R=q^4\). The arithmetic of the pair used in RH4 can be arbitrary, since for each pair its own good scales suffice. These tests extend HP to a class of nonanalytic zero sets. They concern a possible cubic comparison and do not establish that such a comparison exists.

## 2. A transfer inequality independent of polynomial degree

Both settings admit the following test, for constants \(0<c_0<C_0\), a positive \(\gamma\), and \(c_1>0\). Let \(W\) be an operator preserving the measured and hidden spaces, with propagation at most \(\gamma R\). Let its restriction to the measured space act by \(w(L)\) in the smooth identification. Suppose
\[
  \begin{split}
      |w(\lambda)|&\ge e^{-M D}\quad(c_0 E\le\lambda\le C_0 E),\\
      |w(\lambda)|&\le e^{-R}\qquad(\lambda\ge R^2)
  \end{split}                                                      \tag{RH5}
\]
in the product case. The lower condition may omit at most \(c_1 R\) dimensions of the measured spectrum. In the TX case replace \(R^2\) in the upper condition by the successful high cut of HP5, of order \(R^{4/3}\). In the product case require additionally
\[
                 |w(\lambda)|\le e^{-b T\lambda}
                                       \qquad(\lambda\ge C_3E)    \tag{RH6}
\]
for a fixed \(b>0\) and some fixed \(C_3\), which may depend on the filter constants. Then
\[
                s_{\lfloor cR\rfloor}(W|_{\mathcal H})
                                      \ge e^{-C(M)D}.              \tag{RH7}
\]
For this proof only one lower bound on a large finite measured rectangle is actually needed.

In the TX setting this is HP4–HP6, with \(c_0\) chosen small by Weyl's upper bound. In the product setting use the physical input matrix \(\chi_{C_2 D} B\) and its measured image \(Z\) of [RL, Section 3](ranktwo_leakage.md), with the same \(k^2\)-dimensional rectangle in \([2E,4E]\). Take \(c_0=1,C_0=5\). Before applying the multiplier, restrict the initial coefficient space to kill the omitted coordinates in the rectangle. Lose at most \(c_1R\) dimensions with \(c_1\) chosen small relative to \(k^2/R\). The measured matrix \(w(L)Z\) still has smallest singular value \(\ge e^{-(M+C)D}\) by projection to this rectangle. Choose \(C_4\ge C_3\) with \(b C_4>M+C+4\), and kill all complementary strips through \(C_4 E\). They have dimension \(O_{C_4}(E)=o(R)\). This leaves the rectangle estimate unaffected. Since \(\|Z\|=O(\sqrt R)\), after Gram inversion the tail above \(C_4 E\) is at most \(e^{-2D}\), giving RL6. The remainder of the ball argument in RL applies unchanged, with \(W\) in place of \(P_\omega\) and \(\gamma<a/2\). The physical lift has not propagated past the testing radius and its measured exterior output is minus its hidden exterior output. Removing the input matrix of norm \(O(\sqrt R)\) gives RH7. The exponent constant in RH7 can be taken independent of \(C_3,C_4\) for sufficiently large \(R\) depending on them.


## 3. Rate lists and polynomial estimates on the measured spectrum

In the product use the time list of [RK, Section 4](ranktwo.md), for \(h=1\) at parameter \(D(R)\), including all the chosen rates. Use the counts of the two steps as the exponent set \(\mathcal J_R\). Their number \(N\asymp E\) and the sum of logarithmic losses of rate spacings at a fixed rate is \(O(D)\) by RK6. A constant-size reduction of the prefactor makes no difference. The constant monomial may be included separately, since all other times are comparable with \(T\).

For the full degree version take \(k=\lfloor cR^{1/4}\rfloor\) and the triangle \(a+b\le k\) instead. At \(R=q^4\) the nonzero rate differences are at least \(c'/q\) by comparison with the convergent, if \(c\) is sufficiently small. Their logarithmic loss per row is \(O(E\log R)=o(D)\). For the assertion under \(\log q'=O(q^3)\) use \(q\le R^{1/4}<q'\), \(B_0=\log q'\), and take \(c\) small. Groups with a fixed value of \(aq+bp\), where \(p/q\) is the convergent, have size at most \(1+k/q\). Between groups the gap is at least \(c'/q\), since \(k\le c q'\). Within a group the gap is \(\gtrsim 1/q'\). Thus the loss at one rate is at most
\[
                 C E\log R+C(k/q)\log q'=O(R^{3/4})=O(D).
\]
This verifies the needed bound on both lists.

On \([E,5E]\) consider only the even-even spectral lines. Distinct lines have gaps at least \(e^{-C\log^2 R}\) by U42. Evaluating a polynomial with the chosen rates at any \(N\) such energies gives an invertible exponential matrix with inverse norm \(\le e^{C' D}\). Indeed [JI](../equivalence_20261227b/five_joint_filters.md) costs \(O(TE)\) in logarithm for the normalized minor ratio, the restored rate product costs \(O(D)\), and the crude energy product and factorial bounds cost \(O(N\log^2 R)=o(D)\). Therefore at most \(N-1\) even-even lines can satisfy
\[
                     |p(e^{-\tau\lambda},e^{-\tau\alpha\lambda})|
                                            <e^{-C_5 D}           \tag{RH8}
\]
for \(C_5\) sufficiently large. The remaining pair directions through \(5E\) have dimension \(O(E)\). Hence the lower estimate in RH5 may use this multiplier with at most \(O(E)=o(R)\) exceptions.

## 4. Filtering

For \(0<\delta<1/2\), with \(n=\lfloor\gamma R/16\rfloor\), put
\[
       Q_\delta(x)=
       \frac{T_n((1+\delta-2x)/(1-\delta))}
            {T_n((1+\delta)/(1-\delta))},
\]
where \(T_n\) is Chebyshev's polynomial of the first kind. It has modulus at most one on \([0,1]\), at most \(2e^{-2n\sqrt\delta}\) on \([\delta,1]\), and is \(\ge1/2\) at \(0\le x\le e^{-c E}\) for fixed \(c>0\) and large \(R\) when \(\delta\ge R^{-1}\). These follow from the hyperbolic cosine formula and the location of the roots in \([\delta,1]\), as in HP.

Take \(J=\lceil T\rceil\), \(\delta=B(D/R)^2\) and \(F_0=Q_\delta(H)H^J\). Apply RH7 to \(W=F_0 p(P_1,P_2) F_0\). The propagation is bounded by \(2\nu(n+J)+O(T)\le\gamma R\). The lower estimate uses RH8 and \(h(\lambda)=m^{-1}\sum_i e^{-\nu t_i\lambda}\in[e^{-C E},e^{-c E}]\) on \([c_0 E,C_0 E]\). The measured upper estimates follow from \(h(\lambda)^{2J}\le e^{-2\nu\min_i t_i J\lambda}\) and the polynomial norm \(O(E)\) of the middle term. All constants in RH7 may therefore be taken independent of fixed \(A,B\). On the complement of \(E_R\) within \(\mathcal H\), the norm of \(F_0\) is \(\le e^{-AD}+2e^{-2n\sqrt\delta}\). Choosing \(A,B\) large, replacing both factors by \(F_0 E_R\) therefore costs less than half the lower bound. As \(F_0\) is a contraction this proves RH1.

Under commutation replace \(H^J\) by \(\prod_i P_i^J\). This preserves every required estimate with changed constants. The product is at most \(e^{-AD}\) in modulus where any \(|x_i|<e^{-AE}\), and the Chebyshev estimate applies when some \(|x_i|>(m\delta)^{1/\nu}\). The middle term now acts by ordinary evaluation. Thus outside the stated box its filtered norm is smaller than half the lower bound, with a further change of the exponent constant on the subset where \(|p|\) is too small. Restricting to a subspace of rank below \(\lfloor cR\rfloor\) cannot account for RH7. This proves RH2 in the displayed numbering, finishing Theorem RH1. \(\square\)

## 5. Nonanalytic germs

A direct substitution of an analytic relation is not available for Gevrey germs of order above one. We use two modifications. Raise the Taylor polynomial to a power comparable to \(T\) so a Taylor error on the scale \(e^{-C E}\) is enough. Control its growth away from the box by a sequence of Chebyshev filters as the box expands. A single filter providing \(e^{-CD}\) suppression might be inadequate for a polynomial with large coefficients at unit distance.

We give the parameter choices. In either application take \(D\asymp R^\sigma\) as in the theorem and put
\[
       \kappa=\frac{2(1-\sigma)}{\nu},\qquad
       s_*=1+2\kappa .
\]
This gives precisely the four endpoints of RH3. The hypotheses on \(F\) imply that for every \(\epsilon>0\) and a neighborhood of the origin,
\[
       |\partial^\beta F|\le C_\epsilon\epsilon^{|\beta|}
                                            (|\beta|!)^{s_*}.
                                                                    \tag{RH9}
\]
Here \(s<s_*\) implies the displayed bound by factorial domination. The constants may depend on \(F\). Let \(P\) be its Taylor polynomial through \(L=\lfloor E\rfloor\), which depends on \(R\).

On the smooth spectral curve, for \(\lambda\ge c_0 E\), the leading nonzero Taylor monomial has a unique smallest rate \(w\) by independence of the two times. Uniformly at these arguments, for all sufficiently large \(R\),
\[
 \tfrac12 |a| e^{-w\lambda}
       \le |P(e^{-t_1\lambda},e^{-t_2\lambda})|
       \le 2 |a| e^{-w\lambda},                                  \tag{RH10}
\]
where \(a\ne0\) is its coefficient. Indeed terms of each fixed degree other than that monomial are negligible relative to it. For \(j\) larger than a fixed constant with \(j\min(t_1,t_2)\ge2w\), the sum of absolute coefficients at degree \(j\le L\) is bounded by \(\exp(Cj\log(2+E))\) using RH9, whereas relative decay is at least \(e^{-cEj}\). Increase the fixed degree to be strictly positive when \(w=0\).

For \(J=\lceil T\rceil\) consider filters multiplying \(P^J\) on the left and right by
\[
                 F_0=Q(H)\prod_i P_i^J ,
\]
where the step symbols \(P_i\) are unrelated to the Taylor polynomial \(P\). We construct a polynomial \(Q\) of degree \(\le\gamma R/(8\nu)\) and modulus at most one on \([0,1]\), with \(Q(h(\lambda))\ge1/2\) on the low interval in RH5. Every such choice gives RH5 and RH6 for \(W=F_0 P(P_1,P_2)^J F_0\) by RH10 and \(D=o(R)\), with the high-cut condition of HP5 for TX. Propagation is \(\le\gamma R\), since \(LJ=O(D)=o(R)\). Hence RH7 has an exponent constant \(C_*\) independent of the choice of \(Q\).

Let \(\delta=B(D/R)^2\), \(B\) to be chosen. For a hidden spectral point put \(h=m^{-1}\sum_i x_i^\nu\) and \(\rho=\max_i|x_i|\le(mh)^{1/\nu}\). For each \(j\) up to \(L+1\), summing the absolute Taylor coefficients at degree \(j\) times \(\rho^j\) gives the bound
\[
       C_\epsilon(2\epsilon\rho)^j (j!)^{s_*-1}
                    \le C_\epsilon(2\epsilon\rho(L+1)^{2\kappa})^j .
\]
For \(j=L+1\) this also bounds the multivariate Taylor remainder inside a small fixed neighborhood, by the integral remainder on the segment from zero to the test point. At \(h\le\delta\), \(\rho(L+1)^{2\kappa}\) is bounded by a constant depending on \(B\) and the fixed comparability constants in \(D\asymp R^\sigma\). Given any \(M>0\), choose \(\epsilon\) after \(B\) so that the quantity in parentheses there is \(\le e^{-2M-2}\). Then on this box,
\[
                |P-F|\le e^{-ME},\qquad |P|^J\le e^{o(D)} .      \tag{RH11}
\]
The \(o(D)\) may depend on the fixed \(\epsilon\).

On the dyadic annulus \(2^i\delta\le h\le\min(1,2^{i+1}\delta)\), \(i\ge0\), the Taylor polynomial bound just proved gives
\[
                       |P|^J\le \exp(C_6(i+1)D)
\]
for a constant independent of \(B\), once \(\epsilon\) obeys the preceding choice and \(R\) is sufficiently large. In fact the parenthetical quantity increases by at most \(2^{(i+1)/\nu}\), and \(J\log(C_\epsilon(L+1))=o(D)\).

Use one factor of the preceding Chebyshev polynomial for each threshold \(2^i\delta\le1/2\), with degree
\[
               n_i=\left\lfloor c_* R(i+1)2^{-i/2}\right\rfloor .
\]
Use a final factor at \(1/2\) with degree given by the next index. Their product is \(Q\). Choose \(c_*>0\) so the sum of degrees meets the required cap. Each factor has modulus at most one, and all roots are at least \(\delta\), so the product retains the low-interval bound. In the \(i\)-th annulus the corresponding factor is at most \(2\exp(-c' c_*\sqrt B(i+1)D)\), using the final factor for any remaining interval. The floors cost only a constant in this estimate. Fix \(B\) so large that \(Q^2|P|^J\le e^{-(C_*+2)D}\) everywhere outside \(h\le\delta\), then choose \(M>C_*+4\) and \(\epsilon\) as required above.

On \(h\le\delta\), if \(|F|<e^{-ME}\), (RH11) gives \(|P|^J\le(2e^{-ME})^J\le e^{-(C_*+2)D}\) for large \(R\). If any \(|x_i|<e^{-A E}\) the two power filters instead suffice with any sufficiently large fixed \(A\). RH7 therefore forces rank at least \(\lfloor cR\rfloor\) on the box with \(|F|\ge e^{-ME}\), as asserted. Since the box shrinks to the joint origin, even a fixed finite-dimensional exception to a germ relation is impossible. This proves Theorem RH2. \(\square\)
