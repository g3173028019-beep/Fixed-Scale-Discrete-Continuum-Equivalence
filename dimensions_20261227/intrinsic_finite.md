# Two delayed fourth moments and an optimal three-site witness

For a complete band consisting of the unit and one real eigenfunction, **two delayed fourth moments can force the entire smooth interval law**. Together with one cubic moment they also handle asymmetric laws. On the equality locus below this gives an exact finite-data dimension test, even if the input chain has only three sites. A separate check distinguishes finite-protocol agreement from arbitrary-length agreement on the discrete side.

## A supporting inequality for every smooth target

Let \(f\) be a real unit eigenfunction of a closed connected Riemannian manifold with normalized volume, \(\Delta f=\lambda f\), \(\lambda>0\). Take \(K=e^{-\tau\Delta}\), \(\eta=e^{-\tau\lambda}\), \(\tau>0\), and let \(C_j(n)\) denote the stationary word with \(j\) insertions of \(f\) and all gaps \(n\). The band gives \(\|f\|_2=1\) and \(\lambda\). For asymmetric data determine \(\gamma=\eta^{-2} C_3(1)=\int f^3\). Define
\[
   v=f^2-1-\gamma f,\qquad c=\frac{4\lambda}{3},\qquad
   C=c+\frac{\lambda\gamma^2}{3},\qquad
   W_n=\eta^{-2n} C_4(n)-1-\gamma^2\eta^n .
\]
Then \(W_n=\langle v,K^n v\rangle\). There is also a **two-fourth-moment version with no cubic observation**. In that version set \(\gamma=0\) in all formulas, even if the actual third moment is unknown. The same identity holds with \(v=f^2-1\).

**Theorem F.** In either version every smooth target has \(W_1>W_2>0\). Put
\[
         E=-\tau^{-1}\log(W_2/W_1),\qquad m=W_1^2/W_2 .
\]
Necessarily
\[
                           (E-c)m\le C .                         \tag{1}
\]
Equality is equivalent to \(\Delta v=E v\). In that case \(E>2\lambda\), and
\[
    |\nabla f|^2=q(f),\qquad
    q(x)=-\kappa x^2+\tfrac12(E-\lambda)\gamma x+\tfrac12 E,
                       \qquad \kappa=E/2-\lambda>0.             \tag{2}
\]
The version without a cubic observation forces the actual cubic moment to be zero on equality. Every smooth realization on equality has the same full positive-gap word law, in fact the same stationary words allowing simultaneous products as well.

**Proof.** The mean of \(v\) vanishes, and \(v\) cannot vanish identically since the nonconstant continuous \(f\) has a nontrivial interval of values. The spectral theorem gives \(W_1>W_2>0\). The energy identity
\[
      \langle f^2,\Delta f^2\rangle=4\int f^2|\nabla f|^2
                                    =\frac{4\lambda}{3}\int f^4
\]
follows by testing the eigenfunction equation against \(f^3\). In the cubic-subtracted version \(\langle v,\Delta v\rangle=\langle f^2,\Delta f^2\rangle-\lambda\gamma^2\) and \(\|v\|^2=\int f^4-1-\gamma^2\). In the unsubtracted version put zero in place of \(\gamma\). Thus the spectral measure \(\nu_v\) of \(v\) satisfies
\[
                      \int (x-c)\,d\nu_v(x)=C .
\]
For any \(E\ge c\), set \(u=\exp[-\tau(x-E)]\). Then
\[
\begin{aligned}
  G_E(x)&=(x-c)-[2(E-c)+\tau^{-1}]u+[E-c+\tau^{-1}]u^2\\
         &=(E-c)(1-u)^2+\tau^{-1}[-\log u-u+u^2]\\
         &\ge (E-c+\tau^{-1})(1-u)^2 ,
\end{aligned}
\]
since \(-\log u\ge1-u\). For the data-derived \(E\), both \(\int u\,d\nu_v\) and \(\int u^2\,d\nu_v\) equal \(m\). Integration therefore proves (1) and
\[
  C-(E-c)m\ \ge\ (E-c+\tau^{-1})
                   \|v-e^{\tau E}K v\|^2\qquad(E\ge c).         \tag{3}
\]
When \(E<c\) the inequality (1) is strict directly. At equality the spectral support of \(v\) is exactly \(\{E\}\), and the converse follows by the same identities.

