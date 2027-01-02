# Check of the horizontal theorem and a differential rank bound

The [horizontal argument](horizontal.md) passes the checks below. A separate algebraic calculation gives a lower bound for spectral ranks on the filtration by actual observed word depth. It applies to all horizontal starting covectors, including singular points. It can give a sharper test than averaging over complete energy shells when many channels in an eigenspace are not yet reached at the depth being examined.

## 1. Check of (PH1)–(PH14)

I use the hypotheses as stated there, in particular [SR §1](sumrank.md) for the span of measured positive-time steps and the stationary mass condition. The symbol version requires the operator-norm calculus at fixed times and finite spectral cutoffs at both ends as stated. The following are the points most sensitive to the order of the limits.

**Interpolation and preparation.** For each fixed \(h,k,\alpha\) and every finite collection of lists there is a common finite endpoint window in the reached space. The intermediate spectra required in a single pass are finite by [SR §3](sumrank.md), since the unitaries and filters change no energies. Exact interpolation of multipliers on these spectra and zeroing all unwanted intermediate endpoint outputs suffices for every repetition. In particular \(F_q\) need not admit a uniform semiclassical expansion. The adjoint lists can be included in the finite interpolation problem, and a left singular vector of a nonzero sum of the resulting windowed operators is preparable. Neither the coefficient bounds nor the onset of concentration have to be uniform as \(h\downarrow0\).

**Simultaneous localization (PH3).** Let \(D\) be the sum of squared deviations at a finite mesh, and \(W\) a compact energy cutoff equal to one near the tested point. Test \(\chi(D)W\) on the witnessing vector for continuous \(\chi\) supported in \([0,\eta^2)\), equal to one near zero. The squared norm limit is the integral of \(|\chi(d)w|^2\) by uniform polynomial approximation on the bounded spectral interval and the product calculus. It is strictly positive by the support assumption, even with mass escape. After normalization the output has \(D\)-expectation at most \(\eta^2\) by spectral calculus. No lower bound for the retained mass uniform in the list is needed. Compact-time uniformity of the conjugated symbols and operator-norm bounds fill the mesh. Both \(D\) and \(W\) preserve the reached space.

**Alternation.** In (PH4) the even action must be \(D_{ji}^*\), as specified. Thus the scalar trace is the expectation of \((TT^*)^r\) in a left singular vector, and the norm of the full matrix is bounded using the same norm of \(D\) at every position. In the localized \(Q\) argument the auxiliary summation labels \(p\) can occur on both sides of the same column-only interval. They are summed only after fixing the cuts, entirely on the row side. This introduces no rank cost. Interchanging sides on alternate adjoints is legitimate. The scalar localizer of growing depth is paid for once per group, with polynomial ball growth. The first-cut approximation uses an exponential tolerance in \(r\) chosen after fixing the entire group, including its numerical dimension. Taking the repetition root before the semiclassical limit avoids a uniform bound on the signed coefficients.

**Exact diagonalization.** If the first difference between zero-sum strings is at position \(j\), then \(j<k\). The adjacent factors at that seam come from opposite strings. Their shifts differ by the difference of the two letters, independent of all earlier letters. Hence the two adjacent spectral windows have zero product. The opposite-label adjoint matrix has the same diagonal property. Between successive cuts within one word the cost is \(m+1\) because each filter merges with an endpoint multiplier. The possible exceptional intervals across groups have polynomial cost. This is why (PH11) has no extra factor \(V(1)^k\).

