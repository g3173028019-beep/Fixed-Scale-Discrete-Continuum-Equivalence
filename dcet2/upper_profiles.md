# The optimal smoothing exponent on products, and the price of one additional letter

The observations here are still the five-letter mixed records at positive gaps. The extra condition is on the isometry \(U\) forced on the smooth pair space by the record. A boundedness condition on this isometry is an additional geometric requirement. It introduces no further time step into the comparison. Write \(L\) for the smooth generator restricted to that space and
\[
                q(x)=2/(1-x)\ (0<x<1),\qquad q(1)=\infty .
\]
All probability \(L^q\) norms below refer to stationary masses.

## 1. Statement

For any \(p\ge1\) take a product of \(p\) copies of the surface of [UW](upper_windows.md), with the Morse first even line in [U4+](upper_four.md). Use fixed positive scale factors avoiding coincidences among sums of even energies from distinct tuples. Take any complete band containing the two letters
\[
           f^{\otimes p},\qquad g\otimes1\otimes\cdots\otimes1 ,
\]
where \(f\) is the first odd mode and \(g\) the first positive even Morse eigenfunction. Such a band exists, and can be chosen to embed the product. In four dimensions both \(V_*\) and \(V_7\) of U4+ work. We also allow any additional finite band letters through a larger complete cutoff. Fix a finite list of rational rank \(r\ge1\).

**Theorem UP.** If \(n\ge r+p\), put \(\beta=p/(n-r)\). For any set of triples \((x,s,\alpha)\), \(0<x\le1,\ s>0,\ \alpha>0\), there is one comparison in \(n\) coordinates satisfying
\[
            Ue^{-s L^\alpha}:L^2_{\rm pair}\longrightarrow L^{q(x)}
                              \text{ bounded}                    \tag{UPR1}
\]
for every triple in the set if and only if
\[
        \alpha\ge\beta\text{ for every triple},\qquad
              \inf_{\alpha=\beta}\frac{s}{x}>0.                 \tag{UPR2}
\]
The infimum of an empty family is \(+\infty\). Norms need not be uniformly bounded over the requested triples. The necessity in (UPR2) holds for every \(n>r\), even if \(n<r+p\). No realization through five exists in dimension \(n\le r\) for these examples.

In particular if all powers are ordinary heat, \(\alpha=1\), and the set of requirements is nonempty, the exact minimum is
\[
        \begin{cases}
              r+p,& \inf s/x>0,\\
              r+p+1,& \inf s/x=0.
        \end{cases}                                             \tag{UPR3}
\]
This is also the sharp universal answer for products of \(p\) closed surfaces with arbitrary complete bands. More generally if the requirements contain at least one \(\alpha\le1\), the least integer \(n\ge r+p\) passing (UPR2) is the exact minimum, with no finite dimension possible if none passes. This includes all fractional powers \(0<\alpha\le1\). A requirement with \(s=0\) and \(q>2\) would be impossible here in any dimension, since on a countable probability space the inclusion \(L^q\hookrightarrow L^2\) is compact by truncation, while the pair space is infinite-dimensional.

**The three cutoffs of U4+.** On the same fixed four-manifold, ordinary heat in any nonempty family as above has the following sharp cost, including the original through-five constraints.

| Complete band | \(\inf s/x>0\) | \(\inf s/x=0\) |
|---|---:|---:|
| 16 modes through 5 | \(r+1\) | \(r+2\) |
| The very next line, 17 modes | \(r+2\) | \(r+3\) |
| 26 modes through 7 | \(r+2\) | \(r+3\) |

At rank two the price of adding the seventeenth mode is one coordinate in each regularity class. Without the extra regularity the rank-two bounds remain \(3=n_{16}\le n_{17}\le n_{26}\le4\).

## 2. Every sufficiently large energy cut forces spatial escape

