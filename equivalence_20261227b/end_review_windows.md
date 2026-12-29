# Review of EW and a moving-alphabet obstruction

I find [EW and EWA](end_windows.md) valid, including the statement for an indefinite reversible step. A transfer to fixed-size pieces does cost order \(L\) times the discarded fraction for \(L\) windows. There is a way to keep \(L\) under control for a common moving transition alphabet. Use a single nearest algebraic root and the sum of the orders of the nonzero eigenvalues of each piece. The number of windows needed for most of the eigenvalues is then bounded **before** choosing the piece size. This excludes, in particular, a two-value moving alphabet with arbitrary real values depending on the test ball. A variant works for a common algebraic curve. The estimates concern the actual probabilities in the graph, with no model reduction of the Fourier rows.

## 1. Audit of the dispersion proof

Write \(a=Q(\nu)>0\). For the ordered pairs of equal sum the terms linear in frequency cancel. The difference of the squared shift indices is
\[
 i^2+j^2-l^2-h^2=2(l-i)(j-l)>0\qquad(i<l<h<j,\ i+j=l+h).
\]
Thus the suppression in (EW2) has the stated sign. Each of \(H B_i-K_i H\) has rank at most \((12ki+2)e\) by telescoping (SC3). A product of two costs the sum of the two ranks and a difference costs at most the sum of the two product ranks. The injectivity of \(H\) gives (EW3) independently of both the suppression factor and the singular values of \(H\). Rational resolvents introduce only a fixed rank multiple since inverses are used on invertible denominators and the commutator formula is exact.

The filter is real and nonnegative on the whole line. Its lower bound \(1/4\) includes both endpoints, even when \(W=0\). Moving the factors to the specified order and using (EW2) yields a norm upper bound
\[
 e^{-2ak^2(l-i)(j-l)+2W}\le e^{-(l-i)(j-l)}
\]
for the last product, since \((l-i)(j-l)\ge1\). The trace comparison uses the first and last products only. Their difference has norm at most two and the specified small rank even if individual intermediate products have large norms.

For each fixed sum, there are \(O(N)\) pairs. The diagonal Hilbert–Schmidt terms cost at most \(DN\), and for each first pair the exponential trace terms sum to \(O(D)\). There are \(O(N^2)\) rank errors, each \(O(kNe)\). Consequently the estimate of \(\operatorname{tr}(Y_s^*Y_s)\) is correct. Trace Cauchy–Schwarz, first on \(Y_s\) and then on the common positive sum, gives
\[
     \mu^2\le C\left(N^{-1/2}+\sqrt{kNe/D}\right).
\]
The chosen \(N\) gives the eighth-root exponent, and the infinite-\(N\) argument at \(e=0\) is valid. No sign assumption on \(B\) enters.

For the final transfer, the off-diagonal block of \(P_{SS}\) with respect to \(F\oplus F^\perp\) has rank at most \(e\) in each direction by the interior agreement in SC. The resulting perturbation rank is at most \(2e\). The positive and negative parts of (EW5) occupy at most \(2(L+1)\) intervals in total. Two independent cut counts per interval cost at most \(8(L+1)e\) altogether. Included, excluded, and coincident endpoints are allowed by using the corresponding weak or strict cut. This bound is \(o(R^m)\) in the indicated range of \(L\). The complementary block can only add to the count. Thus the count really is for nonzero absolute eigenvalues of the **actual principal matrix**.

## 2. Moving probabilities at a critical ball

Keep the critical balls \(S=S_R\) of EWA, with \(|S|\le C_0 R^m\). All constants below can depend on the fixed comparison data. The rows in this statement are probability-coordinate rows of \(P\), with degree bounded by \(\Delta\), including any loops. If a real number is written as a rational function in a real parameter \(t\), its degree and logarithmic height here refer to a chosen representation \(p(t)/q(t)\) with integer polynomials of degrees at most \(D\), \(q(t)\ne0\), and absolute coefficients at most \(e^h\). The parameters \(D,h\) are at least one. An identically zero entry can use the constant zero expression.

**Theorem MAW.** There are \(c_*,c^*>0\) such that for every sufficiently large \(R\), any integer \(D\ge1\) and \(h\ge1\) satisfying
\[
       D^{19}\big(D\log(2+D)\big)^{4m}
                            (h+\log(2+D))\ \le\ c_* R^2,         \tag{W1}
\]
and **every** real parameter \(t\), at least \(c^*R^m/D\) rows of \(P_{SS}\) have an entry admitting no such representation at \(t\). The expressions are free to vary between entries. Both \(t\) and the expressions may be chosen after seeing \(S\).