**Upper bound and lower bound in the same center variable.** The Fourier density in (PH9) is nonnegative with integral one. Its \(2k\)-th sinc power has the stated compactly supported transform by convolution. The bounds on its tails and on \(\chi^{2k+1}\) only require fixed \(R\) after choosing the desired exponential rate. In (PH12), after moving unitaries to the left, the final localizer has no time shift. In (PH13) one extra input filter shifts it by \(-t_*\), which is harmless because its symbol is one on the whole orbit. The shift of the \(j\)-th letter is \(-t_*-\sum_{l<j}t_l\). The total added phase exponent, omitting the factor \(i\), is
\[
      -\sum_j\omega_j\Big(t_*+\sum_{l<j}t_l\Big)
            =\sum_l q_l t_l .
\]
It cancels the shifts in all \(2k+1\) filters including the extra unshifted one. The error vector apart from \(e^{-i\alpha\tau}\) depends on the Fourier variables but not on \(\alpha\). The scalar density of \(\tau\) has a common sup bound by convolution with probability densities. The conditional Plancherel step therefore only requires the squared error averaged over the Fourier variables, and the bad part is bounded by a fixed multiple of \(C^{2k}(2k+1)e^{-Ak}\). First take \(A>2\log C+1\), then the simultaneous tolerance small at each fixed \(k\), then \(h\) small on the witnessing sequence. Thus the same lower bound holds simultaneously for the finite family of words. The final supremum is over the norm of the **sum** at a common center, not a sum of independently optimized terms.

These checks leave no identified gap in the horizontal estimate. The uniform integer in (PH1) counts joint frequencies after taking products of independently translated symbols. It is not necessary for every one of those frequencies to survive multiplication of the unshifted marks.

## 2. A rank calculation with truncated polynomial conjugation

Write \(W_s\) for the complex reached vector space through at most \(s\) measured multiplications, \(D_s=\dim W_s\). It contains the constants. Under the stated hypotheses \(D_s\) grows at most polynomially by [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md), and \(W_s\) is a finite sum of spectral subspaces, possibly proper inside each eigenspace. In particular \(L W_s\subset W_s\) and a mark sends \(W_s\) into \(W_{s+1}\). All functions in \(W_s\) are smooth finite spectral sums. Choose any sequence \(s\to\infty\) satisfying
\[
                  D_{s+j}/D_s\longrightarrow1
                        \quad\text{for every fixed } j\ge0 .       \tag{HR1}
\]
Such sequences exist: for each \(l\) there are arbitrarily large \(s\) with \(D_{s+l}/D_s\le1+1/l\), since eventual failure would imply exponential growth.

Let \(u\) be real in the gradient algebra of cost \(a\), \(U=M_u\). Then \(U W_s\subset W_{s+a}\) by the double commutator identity in [SR §4](sumrank.md). Take a square \(N\)-by-\(N\) matrix \(\mathcal D=(D_{ij})\) of scalar differential operators with orders at most \(p_i+q_j\) for nonnegative integers \(p_i,q_j\). Suppose the matrix of symbols of precisely those orders, evaluated at \(du(x)\), is invertible almost everywhere. Then along (HR1)
\[
        \frac{\operatorname{rank}(\mathcal D|_{W_s^{\oplus N}})}
                  {D_s}\longrightarrow N .                       \tag{HR2}
\]
No ellipticity in the other covectors or lower bound on the smallest singular value is required.

**Proof.** Conjugate all entries by \(e^{-tU}D_{ij}e^{tU}\) over the truncated polynomial ring \(\mathbb C[t]/(t^K)\) for fixed \(K>p:=\max p_i+\max q_j\). Before truncation this is a polynomial in \(t\) of degree at most \(p_i+q_j\). Its highest allowed coefficient is multiplication by the specified symbol times \((-i)^{p_i+q_j}\) in the convention \(-i\partial\mapsto\xi\). This follows directly by replacing \(\partial\) by \(\partial+t\,du\). The scalar factors split into row and column factors, preserving almost-everywhere invertibility.

Apply the conjugated matrix to tuples of polynomials with coefficients in \(W_s\) of ordinary degrees below \(K-p\). No term reaches degree \(K\). For a nonzero input \((v_j)\), let \(d_*=\max_j(q_j+\deg v_j)\) over its nonzero components. In row \(i\), the coefficient of \(t^{d_*+p_i}\) is the leading symbol matrix on the vector of coefficients of degrees \(d_*-q_j\), interpreting negative degrees as zero. That vector is nonzero in \(L^2\), so some output coefficient is nonzero. The conjugated matrix is injective on these tuples.

