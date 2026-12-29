# Polynomial spectra, compact errors and finite differences

## The dimension theorem

On the normalized torus with characters \(\chi_p\), \(p\in\mathbb Z^d\), take a finite nonempty list of operators
\[
 K_j\chi_p=\exp(-P_j(p))\chi_p .
\]
Assume each \(P_j\) is an even real polynomial, zero at zero, positive on nonzero lattice points, with positive definite highest homogeneous part. Degrees may differ. Assume also that
\[
       \sum_{p\in\mathbb Z^d}e^{-P_j(p)/2}\chi_p(\theta)>0
                          \quad\hbox{for all }\theta
 \tag{CS1}
\]
for the construction below. This holds for positive definite quadratic forms by periodizing a Gaussian. For every finite list as above it holds after multiplying the exponents by sufficiently large positive constants, by absolute convergence and dominance of the constant term. The lower bound uses compact signed errors and bounded degree but does not use (CS1).

Take a common finite band containing the unit and the two real components of each basis phase. It equals the complete spectral subspace through the specified cutoff of each \(K_j\). Require equality of every stationary scalar word of every length in this one band, with any nonempty ordered composition of steps in each gap. A comparison has one unital isometry of the band, matching restricted actions and complete cutoffs, countably many sites of positive stationary mass, reversible stochastic steps with bounded jumps on a separated subset of Euclidean space and bounded observed labels. Require the multiplication errors on the entire reached space to be compact as maps into the full atomic Hilbert space. No point map or identification of individual phases on the microscopic side is given. For each fixed positive separation, write \(n_*\) for the minimum dimension.

Work modulo constants, representing a class by its polynomial vanishing at zero. Put
\[
 \tau_v F(p)=F(p+v)-F(v),\qquad
 \Lambda=\sum_j\sum_{v\in\mathbb Z^d}\mathbb Z\,\tau_v P_j ,
 \qquad V_1=\mathbb Q\Lambda,\qquad
 V_{a+1}=\sum_{v\in\mathbb Z^d}(\tau_v-I)V_a .
\]
Write \(D=\max_j\deg P_j\). Integer translations are products of the coordinate translations. Their finite binomial expansions in \(\tau_{e_i}-I\) show that \(\Lambda\) is free abelian of finite rank. Here the binomial coefficients at negative integers are still integral, and the difference operators lower degree modulo constants. In particular \(V_{D+1}=0\). Define
\[
 c_a=\dim_{\mathbb Q} V_a/V_{a+1},\qquad
 p_*=\sum_{a=1}^D a c_a,\qquad m=d+p_* .
 \tag{CS2}
\]
All dimensions here use the rational vector spaces of actual real polynomials. Treating their coefficients as unrelated formal variables can change \(m\).

For an integral vector \(v\) let \(L_v\subset V_2/V_3\) be the image of \((\tau_v-I)V_1\). Let \(q\) be the largest size of a linearly independent list of integer vectors \(v_i\) such that
\[
                  L_{v_i}\not\subset \sum_{k\ne i}L_{v_k}
                        \qquad\text{for every }i .
 \tag{CS3}
\]
The condition allows overlaps of the images. There is always at least one such vector, since a polynomial of top degree \(D\) has a nonzero derivative of degree \(D-1\), while \(V_3\) has degree at most \(D-2\).

**Theorem CS.** In this setting
\[
                \boxed{\quad p_*+q\ \le n_*\ \le m+2.\quad}
 \tag{CS4}
\]
The upper bound holds even on the full lattice in each indicated dimension, with loops and every nearest-neighbor edge, positive semidefinite steps, and errors satisfying \(s_l\le C l^{-\sigma/d}\) for some \(\sigma>0\). For the union of the support graphs the lower bound gives \(cR^{p_*+q}\) sites at suitable centers for every sufficiently large radius. A [different construction](circuits_polyvolume.md) realizes uniform two-sided graph growth of order \(R^{m+1}\) for the full polynomial class.

If the highest homogeneous parts of degree \(D\) span a single rational line, then \(q=d\). Indeed the \(d\) first derivatives of a positive definite homogeneous polynomial are linearly independent over \(\mathbb R\). A zero directional derivative would make the polynomial constant on its line in that direction. Looking just at degree \(D-1\) in \(V_2/V_3\) now proves (CS3). Thus a single polynomial, of arbitrary even elliptic degree, gives the bracket \([m,m+2]\).

