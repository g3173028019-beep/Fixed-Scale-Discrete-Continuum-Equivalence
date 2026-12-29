# A quantitative obstruction to moving finite alphabets

The bounded pieces in [SCL](focus_review_collapse.md) exclude a single fixed finite alphabet of transition probabilities. This note permits the alphabet to be chosen **after seeing each ball**, with completely arbitrary real or complex entries. The count here uses the observed phase together with the transition. The proof eliminates the unknown values across scales by successively replacing commuting scalar parameters by commuting polynomial matrices.

## 1. Statement

Use the compact-error signed-phase comparison of [SC](focus_collapse.md), with \(m=3d+1\) and uniform graph volume \(V(R)\le C(1+R)^m\). Fix one signed basis phase \(g\) and write \(\eta=e^{-Q(\nu)}\in(0,1)\) for its smooth multiplier. Use probability coordinates. Either of the following two definitions of the local list at \(y\) works.

* Take \(g(y),\overline{g(y)}\) and all nonzero transition probabilities in the row at \(y\).
* Take the entries of the three rows of \(P,PM_g,PM_{\bar g}\) at the neighbors of \(y\), including the site itself when there is a loop.

Zero entries may be supplied free of charge. Each list has bounded length and is determined by the marked one-step neighborhood. A local pattern here records the listed data with arbitrary permutation of the neighbors allowed, retaining the triples in the second convention.

**Theorem EC.** There are constants \(c,C_1>0\) and integers \(T_L\le \exp(\exp(C_1(L+1)))\) for \(L\ge0\) with the following property. At every sufficiently large integer \(R\), choose one root \(x_R\) off any prescribed finite set. Simultaneously for every \(L\) with \(T_L\le R\) and every set \(\mathcal S\subset\mathbb C\) of at most \(L\) numbers,
\[
 \#\{y\in B_R(x_R):\text{the list at }y
                         \text{ is not contained in }\mathcal S\cup\{0\}\}
                         \ \ge\ c R^m/T_L .                    \tag{EC1}