On the other hand, the right truncated exponential takes any such tuple into \(K\) coefficients in \(W_{s+aK}^{\oplus N}\), and the left truncated exponential cannot increase rank. Hence
\[
        (K-p)N D_s\le K\,\operatorname{rank}
                      (\mathcal D|_{W_{s+aK}^{\oplus N}}).
\]
Enlarging the domain added at most \(N(D_{s+aK}-D_s)\) to the rank. First apply (HR1) at fixed \(K\), then let \(K\to\infty\). This proves (HR2).

## 3. Horizontal frequencies force ranks on the actual word filtration

Use \(W_s^\lambda=P_\lambda W_s\). For \(m\ge1\) define the finite count
\[
 C_m(s)=\sum_{\lambda,\mu}
       \max_{A\in\mathcal W_m}
                  \operatorname{rank}\big(P_\mu A|_{W_s^\lambda}\big).
\]
Only source channels in the observed depth-\(s\) span are counted. The targets already lie in \(W_{s+m}^\mu\). The maximum is unchanged by complexification, by the nonzero-minor argument in [RM](review-multiplicities.md).

**Theorem HR.** At every \(x\) and every \(z=(x,du(x))\) with \(u\) in the real gradient algebra,
\[
           |S_m(z)|\le\liminf_{s\to\infty}\frac{C_m(s)}{D_s}
                       \qquad\text{along any sequence (HR1)} .     \tag{HR3}
\]
Here \(S_m\) has the expression and additive meaning of (PH1), not arbitrary order-zero tests. The conclusion also holds all along the corresponding geodesic orbit. If the gradient algebra has full differential rank somewhere, it holds at every phase point by density. In (HR3) it suffices to assume the finite spectral and polynomial growth properties of §2 and finiteness of all the indicated horizontal trigonometric signals.

**Symbols on horizontal graphs.** Put \(p(x,\xi)=|\xi|_x^2/2\) and write \(H_p\) for its Hamiltonian vector field. For any smooth fiber polynomial \(b\),
\[
 (H_pb)(x,du)=
     \Gamma\big(b(\cdot,du),u\big)(x)
       -\frac12\left.\frac{d}{d\tau}
          b\big(x,d(u+\tau\Gamma(u,u))\big)\right|_{\tau=0}.        \tag{HR4}
\]
Indeed the chain rule in the first term produces the Hessian of \(u\) against the Hamiltonian velocity, and the derivative in the second term subtracts precisely that term and the \(\partial_xp\) contribution. Thus every \(H_p^j f\), \(f\in\mathcal A\), evaluated at \(du\), belongs to the gradient algebra. At each induction step the derivative at zero can be implemented by finitely many real evaluations because the dependence on \(\tau\) is polynomial. Products and linear combinations preserve the conclusion.

**One homogeneous symbol detects the joint set.** Fix a nonzero horizontal covector \(z\) and let \(N=|S_m(z)|\). Along \(G^t z\) the ordinary time derivatives of each measured expression isolate its individual exponentials by Vandermonde inversion. Consequently the span of products of derivatives, with total expression cost at most \(m\), contains each exponential in \(S_m(z)\). Select finitely many such products whose union of frequencies is the whole set. A product of time derivatives is the restriction of a homogeneous fiber polynomial \(b=\prod_l H_p^{j_l}f_l\) of degree \(\sum_l j_l\). If this degree is odd, replace \(b\) by \(H_p b\). This preserves every nonzero frequency, and the product rule preserves the cost. Add the constant one for frequency zero. Raise all degrees to a common even degree \(b_0\) by multiplying by powers of \(p\), which is positive and constant on this orbit. A generic linear combination now has exactly the \(N\) frequencies.