Write \(\mathcal E\) for the antipodally even sector of a surface. The full tensor space \(\mathcal E^{\otimes p}\) is in the measured pair space by positive heat powers of \((f^{\otimes p})^2\), (UW1) and the choice of scales. All tensor eigenlines are distinct inside this sector. Multiplication by \(b=g\otimes1\otimes\cdots\otimes1\) preserves it. Use the measured isometry \(U\), and write \(\widehat b\) for its bounded observed representative.

For \(X\ge2\) let \(V_X\) be the even tensor spectral subspace through total energy \(X\), with the constant direction in the first factor removed. Its dimension \(N_X\) is comparable to \(X^p\) by the surface Weyl laws. The removed strip has size \(O((1+X)^{p-1})\). In the following estimate \(X\) runs through **all sufficiently large real values**. Put \(\chi_D=\mathbf1_{B_D(o)}\), the restriction to a graph ball of integer radius \(D\). For every fixed \(H>0\) there are \(a,C>0\) such that for \(1\le D\le X^H\),
\[
  \#\left\{\text{singular values of }(1-\chi_D)M_{\widehat b}U|_{V_X}
                                 \text{ below } e^{-a\log^2 X}\right\}
                   \ \le\ \frac{|B_{2D}(o)|}{\binom{D+r}{r}} .   \tag{UPR4}
\]
The constants may depend on the comparison. If any ball involved is infinite, the upper bound is void.

To prove it, choose the first UW stage \(B\) above \(X^{C_0}\), with \(C_0\) so large that \(B^\delta>X\) and \(B^{3/64}\gg X^{Hr}\). Since the next stage is \(B^K\), one has \(\log B=O_H(\log X)\). Use the tests \(G_j\) in the first factor and the spectral cutoff through \(X\) in all the remaining factors combined, restricted to the even tensor sector. Their enclosing total-energy intervals remain ordered, as their gaps before adding the other factors are \(\gtrsim B^{3/2}\). By (U411) and orthogonal expansion in those factors, on \(V_X\) each test applied to the true multiplication has least singular value \(\gtrsim a_B B^{-2-1/128}\) and condition number \(O(B^{1/64})\). Here \(a_B=e^{-10\log^2 B}\), and all estimates also hold with a fixed positive rescaling of the first generator.

Choose \(a\) so large that \(e^{-a\log^2 X}\) is at most one quarter of the stated lower bound. On the span of the right singular vectors counted in (UPR4), truncate to \(U^*\chi_D M_{\widehat b}U\). The compression identity gives operator-norm error at most this threshold. The projected maps retain half the lower bound and have condition numbers \(O(B^{1/64})\). The scalar argument of (U48) now gives (UPR4) since the number of windows is \(\gtrsim B^{1/16}\gg B^{1/64}\binom{D+r}{r}\). In detail, dependence of the translated columns would give a nonzero exponential polynomial with at most \(\binom{D+r}{r}\) rates. The total angular variation of its unit directions on ordered samples is at most \(\pi(\binom{D+r}{r}-1)\) by Gaussian projection. A window without zeros and variation \(o(B^{-1/64})\) contradicts the least singular value by summation by parts. No commutation on hidden vectors is needed.