The product rule now gives (2). The range has endpoints \(a<0<b\), and \(q\) vanishes at both by criticality. Since \(q(0)=E/2>0\), the quadratic coefficient is strictly negative and the zeros are simple. In particular \(E>2\lambda\). In the version without the cubic, \(v\) is orthogonal to \(f\) because \(E\ne\lambda\), proving \(\int f^3=0\). Equation (2) and the eigenfunction equation force on all polynomials
\[
                   Hp=\lambda x p'-q p''.
\]
Their law is fixed by the stationary equation, as proved in [Theorem I](intrinsic_scalar.md). The polynomial spaces by degree are invariant under \(H\), hence also under its heat step. Starting from the unit, any fixed finite word, including coincidences, is therefore computed entirely in this polynomial law. This proves the last assertion.

## Necessary and sufficient dimensions on equality

The result applies to data independently supplied by a discrete transition with a complete band through \(\Lambda\), \(0<\lambda\le\Lambda\). Assume the finite record satisfies \(W_1>W_2>0\) and equality in (1). If \(E\le2\lambda\) or \(E\le\Lambda\), no such smooth realization exists. Otherwise let \(a<0<b\) be the two roots of (2) and compute
\[
      k_-=\frac{-2\lambda a}{\kappa(b-a)},\qquad
      k_+=\frac{2\lambda b}{\kappa(b-a)},\qquad
      k_-+k_+=\frac{4\lambda}{E-2\lambda}.                      \tag{4}
\]
For a smooth realization in any dimension both must be positive integers. For a specified \(D\), apply [Theorem B and its low-dimensional cases](intrinsic_bundles.md) to these integers and the endpoint coefficients from (2) of Theorem I. In particular the **four-dimensional criterion** is simply that both numbers belong to \(\{1,2,3,4\}\) and that the pair is not \(\{3,4\}\). For the case \(4,4\) the quadratic is symmetric, so its two leading volume coefficients agree.

To see sufficiency, the probability law (6) of Theorem I for the quadratic (2) is the affine beta law with parameters \(k_-/2,k_+/2\). Its orthogonal polynomials diagonalize the interval operator with energies \(j\lambda+\kappa j(j-1)\). In particular \(E_2=E\). The stationary equations on \(x,x^2\) give mean zero and second moment one, and \(v=x^2-1-\gamma x\) is the eigenpolynomial at \(E\), so its orthogonality to \(x\) gives third moment \(\gamma\). The polynomial energy identity gives \(\|v\|^2=C/(E-c)=m\) by (1). Thus its two delayed fourth moments are exactly the given values. Any admissible dimension from the interval theorem gives an unweighted smooth realization with the stated complete cutoff and these observations. This also proves that on equality one may compare the discrete model to the resulting interval record at all subsequent order and timing choices, without searching over additional smooth geometries. Equality of the few statistics by itself does not certify those extra discrete words.

For the version without the cubic the inference is particularly simple. On equality \(k_-=k_+=z=2\lambda/(E-2\lambda)\). For integer \(z\ge3\) the smooth dimensions are exactly \(D\ge z\), by the common sphere level and two identical point ends. For \(z\) nonintegral all smooth dimensions fail.

## Three sites suffice and are optimal for these data

For any positive \(z\) take \(\eta=e^{-\tau\lambda}\le1/3\), and set
\[
            u^2=\frac{2z}{z+3},\qquad R^2=1+u^2,\qquad
            b_2=\eta^{\,2+2/z}.
\]
Take three sites with observed values \(x_i=-R,0,R\) and respective weights \(w_i=1/(2R^2),u^2/R^2,1/(2R^2)\). Use the real symmetric-in-probability transition
\[
        P_{ij}=w_j[1+\eta x_i x_j+b_2 y_i y_j],\qquad
                         y_i=(x_i^2-1)/u.                      \tag{5}
\]
The three functions \(1,x,y\) are orthonormal, giving complete multipliers \(1,\eta,b_2\). All entries are strictly positive. Between the center and an extreme the bracket equals \(1-b_2\), and between opposite extremes it is \(1-\eta R^2+b_2u^2>0\) since \(R^2<3\). The three sites can lie at \(0,a_0,2a_0\) in a line with elementary separation \(a_0>0\) and jump bound \(2a_0\).