In particular for **fixed** \(D\), even after giving all rows a common arbitrary real parameter, at least \(c_D R^m\) rows require logarithmic height at least \(c_D R^2\) or degree exceeding \(D\). In dimension four the power condition has the form \(D^{71}(\log(2+D))^{52}(h+\log(2+D))\le c_* R^2\). The powers in (W1) are only sufficient for this obstruction.

A moving alphabet with at most two nonzero real probabilities on the ball is excluded. Indeed an interior row has sum one. If it uses both positive values, the row count equation expresses one value affinely in terms of the other with bounded rational coefficients. If it uses just one, that one is the reciprocal of a bounded integer and the other value is free. The same proof works if all but a sufficiently small fixed fraction of rows use this alphabet. More generally for a bounded number of probability values, if the interior row-count vectors of the proposed alphabet have rank at least the alphabet size minus one, the stochastic equations express all probabilities by affine functions of one value, with coefficient heights bounded in terms of the alphabet size and degree. This supplies the needed common parameter. No such reduction of a completely unconstrained larger alphabet is assumed.

## 3. Concentrating most eigenvalues of polynomially parametrized pieces

Consider any collection of disjoint principal pieces \(A\subset S\) of cardinality \(b\le M\) whose entries admit the expressions in Section 2 with the same \(t\). We may take \(|t|\le1\) by replacing a parameter of modulus greater than one by its reciprocal and reversing both polynomials after padding their degrees to \(D\). They then represent the same values with the same bounds.

Write \(P_A=P_{AA}\) in probability coordinates. It is similar to a Hermitian contraction at the actual parameter. For its nonzero eigenvalues in decreasing absolute order \(s_1\ge\cdots\ge s_r>0\), meaning \(s_i=|\lambda_i|\), write
\[
       \det(I+zP_A^2)=\sum_{j=0}^b c_j z^j,\qquad
       \prod_{i=1}^j s_i^2\le c_j\le
                        2^b\prod_{i=1}^j s_i^2\quad(0\le j\le r).
                                                               \tag{W2}
\]
This uses the squared **eigenvalues** of the actual reversible matrix and does not take the singular values of a nonsymmetric probability-coordinate matrix. Negative eigenvalues and arbitrary kernels are allowed.

Use the polynomial block determinant
\[
               \det\begin{pmatrix} I&-P_A\\ zP_A&I\end{pmatrix}
                                  =\det(I+zP_A^2).
\]
For each row clear the product of the denominators on its nonzero entries in each block copy of that row. Then \(c_j=q_j(t)/q_0(t)\) for integer polynomials with
\[
 \deg q_j\le 2b\Delta D,\qquad
         \log^+\max|\operatorname{coeff}q_j|
                    \le C_\Delta b(h+\log(2+D)).
                                                               \tag{W3}
\]
For the second estimate each row has polynomial coefficient absolute sum, summed over all its entries, at most \((1+\Delta)((D+1)e^h)^\Delta\). The product of these row bounds controls the entire determinant by expansion. In (W2) the evaluated \(q_j\) are nonzero through \(j=r\).

Put \(n_0=2M\Delta D\), \(H=C_\Delta M(h+\log(2+D))\), with the constant enlarged so that \(H\ge1\). Uniformly for **all** the resulting nonzero integer polynomials of degree at most \(n_0\) and height at most \(e^H\), distinct complex roots are separated by at least
\[
                             \exp(-C n_0^2 H).                   \tag{W4}
\]
Indeed all conjugates of each root are bounded by \(1+e^H\) by the elementary polynomial root bound. Multiplying the root by the leading coefficient gives an algebraic integer, by rewriting its equation as a monic equation. For roots from two polynomials the product of the two leading coefficients times their nonzero difference is therefore a nonzero algebraic integer of degree at most \(n_0^2\). Its other conjugates have magnitude at most \(e^{C H}\), and its norm has absolute value at least one. This proves (W4) also for distinct roots of the same polynomial.

Thus at most one distinct root \(\alpha\) anywhere in the collection through the nonzero coefficients can lie within one third of the separation bound of the common parameter. If there is no such root, put \(T=0\), and \(m_j=0\). Otherwise set \(T=-\log|t-\alpha|>0\), and let \(m_j\) be its multiplicity in the piece's polynomial \(q_j\). The root cannot equal \(t\) since only polynomials with nonzero evaluated values are used. From factorization and the upper and lower bounds for all other root distances,
\[
                   \log|q_j(t)|=-m_j T+O(n_0^3 H).
\]
It is essential that the same \(T\) works across all pieces. In particular with \(L_j=\sum_{i=1}^j -2\log s_i\) and \(L_0=0\), (W2) gives
\[
                 |L_j-(m_j-m_0)T|\le C n_0^3 H .
\]
The sequence \(L_j\) is nondecreasing because \(|\lambda_i|\le1\). Replace \(m_j-m_0\) by
\(p_j=\max_{0\le a\le j}(m_a-m_0)\). This does not increase the error bound, since the running maximum preserves uniform approximation to a nondecreasing sequence. Consequently
\[
     |-2\log s_j-(p_j-p_{j-1})T|\le C' n_0^3H,\qquad
              0=p_0\le p_1\le\cdots\le p_r\le 2b\Delta D .
                                                               \tag{W5}
\]
The monotone replacement avoids any separation assumption between the estimated scales.