This homogeneous symbol is the order-\(b_0\) symbol of a differential operator \(T\) built from mark multiplications and \(L\) with at most \(m\) mark factors in each term. Use \(i[L/2,\cdot]\) for \(H_p\), the double commutator for each gradient product, ordinary composition for products, and \(L/2\) for \(p\). Thus \(T W_s\subset W_{s+m}\); all spectral blocks of \(T\) have representatives in \(\mathcal W_m\) by finite spectral interpolation, with no additional cost for powers of \(L\).

**The Hankel rank.** For \(0\le i,j<N\) take
\[
             D_{ij}=(i_{\mathbb C}\operatorname{ad}_{L/2})^{i+j}T ,
\]
where \(i_{\mathbb C}=\sqrt{-1}\). Its order bound is \(b_0+i+j\). The symbol matrix at \(z\) is the Hankel matrix of derivatives of the chosen signal. Its determinant is nonzero by the Vandermonde factorization with \(N\) distinct frequencies and nonzero amplitudes. On the entire graph of \(du\) that determinant is a complex finite spectral sum by (HR4) and multiplication in the gradient algebra. It is nonzero almost everywhere by the same unique continuation argument as in [V §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_valence.md). Apply (HR2), for example with row weights \(b_0+i\), column weights \(j\).

For each pair \((\mu,\lambda)\) the same operator matrix restricted to input \(W_s^\lambda\) and projected to energy \(\mu\) has entries
\[
          \big(i_{\mathbb C}(\mu-\lambda)/2\big)^{i+j}
                                  P_\mu T|_{W_s^\lambda}.
\]
The numerical factor matrix has rank one, so summing the block ranks bounds the total rank by \(C_m(s)\). This proves (HR3). At zero velocity the observed signals are constant and \(C_m(s)\ge D_s\) by the identity blocks. Translating along the orbit preserves the frequency set. Under full rank at one point, regular points are dense by unique continuation of the Gram determinant. At such points every covector is a differential of a linear combination of gradient expressions. The bound extends by continuity of all finite time-evaluation minors for products of translates, as in (PH1).

## 4. The growth on flat finite quotients is exact even at word depth

In the setting of [QT](quotient-rank.md), work after quotienting the pure translations as there. Let \(F=-F\) be the joint Fourier support including zero, \(a=|G|\) the order of the remaining finite group with faithful linear part, and \(P_F=\operatorname{conv}F\). Use the dual lattice \(\Lambda^*\) with unit fundamental volume for counting. Suppose the reached space is exactly the invariant space. For \(s\ge1\),
\[
  \begin{split}
    D_s&=\frac{|sF|}{a}+O((1+s)^{d-1})
       =\frac{\operatorname{vol}_{\Lambda^*}(P_F)}a s^d
                     +O((1+s)^{d-1}),\\
    \lim_{s\to\infty}\frac{C_m(s)}{D_s}&=|mF| \qquad(m\ge1).
  \end{split}                                                     \tag{HR5}
\]
In particular no choice of an orbit eigenbasis as measured letters is needed for the leading coefficient. The first equality concerns which modes are genuinely preparable by length \(s\), rather than just which modes could occur in their supports.

**Proof.** As in QT every orbit contributes at most one invariant line, and every orbit with trivial stabilizer contributes one. All such free orbits are reached at finite depth individually by projection of the dense algebraic span to each finite eigenspace. Thus \(F\) generates the whole lattice: otherwise a character outside its generated group with trivial stabilizer could never occur. More explicitly every lattice vector is a difference of two points off the finitely many proper fixed subspaces, by translating along a sufficiently generic lattice ray.

All of \(W_s\) is supported in \(sF\), by induction under spectral projections and multiplication. The number of candidate orbit lines there is \(|sF|/a+O((1+s)^{d-1})\), because nontrivial stabilizers lie in those fixed subspaces. We prove that all but \(O((1+s)^{d-1})\) of the lines are actually present in \(W_s\).