For a finite list \(P_j=t_jP\) of one positive definite quadratic form, of time rank \(r=\dim_{\mathbb Q}\operatorname{span}\{t_j\}\), the sharper conclusion is
\[
       d+(2d+1)r\ \le n_*\ \le d+(2d+1)r+2 .
 \tag{CS5}
\]
In dimension four this gives \(13\) to \(15\) at one time class, \(22\) to \(24\) at rank two, and \(4+9r\) to \(6+9r\) in general. For this case there is also a separate graph of exact uniform growth exponent \(m+1\), as proved in [the graph construction](circuits_volume.md). The bounds in (CS5) concern one fixed list at a time. An arithmetic classification for changing quadratic forms and higher-degree examples is given in [the examples](circuits_examples.md). No commutation of the microscopic steps away from the reached space is imposed.

## 1. Positive gaps force a common action

Take the linear span of all vectors obtained from the unit by words beginning on the left with a positive step, also including the unit. The Gram of these vectors is observed, since reversing the first word and joining it to the second leaves a nonempty central gap. This argument uses self-adjoint steps and permits different steps on either side. Equality of Grams defines a common isometry \(J\) from the closure of the smooth span. The span contains every character by successively adding signed basis phases and using nonzero heat coefficients. The measured eigenvectors themselves are identified by their given restricted eigenvalue equations. Writing \(P_j^{\rm at}\) for the atomic steps and \(g_s=J\chi_s\),
\[
         P_j^{\rm at}J=JK_j,\qquad
         P_j^{\rm at}M_{g_s}J=JK_jM_{\chi_s}
 \tag{CS6}
\]
on all of \(L^2\), first on the word span and then by boundedness. We use \(s=0,\pm e_i\), and \(g_0=1\). Evaluation of \(J\) at a positive-mass site is bounded. On its representing row \(h_x\) in Fourier coordinates, the adjoint identities give
\[
   T_s U(P_j)h_x\in\operatorname{span}\{h_y:y\in B_1(x)\},\qquad
   U(F)h(p)=e^{-F(p)}h(p),\quad T_sh(p)=h(p-s).
 \tag{CS7}
\]
Both signs are available. In (CS7) and the algebra below the letter \(U\) is a diagonal operation on sequences, distinct from the isometry \(J\).

## 2. A finite list of independent translates

**Lemma CS-A.** Fix a list \(v_1,\ldots,v_q\) satisfying (CS3). For any finite list of distinct \((F,v)\in\Lambda\times\sum_i\mathbb Zv_i\), there exists a site \(x\) off any prescribed finite set for which all
\[
                         U(F)T_v h_x
 \tag{CS8}
\]
are independent. Bounded degree and (CS7) at \(s=0\), together with compact multiplication errors for the basis phases, suffice.

First consider \(v=0\). For any fixed finite pattern \(A\) in frequency space and any escaping sequence \(p\), at every sufficiently late index there is a site \(x_p\) off the prescribed finite set with its row nonzero on \(p+A\). Indeed normalize each \(g_s\) to modulus one, using one on its zero set. Denote the resulting diagonal unitaries by \(Z_s\). The two compact signed errors on \(\chi_p,\chi_{p+s}\) give
\[
  \|Z_sJ\chi_p-J\chi_{p+s}\|
     \le 2\|(M_{g_s}J-JM_{\chi_s})\chi_p\|
              +\|(M_{g_{-s}}J-JM_{\chi_{-s}})\chi_{p+s}\|.
\]
Telescope on fixed paths as in [K-plus §1](../dimensions_20261227/kernel_lower.md). The sum of the squared errors over \(A\) bounds the probability weight \(\pi_x |J\chi_p(x)|^2\) on sites missing any element of the translated pattern. The weight on each fixed site tends to zero by orthonormality.