The complete band through \(\lambda\) is \(\langle 1,x\rangle\). Here \(x^2-1=u y\). Consequently the two-fourth-moment version has \(W_n=u^2 b_2^n\), \(E=\lambda(2+2/z)\), \(m=u^2\), giving equality in (1). For integers \(z\ge3\) the least smooth dimension forced by those **two strictly delayed measurements** equals \(z\). Neither the positions nor the number of sites need change. A two-site model could only have \(x^2-1\) proportional to \(x\). It would then give \(W_1=W_2=0\) or \(E=\lambda\), so the three-site witness is minimal.

For general unequal positive \(k_-,k_+\), use the three-node Gaussian quadrature of the normalized affine beta law above and the three orthonormal polynomials \(1,x,y=(x^2-1-\gamma x)/\sqrt m\). More explicitly the nodes are the three simple interior roots of its degree-three orthogonal polynomial and the weights are the integrals of the corresponding degree-two cardinal polynomials. Orthogonality forces three sign changes, and division by the cubic proves exactness through degree five. Applying exactness to the squared cardinal functions proves positivity. Formula (5) with \(b_2=\exp(-\tau E)\) gives a positive transition at any sufficiently small fixed \(\eta>0\), since there are finitely many entries and \(E/\lambda=2+4/(k_-+k_+)\) is fixed. One may rescale \(\lambda\) at fixed \(\tau\) for this construction. The constant term, first two eigenvalues, third moment and entire two-delay test agree with the interval. This realizes the divisibility obstruction of Theorem B2 on a three-site microscopic support, including minimum dimension six at the pair \(3,4\).

In fact the three-node model reproduces all band words through order five for every set of positive or zero waits. For the polynomial basis of degrees \(0,1,2\), the compressed matrix of multiplication by \(x\) is exact by degree-five quadrature. In the interval polynomial basis each insertion shifts the degree by at most one. Any path from degree zero back to degree zero in at most five insertions stays below degree three. At order six exactly one additional path visits degree three,
\[
                            0,1,2,3,2,1,0 .
\]
Its coefficient is strictly positive, the product of the three squared positive off-diagonal multiplication coefficients and all corresponding positive heat multipliers. Hence the all-\(x\) sixth word fails at **every** schedule, including strictly positive gaps. This supplies an explicit distinction between a finite moment equivalence that pins down a dimension bound and equivalence at arbitrary order. For the latter on the same interval laws use the [countable construction](intrinsic_common.md) or the final section of Theorem I.

## Sharpness in the number of middle gaps

**Proposition F2.** Fix \(z\ge3\) real, \(\lambda>0\), and one middle waiting time \(T\ge0\). For the symmetric interval of parameter \(z\) there exists a smooth closed connected **surface** with the same complete band through \(\lambda\), the same stationary words through order three at every choice of gaps, and the same fourth words for this one middle gap and arbitrary outer gaps. The surface can also be enlarged by small products. Thus one middle gap cannot force the dimension or even the nonexistence conclusions of the two-gap test. In particular this applies to the three-site input above. No assertion is made about equality of arbitrary signed combinations of several gap measurements.