For any integer \(K\ge1\) at most \(2b\Delta D/K\) indices in this piece can have \(p_j-p_{j-1}>K\). All the other nonzero absolute eigenvalues, across **every** piece, lie in one common list of \(K+1\) logarithmic windows of width at most
\[
            W=C'' n_0^3 H
                  \le C_\Delta' D^3 M^4(h+\log(2+D)),            \tag{W6}
\]
centered in logarithmic coordinates at \(-uT/2\) for \(u=0,\ldots,K\). Enlarging the absolute constant covers both ends of (W5). The bound on the **number** of windows containing most of the mass does not use \(M\).

## 4. Balancing the boundary and the moving windows

Fix \(K=\lceil C_1 D\rceil\) first, taking \(C_1\) so large that the bound \(2\Delta D|S|/K\) is at most one quarter of the \(c R^m\) in EWA. Suppose fewer than \(c^* R^m/D\) rows fail the claimed common parameter bounds. Remove those sites. On the remaining induced graph, use the greedy deletion of [SCL](focus_review_collapse.md) with sphere fraction \(\eta=\eta_0/D\) for a sufficiently small fixed \(\eta_0>0\). In detail, find a ball whose next sphere has size at most \(\eta\) times its size. Keep the ball as a piece, remove both ball and sphere, discard the sphere, and iterate. No edge joins different retained pieces. The radius needed is at most \(C_2 D\log(2+D)\), since otherwise the sizes grow as \((1+\eta)^j\) beyond the uniform polynomial upper bound at that radius. Here \(C_2\) is chosen after \(\eta_0\), independently of \(D\). Thus every piece has size at most
\[
                       M=C_3(D\log(2+D))^m .
\]
The total number of sites discarded, including the initial exceptional rows, is at most \((c^*+C_0\eta_0)R^m/D\).

Use (W5)–(W6) on the retained pieces. Put their direct sum into the original counting-coordinate space by padding zeros at discarded sites. It differs from the actual \(P_{SS}\) by rank at most twice the number of discarded sites since the difference is supported in those rows and columns. For the set \((0,\tau]\) of absolute values excluding the \(K+1\) windows, \(\tau\) as in EWA, the loss in counting is at most \(8(K+2)\) times the discarded count by the signed-interval argument. Take \(c^*,\eta_0\) small enough after \(C_1\) to make this at most another quarter of the EWA lower count.

Finally choose \(c_*\) in (W1) sufficiently small after these choices. By (W6) it ensures
\[
               (K+1)^8(1+\sqrt W)\le c_{\rm EWA}^{\,8} R
\]
for the window allowance constant in EWA. Hence the actual compression has at least \(c R^m\) nonzero absolute eigenvalues in the tested complement, whereas the retained pieces have at most \(cR^m/4\) there and the count discrepancy is at most \(cR^m/4\). This contradiction proves MAW. \(\square\)

For fixed degree \(D\) the admissible pieces here have a fixed size bound, even when the coefficients vary with every entry and every radius. The estimate also explains the order of the choices. Counting all algebraic roots or all possible spectra of the pieces would introduce a dependence on \(M\) too early. The single common parameter and the sum of the **integer increments** in (W5) avoid that circularity.

## 5. Extension to a common algebraic curve

There is a qualitative fixed-complexity extension, useful when probabilities are recovered only as algebraic functions of a moving parameter.

**Corollary MAC.** Fix integers \(D,d_0\ge1\). Allow both a common \(t\in\mathbb R\) and a common real \(u\) satisfying
\[
            F(t,u)=0,\qquad
 F(X,Y)=\sum_{\ell=0}^{d_0} f_\ell(X)Y^\ell ,
 \qquad F(t,Y)\not\equiv0 .
\]
Assume the \(f_\ell\) and the numerators and denominators representing each entry as a rational function in \(t,u\) are integer polynomials of degree at most \(D\) in each variable and logarithmic height at most \(h\). Denominators at the given pair are nonzero. There is \(c>0\) such that for sufficiently large \(R\) and \(1\le h\le c R^2\), at least \(c R^m\) rows of \(P_{SS}\) cannot have all their entries represented in this way. The same \(F,t,u\) must be used for the represented rows but can change between balls. The individual rational expressions may differ freely subject to the bounds.