\]
The root can be common to the two conventions and all signed basis directions. In particular the ball has at least \(c'\log\log R\) distinct local patterns for all sufficiently large \(R\). For each fixed \(L\), no \(L\) patterns cover all but a vanishing fraction of the sites of these balls. The pattern values may vary with the ball and need no expression in a fixed field.

For the count of patterns, a union of \(L\) patterns uses at most \(C_\Delta L\) distinct scalars, where \(\Delta\) is the degree bound. Apply (EC1) with this enlarged budget. Taking \(L=\lfloor c'\log\log R\rfloor\) with \(c'\) sufficiently small gives the assertion about the cardinality. The rest of the proof establishes (EC1).

## 2. Many centers for all the smaller scales

Write \(\mathcal A_t\) for the span of the formal monomials with \(|b|,\|v\|_\infty\le t,\ \|w\|_\infty\le t^2\) in the twisted algebra of [TA](focus_torus_algebra.md). For positive integers \(s,t\),
\[
    \mathcal A_s\mathcal A_t\subseteq\mathcal A_{s+t},\qquad
    d_t=\dim \mathcal A_t=(2t+1)^{d+1}(2t^2+1)^d.
\]
The first inclusion follows from the cross term \(b'v\) in the group law. Nonzero polynomials multiply injectively on either side by the bi-invariant leading order. The independent-root assertion of [KF](../dimensions_20261227/kernel_freedom.md) holds for every finite box chosen in advance.

Call a site free through \(R\) if \(a\mapsto a h_y\) is injective on \(\mathcal A_R\), using the unrestricted sequence space of KF. We can arrange
\[
       \#\{y\in B_{\lfloor R/4\rfloor}(x_R):
                         y\text{ free through }R\}\ge c_0 R^m. \tag{EC2}
\]
Here is a finite proof. Let \(N\) be an integer upper bound for this ball size given by the volume estimate. Choose \(u\ge R\) so large that
\[
              N(d_{u+R}-d_u)<d_{u+R}.
\]
For example \(u=\lceil C_d (N+1)R\rceil\) works by the explicit formula. Choose \(x_R\) free through \(u+2R\) by KF. For each site in the smaller ball failing the test at \(R\) there is a nonzero annihilator \(p_y\in\mathcal A_R\). Inside \(\mathcal A_{u+R}\), the left-multiple spaces \(\mathcal A_u p_y\) have codimension \(d_{u+R}-d_u\). Their intersection contains a common nonzero \(p\), which kills all the failing rows. If there are no failing rows take \(p=1\).

There are at least \(c_0 R^m\) distinct forward labels of length at most \(\lfloor R/4\rfloor\) by (CE5) of [CE](compact_equality.md). Their monomials lie in \(\mathcal A_R\), and their values on \(h_{x_R}\) lie in the span of the smaller ball's rows. Applying \(p\) keeps these vectors independent by the domain property and the choice of the root. Only rows free through \(R\) contribute to that image. This proves (EC2). Each of these centers has reached rank \(D(B_j(y))\ge c_2 j^m\) for every sufficiently large \(j\le R\), by the same forward labels. The constants depend only on the fixed data.

## 3. The family of finite polynomials

For positive integers \(k\) put
\[
                     M_k=(4k^3+2k)/3 .
\]
Fix a cutoff \(K\ge2\), and suppose \(R\ge 8 A K\), for a sufficiently large fixed integer \(A\). Suppose the number of exceptional sites in (EC1) is at most \(c_3 R^m/K\). For each \(2\le k\le K\) separately, some free center from (EC2) has at most \((Ak)^{m-1}\) exceptional sites in \(B_{2Ak}(y)\). Indeed the average count over these centers is at most
\[
                \frac{c_3 R^m}{K}\,
                 \frac{C(1+2Ak)^m}{c_0R^m}\le (Ak)^{m-1}
\]
if \(c_3\) is sufficiently small after \(A\) is fixed. These balls lie in \(B_R(x_R)\). The centers may differ because the allowed scalar list is common.

Take \(s\in[Ak,2Ak]\) with inner boundary at most \(C'(Ak)^{m-1}\), by summing the inner shells. Remove the exceptional sites from \(B_s(y)\) and call the result \(S_k\). The reached rank decreases by at most the number removed. The new inner boundary increases by at most \(\Delta\) times that number. Hence with \(D=D(S_k)\), \(e=e_1(S_k)\) the bounds
\[
      |S_k|\le C_A k^m,\qquad
             l_k=D-(8k+2)e\ge c_A k^m                         \tag{EC3}
\]
hold on choosing \(A\) sufficiently large. The constants in the two bounds for the losses before multiplying by \(8k+2\) are independent of \(A\).

Use the pencil of [SCA](focus_collapse.md) on this finite set. The word with signed letters \(+^k,-^{2k},+^k\) has heat action \(\eta^{M_k}K_{\rm heat}^{4k}\). Replacing each step by the principal compression \(B=P_{S_k S_k}\) gives the phase product \(C_k\). At \(z_0=\eta^{M_k}\) the difference \(C_k-z_0 B^{4k}\) on the reached restrictions has rank at most \(8ke\), by telescoping the one-boundary errors in the two products. On a subspace of dimension at least \(D-2e\), \(B\) is injective with values in the reached restrictions, by (SC2). Thus \((C_k-zB^{4k})B\) at \(z_0\) loses at least \(l_k\) ranks from its maximum \(t=\operatorname{rank}B\). The maximum follows since the leading coefficient has rank \(t\) by reversible similarity, and the common kernel contains \(\ker B\). Every \(t\)-minor vanishes to order at least \(l_k\) there. A term of lower order in its determinant would contain more than \(t-l_k\) constant columns.

List the allowed numbers as a tuple \(a\in\mathbb C^L\), padding by zeros. Choosing a nonzero \(t\)-minor and replacing the allowed numbers by variables gives an integer polynomial \(p_k(z,X)\) such that
\[
 \begin{gathered}
      0\ne p_k(z,a),\qquad (z-\eta^{M_k})^{l_k}\mid p_k(z,a),\\
      \deg_z p_k\le C k^m,\qquad
      \deg_X p_k+\log\|p_k\|_1\le C k^{m+1}.                 \tag{EC4}
 \end{gathered}
\]
Here \(\|\,\|_1\) is the sum of absolute integer coefficients, and \(\deg_X\) is total degree in the parameters. The matrices in probability coordinates need no mass parameters. In the first list convention use \(B\) and the restricted phase diagonals, and in the second use the restricted marked steps directly. In either convention a length-\(4k\) product has polynomial entries of degree \(O(k)\) and coefficient norm at most \((1+\Delta)^{O(k)}\) by counting paths. Expansion of a \(t\)-minor costs an extra factor at most \(t!\), whose logarithm is \(O(k^m\log(2k))\). These bounds are uniform in \(L\) and the parameter values. The polynomials themselves can be unrelated at different scales.

## 4. A uniform elimination lemma

**Lemma.** Fix \(0<\eta<1\), \(m\), and the positive constants in (EC3)–(EC4). If (EC4) with \(l_k\ge c k^m\) holds for \(2\le k\le K\) at one tuple \(a\in\mathbb C^L\), then
\[
                          K<\exp(\exp(C_4(L+1))) .             \tag{EC5}
\]
Neither the tuple nor its algebraic dependencies are prescribed.

**Proof.** Write \(F=\mathbb Q(\eta)\). Polynomial bounds on an element of \(F[u_1,\ldots,u_j]\) will be given by an integer representative in variables \(E,u\) before setting \(E=\eta\). Complexity at most \(H\ge2\) means total degree at most \(H\) and coefficient norm at most \(e^H\). The same convention is used with additional variables such as \(z\). For zero take the zero representative. These are upper bounds on some representative, so no reductions modulo relations satisfied by \(\eta\) are needed. Degrees add as upper bounds in products, and coefficient norms are submultiplicative.

At a stage with \(j\) free variables \(u=(u_1,\ldots,u_j)\), keep commuting \(D\times D\) matrices
\[
                B_0(u), B_1(u),\ldots,B_L(u)
                        \quad\text{over }F[u].
\]
Their entries have complexity at most \(H\), and \(1\le D\le H\). At particular values \(u=u_*\) these matrices have a common nonzero right eigenvector with eigenvalues
\[
                       \delta,\ \delta a_1,\ldots,\delta a_L,
                                      \qquad \delta\ne0 .      \tag{EC6}
\]
Initially take \(j=L,\ D=1,\ B_0=1,\ B_i=u_i,\ u_*=a\). A fixed \(H_0\ge2\) suffices. No bound on \(u_*\) or \(\delta\) is used. The common nonzero scaling permits polynomial substitutions throughout the proof.

Choose \(k=\lceil C_5 H\rceil\) with \(C_5\) a sufficiently large fixed constant. Suppose the test (EC4) is available for this \(k\). Homogenize \(p_k\) in \(X\) with an extra variable \(X_0\) to total degree \(\deg_X p_k\). Evaluate this homogenization at the commuting matrices to get a matrix polynomial \(P(z)\) over \(F[u]\). On the vector of (EC6) at \(u_*\) it acts by \(\delta^{\deg_X p_k} p_k(z,a)\). Choose a coefficient matrix \(A\) of \(P(z)\) whose eigenvalue on this vector is nonzero. Put
\[
      Q_i=[w^i]P(\eta^{M_k}+w),\quad 0\le i<l_k,\qquad
                Q=\begin{pmatrix}Q_0\\ \vdots\\Q_{l_k-1}\end{pmatrix}.
\]
All coefficient matrices commute. The vector of (EC6) lies in \(\ker Q(u_*)\) and is not killed by \(A(u_*)^D\).

### The generic rank constraint

Over the rational function field \(F(u)\) we claim
\[
                              \ker Q\subseteq\ker A^D .          \tag{EC7}
\]
Otherwise \(\ker Q\) is invariant under all the coefficient matrices of \(P\), and \(A\) on it has a nonzero eigenvalue over an algebraic closure. Indeed a nilpotent on a space of dimension at most \(D\) has zero \(D\)-th power. On the corresponding eigenspace in \(\ker Q\) choose a common eigenvector of the other commuting matrices by successive invariant eigenspace restrictions. It gives a nonzero scalar eigenpolynomial \(p(z)\) of \(P(z)\) with \((z-\eta^{M_k})^{l_k}\mid p(z)\).

Form \(\det(wI-P(z))\) and take the coefficient \(b(z,u)\) of its **lowest nonzero power of \(w\)** over \(F(u)[z]\). This is a nonzero member of \(F[u,z]\). In a basis starting with the common eigenvector the determinant has a factor \(w-p(z)\). Since \(p(z)\ne0\), the selected coefficient is divisible by \(p(z)\) over the algebraic closure of \(F(u)\). In particular
\[
                          (z-\eta^{M_k})^{l_k}\mid b(z,u)
                                  \quad\text{in }F[u,z].      \tag{EC8}
\]
The last assertion follows by monic division in \(z\). This coefficient choice allows other joint eigenvectors on which the entire polynomial vanishes. Using \(\det P(z)\) alone would be insufficient.

Each entry of \(P(z)\) has complexity at most \(C H k^{m+1}\). Indeed for a monomial of degree \(h\) the matrix products cost at most \(D^h\) summands of coefficient norm at most \(e^{Hh}\), and the total coefficients of the input polynomial are bounded by (EC4). The characteristic determinant therefore gives a representative of \(b\) of complexity at most \(C H^2 k^{m+1}\). The factor \(D!\) costs only \(D\log D\) in logarithmic size. Crucially these bounds use \(P\), before the substitution of \(\eta^{M_k}\).

For transcendental \(\eta\), (EC8) holds in the polynomial ring with \(\eta\) as a variable by monic division. The degree in \(\eta\) of the nonzero product is at least \(l_k M_k\). For algebraic \(\eta\), extract a nonzero coefficient in \(u\) of \(b(z,u)\), which retains the same divisor since it is independent of \(u\). Remove any power of \(z\) from this coefficient polynomial. With \(H'=C H^2 k^{m+1}\), multiplying by \(d^{\lceil H'\rceil}\) for a fixed positive integer \(d\) making \(d\eta\) integral gives algebraic integer coefficients. Their sum of moduli under each embedding of \(F\) is at most \(e^{C_\eta H'}\) by the integer representative bound. The nonzero constant coefficient has modulus at least \(e^{-C'_\eta H'}\) by its integer field norm. Divide by
\[
                 \left(\frac{z-\eta^{M_k}}{1-\eta^{M_k}z}\right)^{l_k}.
\]
The quotient is holomorphic in the unit disk with unchanged boundary modulus. The maximum principle at zero gives \(l_k M_k\log(1/\eta)\le C''_\eta H'\).

Thus in either case \(c k^{m+3}\le l_k M_k\le C_\eta H^2 k^{m+1}\), contrary to the choice of \(C_5\). This proves (EC7). The constants here depend only on the fixed data, independently of the stage, the number of variables, and the chosen representations of the tuple.

### Dropping one variable

Let \(\rho\) be the rank of \(Q\) over \(F(u)\). By (EC7) adjoining the rows of \(A^D\) leaves that rank unchanged. All larger minors vanish identically and thus also at \(u_*\). At \(u_*\), adjoining these rows **strictly raises** the rank by the witness (EC6). Hence \(Q(u_*)\) has rank less than \(\rho\), and a nonzero \(\rho\)-minor \(f(u)\) of \(Q\) vanishes at \(u_*\). In particular \(j=0\) is impossible.

The matrices \(Q_i\) have entries of complexity at most \(C H k^{m+3}\). Substitution in \(z\) increases the parameter degree by at most \(M_k\deg_z P\), and the binomial coefficients cost at most \(2^{\deg_z P}\) in norm. Since \(\rho\le D\), \(f\) has complexity at most \(C H^2 k^{m+3}\le H^{C_6}\), adjusting a fixed exponent for all \(H\ge2\). The number of rows in the stack has no effect on the size of a single selected minor.

Choose a variable \(v\) and a relation
\[
          c_0(u')+c_1(u')v+\cdots+c_e(u')v^e=0
            \quad\text{at }(u'_*,v_*),\qquad
                     e\ge1,\quad c_e(u'_*)\ne0,                \tag{EC9}
\]
where \(u'\) consists of the other \(j-1\) variables and the coefficient complexities and \(e\) are at most \(H^{C_6}\). To see this, view \(f\) as univariate in a variable on which it depends. If all its coefficients vanish at the remaining specified values, repeat on a formally nonzero coefficient, leaving the unused variables free. This must terminate since a nonzero constant cannot vanish. Once the specialized polynomial is nonzero it has positive degree because it vanishes at the specified root. Discard higher coefficients specializing to zero. This gives (EC9).

Over \(F(u')\) take the \(e\times e\) companion matrix \(C\) with ones just above the diagonal and last row \((-c_0,\ldots,-c_{e-1})/c_e\). At \(u'_*\) the column \((1,v_*,\ldots,v_*^{e-1})^{\mathsf t}\) is an eigenvector at \(v_*\). Replace each scalar polynomial entry of each \(B_i\) by its value at \(v=C\), with the other variables acting by scalar matrices. Multiply **all** the resulting matrices, including that for \(i=0\), by \(c_e^{\lceil H\rceil}\). This clears the denominators, preserves commutation, and preserves (EC6) with nonzero scale \(\delta c_e(u'_*)^{\lceil H\rceil}\) and the tensor product eigenvector. No choice of a global branch of a polynomial root is needed.

The new matrix size is \(De\), and the new entries have complexity at most \(H^{C_7}\) for a fixed \(C_7\). Indeed the entries of \(c_e C\) have complexity \(O(H^{C_6})\). For each old coefficient of \(v^a\) use \((c_e C)^a c_e^{\lceil H\rceil-a}\), costing \(O(H(H^{C_6}+\log(2e)))\) in degree and log norm, with at most \(\lceil H\rceil+1\) such terms. This completes the step with one fewer free variable.

Use \(H_{i+1}=H_i^{C_7}\) with an integer \(C_7\ge2\) chosen large enough to cover all losses. If \(K\ge\lceil C_5 H_L\rceil\), all \(L\) eliminations and the final impossible test with zero free variables are available. Since \(H_L=H_0^{C_7^L}\), this proves (EC5). \(\square\)

## 5. Conclusion and row complexity

Choose \(K=\lceil C_5 H_L\rceil\) from the lemma and \(T_L=8AK\), increasing the double exponential constant to absorb integer roundings. For \(R\ge T_L\), at most \(c_3 R^m/K\) exceptional sites would produce (EC4) for every required \(k\), a contradiction. This proves (EC1), with constants taken uniformly over the finite set of phases and both list conventions.

Two variants give individual row costs. Allow expressions \(A(a)/D(a)\) in \(L\) common parameters, with integer polynomials of degree at most \(h\ge1\), coefficient norm at most \(e^h\), and nonzero evaluated denominator. A row is exceptional if any entry of its local list lacks such an expression.

For each \(S_k\) of good sites, (EC4) now holds with \(C h k^{m+1}\) in the last bound. Indeed write the pencil in block form
\[
          [I\ I]\operatorname{diag}(C_k,B^{4k})
                             \binom{I}{-zI}B .
\]
Expand its minor by successive intermediate minors in every elementary layer as in [the SCA cost audit](focus_review_cost.md). Each transition layer uses a given site row at most twice and each phase layer uses it once. Thus \(12k+1\) occurrences per site suffice, also when using the marked steps directly. Clear the product of all denominators at each site to that power. Each occurrence now uses its own numerator times complementary denominators, with unused slots padded by the denominator product. There are \(\exp(O(k|S_k|))\) intermediate index and permutation choices by bounded row support. Hence the resulting polynomial has the stated bound. Its evaluated multiplicity and nonvanishing are unchanged.

* **Parameters varying with the ball.** Start the elimination with \(H_0\ge\max(2,h)\) of order \(1+h\), and use \(k=\lceil C_5 H^2\rceil\). The complexity bound for \(b\) becomes \(C h H^2 k^{m+1}\). The required contradiction follows from \(k^2>C_\eta h H^2\), and all remaining losses are still bounded by a fixed power of \(H\). Thus (EC1) holds with \(T_{L,h}\le(C(1+h))^{C^{L+1}}\) for a fixed \(C>1\). For each fixed \(L\) and \(0<\theta<1\), some \(\alpha>0\) therefore forces at least \(cR^{m-\theta}\) exceptional rows at cost threshold \(h=\lfloor R^\alpha\rfloor\), for every moving choice of those \(L\) parameters.
* **One fixed tuple for all balls.** The arithmetic argument of [SCA](focus_collapse.md) applies directly to this modified polynomial over the fixed field generated by the tuple and \(\eta\). More explicitly, the regular representation over a transcendence basis with \(\eta\) included if transcendental, or over \(\mathbb Q(\eta)\) with the other basis variables if algebraic, has a fixed matrix size and fixed generator denominators. Clearing those denominators to power \(O(h k^{m+1})\) gives a nonzero polynomial entry of that order of complexity, retaining the scalar root and its multiplicity. The degree or field-norm argument of Section 4 gives \(k^2\le C_a h\). Taking one test at \(k=\lceil C'_a\sqrt h\rceil\) with \(C'_a\) sufficiently large proves
\[
       \#\{\text{exceptional rows in }B_R(x_R)\}
                         \ \ge\ c_a R^m/\sqrt h
                   \qquad (1\le h\le c'_a R^2).
\]
This last assertion follows from the same averaging over free centers, taking \(K=k\). The root is common to all thresholds.

All these conclusions measure patterns or costs on a fixed one-step neighborhood. They do not give the moving-alphabet estimate for **unmarked transition rows alone** when the phase values are unrestricted. For that narrower observable [SCL](focus_review_collapse.md) still excludes every globally fixed finite alphabet.