For any finite list of distinct \(F\)'s choose an integer direction \(w\) so that every pairwise difference has a nonzero highest coefficient on the line \(xw\). This avoids the zeros of a finite product of nonzero polynomials. To use a fixed pattern translated to infinity, take \(N\) consecutive arguments \(x=t,t+1,\ldots,t+N-1\), with \(N\) the length of the list. Order the functions \(e^{-F(xw)}\) into groups by their common terms of degrees at least two in \(F(xw)\). Distinct groups have derivatives of the exponent polynomials eventually strictly ordered with gaps tending to infinity. In the determinant expansion, pairing the smallest derivative group with the largest arguments and continuing in that order minimizes the exponent sum. Any permutation crossing groups costs an amount tending to infinity by exchanging two inverted entries. Within a group, factor out its common nonlinear part, then the linear factors at the initial argument of that block. The remaining determinant is a nonzero Vandermonde in the distinct exponentials of the negative linear coefficients. The signed sum of all within-group permutations is thus a fixed nonzero multiple of one minimizing term. The cross-group permutations are negligible. This proves invertibility for all sufficiently large \(t\), including the case of only linear terms. Apply the pattern argument with \(p=tw\), \(A=\{0,w,\ldots,(N-1)w\}\).

We explain the extension to shifts carefully, since leakage of a secondary degree under the other shift directions would invalidate the argument. Use the difference-module lemma of [KF §§2–5](../dimensions_20261227/kernel_freedom.md), with the following change of variables. Say that a subset of the chosen directions is uniformly dependent when a single finite monomial box gives a nontrivial relation at each row off a finite set. Suppose a minimal such subset exists, remove direction \(v_i\) from it and write \(J_0\) for the remaining indices. Choose a rational linear functional \(\lambda\) on \(V_1\) killing \(V_3\) and all \((\tau_{-v_k}-I)V_1\) for \(k\in J_0\), but nonzero on \((\tau_{-v_i}-I)V_1\). This is precisely what (CS3) supplies. For
\[
                    \psi(F)=\lambda((\tau_{-v_i}-I)F)
\]
we have \(\psi(V_2)=0\). Scale \(\lambda\) so that \(\psi(\Lambda)=\mathbb Z\), and choose its sign so that \(\psi(P_{j_0})=a>0\) for an actual step. Such a step exists since the translates have the same \(\psi\)-value as their original polynomials. Choose \(F_0\in\Lambda\) with \(\psi(F_0)=1\) and put \(U=U(F_0)\).

The coefficient algebra has basis \(U(F)T_v\) with \(F\in\ker\psi\cap\Lambda\) and \(v\in\sum_{k\in J_0}\mathbb Z v_k\). Products are twisted by nonzero scalars, with labels
\[
                    (F,v)(F',v')=(F+\tau_{-v}F',v+v').
\]
This is a domain by adjoining the commuting independent shifts as skew Laurent variables to the abelian polynomial-exponent algebra. Adjoining \(U\) as the last variable gives the algebra for all of \(\Lambda\). Both have left and right fractions. For example, use weighted boxes of side comparable to \(t^h\) in coordinates of filtration weight \(h\) from (CS2), and of side comparable to \(t\) in the shift coordinates. Choose a lattice basis adapted to the saturated flag \(\Lambda\cap V_h\), or its intersection with \(\ker\psi\). Left or right multiplication by fixed finite support enlarges the weight-\(h\) bounds by \(O(t^{h-1})\), by the translation binomial expansion. Dimension comparison gives common multiples as in KF. Equivalently, iterated skew Laurent fields give the same fraction embeddings.

On the coefficient algebra set \(d_X\) equal to the largest \(\lambda(F)\) in the support. This is additive on products by the domain property and invariance of \(\lambda\) under the retained shifts, and extends to fractions. Conjugation by \(U\) preserves \(d_X\) because the changes on the retained shifts are \(F_0-\tau_{-v_k}F_0\). Conjugation \(\sigma\) by \(T_{v_i}\) preserves this degree on coefficients because \(\psi\) vanishes there. Since \(\lambda\) kills \(V_3\), one has
\[
  \sigma^j(c U^b)=\widetilde c U^b,\qquad
                   d_X(\widetilde c)=d_X(c)+jb .
 \tag{CS9}
\]
This proves exactly the two degree properties used in KF, including all powers of the removed direction. The exponents need only be rational for \(d_X\), since the discrete descending series use the integer power of \(U\).