**Proof.** If necessary invert \(t\) and clear its powers as before so \(|t|\le1\). Truncate \(F\) at the largest \(d\) with \(f_d(t)\ne0\); then \(1\le d\le d_0\). In the present paragraph \(d\) refers to this polynomial degree. The block determinant giving (W3) now produces polynomials \(q_j(X,Y)\) of degree \(O_{D,\Delta}(b)\) in each variable and log height \(O_{D,\Delta}(b h)\). We need a uniform discrete scale for their nonzero values \(z_j=q_j(t,u)\).

Over \(\mathbb Q(X)\) use the \(d\times d\) matrix \(C(X)\) of multiplication by \(Y\) modulo \(F(X,Y)\) in the basis \(1,Y,\ldots,Y^{d-1}\). Its entries have common denominator \(f_d(X)\). At \(X=t\), evaluation at \(u\) defines a nonzero left eigenvector of \(C(t)\) with eigenvalue \(u\), even if a root is repeated. Thus \(z_j\) is a root of
\[
                    \det(Z I-q_j(t,C(t))) .
\]
Before specialization, multiply each matrix row by \(f_d(X)^{\deg_Y q_j}\) to clear denominators. The resulting polynomial in \(Z\) has degree \(d\), with leading coefficient nonzero at \(t\), and has coefficients in \(\mathbb Z[X]\) of degree at most \(C_4 b\) and log height at most \(C_4 b h\), where \(C_4\) depends only on \(D,d_0,\Delta\). To see this bound, each substituted matrix power of degree \(l\) is a sum of at most \(d^l\) products of \(l\) bounded-degree entries after clearing. Pad by the missing powers of \(f_d\), sum the polynomially many coefficients of \(q_j\), and expand the fixed-size determinant. The log cost is linear in \(b h\).

For any fixed piece bound \(M\), apply (W4) and the nearest-root argument to all the nonzero **evaluated coefficients in \(Z\)** of all these equations, throughout all pieces. They have logarithms of their absolute values of the form
\[
                         -n T+O_M(h),\qquad 0\le n\le C_4 b ,
\]
where \(T\ge0\) is common to the whole collection. In an equation for a nonzero \(z_j\) at least two terms are nonzero, and a second-largest term has absolute value at least the largest divided by \(d\), since their sum is zero. Comparing these two terms gives
\[
              \log |z_j|=-v_j T+O_M(h),\qquad
       |v_j|\le C_4 b,\quad v_j\in L^{-1}\mathbb Z,
                       \qquad L=\operatorname{lcm}(1,\ldots,d_0).
\]
In particular the denominator bound is independent of the size of the piece. It comes from the common algebraic extension, even if the degree of the principal characteristic polynomial is large.

Using \(c_j=z_j/z_0\) in (W2) and taking the running maximum of \(L(v_j-v_0)\), starting at zero, gives nondecreasing **integers** \(p_j\) with \(p_r\le 2LC_4 b\), and
\[
             |-2\log s_j-(p_j-p_{j-1})T/L|\le C_M h .
\]
Now choose the number of windows first using \(2LC_4\) in place of \(2\Delta D\). Next choose the fixed discarded fraction, giving a fixed piece size bound \(M\), then the small constant in \(h\le cR^2\). The argument of Section 4 applies without change. \(\square\)

This extension includes moving finite alphabets obtained on bounded-complexity plane algebraic curves with bounded-complexity rational coordinate functions. A finite alphabet consisting of three or more completely free reals need not have such a parametrization. No obstruction to every unconstrained moving alphabet is inferred.

## 6. Limit of the transfer

An absolute transfer for an unbounded number of moving windows to *every* fixed-size piece separately would be impossible because one can choose a window for each of that piece's finitely many nonzero magnitudes. For arbitrary pieces the total count error for a union of intervals cannot in general be made independent of their number by matrix rank alone. For instance let \(A\) be diagonal with \(N\) distinct positive entries less than \(1/2\), and let \(A'=A+vv^*\) with all \(v_i\ne0\) and \(\|v\|<1/2\). Both are positive contractions. No diagonal entry \(a_i\) is an eigenvalue of \(A'\) since evaluating \(\det(zI-A')\) at \(a_i\) gives \(-|v_i|^2\prod_{j\ne i}(a_i-a_j)\ne0\). On the union of \(N\) point windows at those entries, the count difference is \(N\) for rank-one perturbation. The moving-alphabet results use the additional structure of the transition entries.