There is no unaugmented comparison in dimension \(n\le r\) on these sources. For completeness fix arbitrarily many \(m\) distinct positive integer multiples of one listed time and take the span of the corresponding heat translates of \(\bigotimes_{i=1}^p(f^2-1)\). This vector is a finite combination of observed pairs, since every subproduct of the first odd letters belongs to the complete band. The \(m\) outputs are independent by exponential interpolation, and their span has uniformly bounded microscopic \(L^\infty\) norm on the unit sphere for this fixed \(m\). Their energy tail above \(D^2\) is \(O_m(e^{-c D^2})\). Repeat the proof of (UPR4) with \(X=D^2\) on this span, discarding the negligible energy tail. Truncation to the radius-\(D\) ball costs \(O_m(e^{-c'D})\) by the stationary gap. Both errors are smaller than the window lower bound. Thus \(|B_{2D}(o)|\ge m\binom{D+r}{r}\) for all large \(D\) depending on \(m\), excluding \(O(D^r)\) growth.

Now suppose \(|B_D(o)|\le C(1+D)^n\), \(n>r\). Write \(\beta=p/(n-r)\) also when \(n<r+p\). For every \(0<\theta<1\) choose \(D=\lfloor c_\theta X^\beta\rfloor\) with \(c_\theta>0\) sufficiently small. Equation (UPR4) bounds the number of small singular values by \(\theta N_X\), using any \(H>\beta\). In particular for each sufficiently large \(X\), on at least a fraction \(1-\theta\) of the orthonormal eigenvectors of the even tensor sector through \(X\),
\[
                \|(1-\chi_D)M_{\widehat b}U\phi\|_2
                                   \ge e^{-a'\log^2 X}.          \tag{UPR5}
\]
To see this last assertion use (UPR4) with \(\theta/2\) in the count and increase the exponent constant from \(a\) to \(a'>a\). The operator norm on the span of any exceptional eigenvectors is at most \(\sqrt{N_X}e^{-a'\log^2 X}<e^{-a\log^2 X}\), so the number of those exceptions is at most the singular-value count. The excluded constant strip costs \(o(N_X)\).

By the lazy gap bound \(\pi(B_D^c)\le C e^{-cD}\). Hölder therefore gives on the same good eigenvectors
\[
                  \log\|U\phi\|_{q(x)}\ge c'_\theta x X^\beta
                                                  -C'\log^2 X   \tag{UPR6}
\]
simultaneously for \(0<x\le1\), with the constants independent of \(x\). Infinite norms are allowed. This is a lower bound for a fraction of the even sector, which in turn has positive Weyl density in the ambient source. A bounded map in (UPR1) would give \(\log\|U\phi\|_{q(x)}\le s X^\alpha+O_{x,s,\alpha}(1)\). Keeping one fixed \(\theta\), then sending \(X\to\infty\) for each fixed triple, gives the full necessity in (UPR2). The positive lower bound at equality is common to all the requested triples.

## 3. Sufficiency and the smaller band

For \(n\ge r+p\) use [UPT](upper_tensor.md), choosing \(\varepsilon>0\) smaller than half the infimum in (UPR2) if it is finite. Since \(U\) is isometric on \(L^2\), interpolation on each basis vector gives
\[
              \|U\phi_I\|_{q(x)}
                    \le C_\varepsilon^x
                             e^{x\varepsilon(1+\lambda_I)^\beta}.
\]
For every fixed triple in (UPR2), multiplying by \(e^{-s\lambda_I^\alpha}\) makes these bounds square summable by polynomial counting. Cauchy–Schwarz and the triangle inequality give the operator bound, including \(q=\infty\). The model is fixed first and does not require uniform operator norms over the collection. Equations (UPR2)–(UPR3) follow.

On \(V_5\) in U4 use the one-strip input subspace \(f\otimes\mathbf1_{[0,X]}(L_2)\mathcal E\). It has dimension \(\asymp X\). Multiplication by \(f\otimes1\) sends its elements to \(f^2\) tensored with the unchanged second input. The proof of (UPR4) now uses first-factor even eigenlines in \([Y,2Y]\), \(Y=X^{C_0}\), separated by more than \(2X\). There are \(\gtrsim \sqrt Y\) such lines by the Weyl argument in U4 §4 when \(C_0\) is large. Their coefficient lower bound is \(e^{-C\log^2 X}\), and each corresponding output test with second energies through \(X\) is a scalar multiple of an isometry. For \(n=r+1\) choose \(D=\lfloor cX\rfloor\) with \(c>0\) sufficiently small. The same proof as (UPR4)–(UPR6) gives \(\log\|U\phi\|_{q(x)}\ge c' x X-C'\log^2 X\) on a positive fraction of this strip. Its full energies are at most \(X+\lambda_f\). Thus ordinary smoothing in \(r+1\) coordinates requires \(\inf s/x>0\).

For the matching upper use the direct first heat of [UT](upper.md) with two factor rows and \(r-1\) paths. For \(r=1\) take no auxiliary paths at all. The layer-zero tensor of the orthogonal moving bases already puts the first heat in bounded bandwidth, sends each high cross vector to the prefix, and makes each compressed multiplier act within cells as in UT, with terminal coefficient one. The given upper construction works with the same low and conditional laws. For every \(r\ge1\) the slice of a single high product eigenvector has norm at most \(Ce^{-\alpha v}\), where \(v\) is maximum path depth, or zero for no paths in the definition of \(v\). Its two row indices are \(O(R+1+\lambda_I+v)\). Just as in (UP7), taking large tiles of side \(\lceil C_5R\rceil\) gives \(\|U\phi_I\|_\infty\le C_\varepsilon e^{\varepsilon(1+\lambda_I)}\) for any one prescribed \(\varepsilon>0\). This is enough for every family with positive infimum. With one extra coordinate apply the fold \(\Gamma_{2,3}\) of UF to the two divided row coordinates. It preserves the prefix and cross estimates of UT and gives the same statement with \((1+\lambda_I)^{2/3}\) in the exponent. That single model works for every \(s>0\) and \(q>2\). The unaugmented lower \(r+1\) on \(V_5\) was proved in U4. This completes the table. \(\square\)

The rank-two consequence for \(V_*\) and \(V_7\) concerns the extra boundedness hypothesis. If a cubic comparison exists without it, (UPR6) forces at least quadratic logarithmic growth in energy on the stated proportions of transported even-sector modes, at every sufficiently large energy cutoff. This estimate does not rule out unbounded microscopic images of unobserved eigenfunctions.

## 4. An unaugmented consequence when \(p\ge3\)

**Proposition UPM.** Choose the factor scalings generically, still before all lists and preserving the band inclusions above. If \(p\ge3\), every positive list of rational rank \(r\ge2\) has, on one and the same product, the five-observation obstruction
\[
                  |B_D(o)|\gtrsim D^{r+1}\log D                 \tag{UPR7}
\]
along unbounded radii. If the list contains an independent pair of badly approximable ratio, (UPR7) holds at every sufficiently large radius. Hence without the smoothing requirement the minimum lies in \([r+2,r+p]\). The proof only uses the two independent times for preparing inputs, irrespective of the total rank. The input rank \(D\log D\) is sharp by [U §4](upper.md).

Indeed for the even-sector tensor spectrum through \(E\), the argument of [U4 (U42)](upper_four.md) gives gaps \(\ge e^{-C\log^2 E}\) almost everywhere in a fixed box of positive factor scales. Vary a coordinate with a differing pair of single-factor indices and sum over \(O(E^{2p})\) pairs. Also \(\bigotimes_{j=1}^p(f^2-1)\) has coefficients at least \(e^{-C'\log^2 E}\) on all tuples with every index positive through this energy. In \([E,2E]\) there are \(\asymp E^p\) such lines, and an interval of length \(uE\) contains at most \(C E^p(u+E^{-1/2})\), by the closed-manifold Weyl remainder on the \(2p\)-dimensional quotient. Removing the zero strips costs \(O(E^{p-1})\). Selecting \(k\le c E^p\) indices at uniform stride again gives
\[
       \sum_{j\ne i}\log(E/|\xi_i-\xi_j|)\le Ck
\]
as in (U44). Thus \(R\) sample times in \([T,2T]\) with \(T=R/E\) and spacing \(cT/R\) give the inverse bound \(e^{CR}\) whenever \(R\le c E^p\).

For the two independent times \(t_1,t_2\), take arbitrarily large denominators \(q\) with a reduced approximation to \(t_2/t_1\) of error at most \(q^{-2}\). Choose \(R=\lfloor q^{7/4}\rfloor\) and scales \(E\) of a fixed sufficiently large geometric ratio in
\[
                       R^{\,7/20}\le E\le R^{\,2/5}.
\]
Then \(E^p/R\to\infty\), \(T/q\to\infty\), \(E/q\to0\), uniformly on the scales. The residues of the first \(q\) nonnegative multiples of \(t_2/t_1\) are within \(1/q\) of an equally spaced grid. Adding nonnegative multiples of \(t_1\) therefore gives mesh \(O(1/q)=o(T/R)\) on a fixed middle half of the interval, since \(qt_2=o(T)\). Retain \(R\) equally spaced targets up to the mesh error. For a badly approximable ratio one can take denominators of bounded successive ratios. In detail, the elementary pigeonhole estimate at each dyadic \(Q\) gives \(1\le q\le Q\) with \(\|q t_2/t_1\|\le1/Q\), and the badly approximable lower bound forces the reduced denominator to be \(\gtrsim Q\). The resulting subsequence fills intermediate radii by monotonicity.

There are \(\asymp\log R\) scales. The moment-zero proof of (U45) gives \(\gtrsim R\log R\) dimensions at inverse cost \(e^{CR}\) and all final vectors have vanishing constant strip in the first factor. The single-letter (U411) and (U48), with the cutoff through \(R^2\) on the remaining \(p-1\) factors combined, now prove (UPR7). The upper bound is UPT. At one commensurability class the unaugmented minimum is two by Section 2 and the universal plane theorem. At six or more observations the first-factor argument (U49) and the projection to \(\mathcal E\otimes1\otimes\cdots\otimes1\) from U4 §5 force exponential volume for every rank. \(\square\)

## 5. Varying the ambient dimension at a fixed smoothing cost

For each \(d\ge2\) and each integer \(1\le p\le\lfloor d/2\rfloor\) there is a fixed smooth \(d\)-manifold with a fixed complete embedding band, of active pair count \(\asymp E^p\), on which all the bounds and sharp criteria of UP hold at that value of \(p\), simultaneously for all finite lists. In particular the ordinary smoothing minima realized this way at the same \(d,r\) include the whole interval of integers from \(r+1\) to \(r+\lfloor d/2\rfloor\) for a nonempty family with \(\inf s/x>0\), and the interval shifted upwards by one for \(\inf s/x=0\).

For \(d>2p\) add a flat \((d-2p)\)-torus by [P9](product.md) with its first energy strictly in the open gap after the chosen complete embedding band. Take a cutoff just above that first energy in the old gap, below twice the new first energy and below its sum with the original first positive energy. Thus the band gains precisely the torus first harmonics alone. The product band embeds. The old active space with constant torus factor is retained, and all pairs are in the tensor of the old pair space with a fixed finite Fourier space. This proves both counting bounds, using the old lower count on the even tensor sector. The restricted isometry on the old sector is forced by the same pair Gram relations, so the lower obstructions are unchanged.

For the upper bound take the tensor of the old comparison with the finite Fourier clock model in P9 at order five. The product cutoff and words are exact by that lemma. The product pair isometry is the restriction of the tensor of the old isometry with finite Fourier evaluation. For each fixed nonnegative torus energy \(\mu\) in the finite pair sector and every \(\alpha>0\), one has
\[
       e^{-s(L+\mu)^\alpha}
         =e^{-s L^\alpha}\exp\!\left(-s((L+\mu)^\alpha-L^\alpha)\right).
\]
The last operator is a contraction. Thus every boundedness requirement on the original isometry holds on the product for the same parameters, by summing the finitely many Fourier components. The original subspace is retained, so an unbounded pair also remains unbounded on this particular product comparison. The finite cloud in P9 costs no Euclidean dimension. In particular the exact critical domains of [UD](upper_domains.md) occur on these stabilized sources as well.