**Proof.** The quantity to match after removing the outer heat factors and the constant term is
\[
              F_T(z)=\frac{2z}{z+3}\exp[-T\lambda(2+2/z)] ,
\]
strictly increasing in \(z\). Choose \(1<z_-<z<z_+\). On the fixed interval \([-1,1]\) define even probability densities, with a normalization factor suppressed, by
\[
 \rho_{\epsilon,h}(x)\ \propto\
          (1-x^2)^{-1/2}(\epsilon+1-x^2)^{(h-1)/2},
              \qquad h\in[z_-,z_+],\quad \epsilon>0.
\]
Choose the diffusion coefficient to make \(x\) an eigenfunction of energy \(\lambda\),
\[
 q_{\epsilon,h}(x)=
       \frac{\lambda\int_x^1 v\rho_{\epsilon,h}(v)\,dv}
            {\rho_{\epsilon,h}(x)}
      =\lambda u\int_0^1
         \left(\frac{\epsilon+u y^2}{\epsilon+u}\right)^{(h-1)/2}dy,
                  \qquad u=1-x^2.
\]
The second equality follows by substitution and symmetry. The coefficient is smooth for fixed \(\epsilon>0\), positive inside, with simple endpoint slopes of absolute value \(2\lambda\). Thus both codimensions are one. The density satisfies \((q\rho)'=-\lambda x\rho\), giving precisely the interval operator of Theorem I. Two reflection caps on a sufficiently small circle give a surface with these radial data. The monotone eigenfunction is simple first among radial modes by the derivative argument of Theorem I, and the extra angular modes can be put strictly above \(\lambda\). Use \(f=x/\sigma_{\epsilon,h}\) with \(\sigma_{\epsilon,h}^2=\int x^2\rho_{\epsilon,h}\). All cubic words vanish by symmetry.

Write \(v=f^2-1\) and \(E_h=\lambda(2+2/h)\). For fixed \(h\) as \(\epsilon\downarrow0\), the densities converge in \(L^1\) to the symmetric beta density on this interval with parameters \(h/2,h/2\), and \(q_{\epsilon,h}\) converges in the interior to \(\lambda(1-x^2)/h\), with \(0\le q_{\epsilon,h}\le\lambda(1-x^2)\). Consequently
\[
   \|(H_{\epsilon,h}-E_h)v\|_2\longrightarrow0,\qquad
                  \|v\|_2^2\longrightarrow 2h/(h+3).
\]
Indeed \(H_{\epsilon,h}v=2\lambda f^2-2q_{\epsilon,h}/\sigma_{\epsilon,h}^2\), so both statements follow by dominated convergence, using the integrable arcsine weight. The spectral bound \(|e^{-T x}-e^{-T E_h}|\le T|x-E_h|\) on nonnegative \(x\) now gives
\[
             \langle v,e^{-T H_{\epsilon,h}}v\rangle
                          \longrightarrow F_T(h).
\]
For one sufficiently small **fixed** positive \(\epsilon\) the values at \(z_-\) and \(z_+\) therefore bracket the target strictly.

At this fixed \(\epsilon\) the displayed heat quantity is continuous in \(h\). In \(x=\cos\theta\), \(0\le\theta\le\pi\), the measure has a smooth strictly positive density and the energy coefficient relative to it is \(q_{\epsilon,h}/(1-x^2)\), also smooth strictly positive. Both vary continuously and uniformly on the compact parameter set. The energy forms are the weighted Neumann forms on the common \(H^1\) domain, as smooth even endpoint functions are a form core. For added detail, the resolvent at \(-1\) solves the coercive variational equation with form equal to energy plus squared norm. Subtracting two such equations gives continuity in operator norm on a fixed Lebesgue \(L^2\) by uniform coercivity and uniform convergence of the coefficients. Polynomial approximation of \(y\mapsto e^{-T(y^{-1}-1)}\) on \([0,1]\), with value zero at zero when \(T>0\), transfers continuity to the heat operator by the spectral theorem and uniform equivalence of the norms. The case \(T=0\) is direct.

The intermediate value theorem now gives an exact matching \(h\) at the fixed \(\epsilon>0\). The outer waiting times merely multiply \(\langle f^2,e^{-TH} f^2\rangle\) by their two fixed eigenfunction factors. Band words with any constant insertion reduce to the lower orders. This proves the proposition. The parameter approximation in the proof selects a member of a smooth family with an exact equality. It changes neither a microscopic spacing nor the time unit.

### Exact parameter check at minimum dimension four

With \(z=4,\ \tau=1,\ \eta=1/4\) the three nodes have weights \((7,16,7)/30\), \(R^2=15/7\), \(u^2=8/7\). Multiplication by \(x\) on the symmetric affine beta interval has its first three squared off-diagonal coefficients \(1,8/7,25/21\). The first three nonconstant heat multipliers are \(1/4,1/32,1/512\). Multiplying the three squared coefficients by \((1/4)^2(1/32)^2/512\) gives \(25/154140672\) for the smooth-minus-discrete sixth word at all unit waits. The lower-order equalities and the rational transition are verified in [the exact diagnostic](four_example_checks.py). This is the worked example of Section 11 of the overview.