For clarity, the remaining difference-module step works as follows. Take an ultrapower of roots escaping the exceptional sets, independent to increasing box size without \(v_i\). Its vector \(h\) is nonzero after localization in the retained algebra. For each fixed \(B\), the actual step in (CS7) gives \(U(P_{j_0})^Bh=\sum_\nu c_\nu y_\nu\) with scalar coefficients and finitely many other rows. Each of \(h,y_\nu\) satisfies a fixed-box recurrence in \(T_{v_i}\) with coefficients in the retained algebra, so their combined two-sided semilinear span is finite dimensional over its fractions. Use the descending \(U\)-series solution of [KF §3](../dimensions_20261227/kernel_freedom.md). The homomorphism to sequences \(Y_n\) with action \((\Sigma Y)_n=\sigma(Y_{n+1})\) is nonzero on \(h\). A rational slope \(s\) of the first recurrence of \(h\) fixes the levels \(t\) of coefficients \(Y_{n,t}\) at \(U^{t+sn}\). At each descending level the extreme terms are invertible additive operators on the coefficient division ring. Thus the two-sided recurrence permits a nonzero top level for \(h\) and all the inhomogeneous extensions needed for the other generators.

In the notation of that proof, (CS9) gives the same recurrence for
\[
           d_X(Y_{n,t})+tn+s n^2/2 .
\]
At the highest level the extreme terms give a lower bound \(-Cn-O(1)\) for the image of \(h\) along an unbounded sequence of positive \(n\). At any fixed level every specified row has upper bound \(Cn+O(1)\). Indeed the normalized contribution of a term \(a_{jb}U^b\Sigma^j\) is the normalized input at \(n+j,t'\) plus \(d_X(a_{jb})+sj^2/2-(t'-t)n\), \(t'\ge t\). The fixed-box exponents bound the constant terms and \(|s|\). Solving with the largest maximizing shift for the upper bound and the least for the lower bound gives [KF (KF8)–(KF9)](../dimensions_20261227/kernel_freedom.md), with \(C\) independent of \(B\) and of the number of generators. The actual multiplier \(U(P_{j_0})^B\) is \(U((P_{j_0}-aF_0)B) U^{aB}\). The coefficient factor adds only a level-independent constant to the degree, and the level shift adds \(aBn\) to the normalized growth. Choosing \(aB>2C\) contradicts the upper bound on the finite sum. This rules out uniform dependence and proves CS-A.

## 3. Counting distinct positive words

The following elementary count handles all the degrees at once. Use the product law of §2 with the minus sign in \(\tau_{-v}\). A positive letter \(T_\nu U(P_j)\) has label \((\tau_{-\nu}P_j,\nu)\), up to a nonzero scalar. In \(V_a/V_{a+1}\) one can select a basis from
\[
           (I-\tau_{-e_{i_1}})\cdots
              (I-\tau_{-e_{i_{a-1}}})P_j .
 \tag{CS10}
\]
This follows by the binomial expansion, since the coordinate differences generate the successive quotients. For each chosen vector \(w\) in (CS10) and integer \(t\ge1\), there are two positive words, both with zero endpoint, of length \(O(t)\), whose exponent difference is in \(V_a\) and equals \(t^a w\) modulo \(V_{a+1}\). Empty words are permitted in concatenations.

At \(a=1\) use \(t\) idle steps versus the empty word. Inductively let \(A,B\) have zero endpoint and the previous difference. Take \(Z,Z'\) to be \(t\) repetitions of a fixed step with shift \(e_i,-e_i\), respectively. The words \(AZBZ'\) and \(BZAZ'\) have zero endpoint and exponent difference
\[
                    (I-\tau_{-t e_i})(F_A-F_B).
\]
This gains the next factor of \(t\) in the next quotient. Only finitely many depths enter.

For \(R=2^J\), use \(t=2^l\), \(0\le l<J\), and concatenate \(2^a-1\) copies of the pair at this scale for each vector of weight \(a\). Choose the first word in any prescribed number of copies and the second in the rest, in a fixed order. The differences from the all-second choice encode the digits \(0,\ldots,2^a-1\) in base \(2^a\). Distinct assignments have distinct exponents by considering the first filtration quotient at which their digits differ. Their lengths are \(O(R)\) and there are \(R^{p_*}\) assignments. Append on the right a fixed positive path for each of the \(\gtrsim R^q\) endpoints \(\sum l_i v_i\) with \(0\le l_i<R\). Distinct endpoints cannot agree and at a fixed endpoint the right factor cancels. Thus all these monomials are distinct.

By CS-A they are independent on one row and by (CS7) they lie in the span of the rows of its \(O(R)\)-ball. Adjusting constants and using monotonicity gives the claimed growth lower bound at all large radii. Packing proves the lower half of (CS4). The [full-lattice construction](circuits_upper.md) proves the upper half.