For a single addition \(p\to p+f\), all the bad configurations of [QT §4](quotient-rank.md) lie in finitely many proper affine hyperplanes. Use that list for \(m=1\), independent of \(s\). Outside these hyperplanes every active line at \(p\) generates the line at \(p+f\) for any \(f\in F\) in one further multiplication and spectral projection. Indeed choose a mark with nonzero \(f\)-coefficient. The target energy isolates this shift and no other orbit representative cancels it, by the stabilizer and distinct-energy tests of QT.

Here is the elementary path estimate needed to avoid those hyperplanes. Write \(\|y\|_{P_F}\) for the gauge of the symmetric full-dimensional polytope \(P_F\). There is \(C\) such that any two lattice points \(p_0,p\) can be joined by \(F\)-steps of length in steps at most \(\|p-p_0\|_{P_F}+C\), staying within Euclidean distance \(C\) of their segment. Express the displacement as a nonnegative combination of \(F\) of total weight \(\|p-p_0\|_{P_F}\). Round down and represent the bounded lattice remainder with uniformly boundedly many \(F\)-steps. If \(n_f\) are the resulting integer counts, order all occurrences by the parameters \(j/n_f\), \(1\le j\le n_f\), breaking ties arbitrarily. At parameter \(t\) the number of occurrences of each \(f\) already taken differs from \(tn_f\) by at most one, including during a tie. Hence the partial displacement stays within \(\sum_{f\in F}|f|\) of \(t(p-p_0)\). Enlarge \(C\) accordingly.

Write the fixed bad hyperplanes as \(\ell_i(p)=c_i\) with unit linear normals. Remove the slabs \(|\ell_i(p)|\le B\) for a constant \(B>C+\max_i|c_i|\). In each of the finitely many nonempty sign regions outside the slabs choose one fixed lattice point \(p_0\), ignoring regions with no lattice points. Its orbit line is reachable at a fixed finite depth. Any segment from this point to a target in the same region stays on the same side of each slab. The preceding path therefore avoids all bad hyperplanes. It follows that the target line belongs to \(W_{\lceil\|p\|_{P_F}\rceil+C'}\) for one integer \(C'\) independent of the target. The slab points inside \(sP_F\) number \(O((1+s)^{d-1})\) by packing. The remaining points of \(sF\) not covered by this argument at depth \(s\) are contained in a boundary layer of bounded width in \(sP_F\), with the same bound. This proves the first equality. The same rounding argument sandwiches \(sF\) between the lattice points of \((s-C)P_F\) and \(sP_F\) for large \(s\); lattice cells meeting the boundary contribute \(O(s^{d-1})\), giving the volume formula.

For the second assertion every possible source orbit in \(sF\) contributes at most \(|mF|\) possible target lines over all energies by QT. Even on a proper initial subspace this bounds the corresponding sum of maximal ranks by the count of available entries. Conversely each individually prepared orbit line satisfying the depth-\(m\) goodness tests of QT supplies all \(|mF|\) targets, independently of the other good columns within each pair of energies. At most \(O(|mF|^2(1+s)^{d-1})\) additional source points fail these tests by the same hyperplane count. Thus
\[
      \left|C_m(s)-|mF|D_s\right|
                 \le C'' |mF|^3(1+s)^{d-1}.
\]
This proves (HR5) and relative convergence even for \(m=o(s^{1/(2d)})\). For a velocity separating the lattice frequencies, (HR3) is therefore an equality for the original mark sumset. Gradient products cannot enlarge this sumset on a flat torus because the metric has constant coefficients and differentiation leaves character supports unchanged.

The role of the filtration is important off the flat examples. In general (HR3) is an intrinsic lower bound. A bound on \(C_m(s)\) by a fixed multiple of \(D_s\) does not follow just by replacing the reached multiplicities in (RM2) by their depth-\(s\) parts. A depth-\(s\) component within an energy need not reduce the short spectral products.
