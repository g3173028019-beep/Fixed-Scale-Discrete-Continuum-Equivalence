# Independent review of RQ and RS, with two smaller smooth tests

**Finding.** The [finite quotient classification RQ](rigidity.md) and the [sphere sign-group classification RS](rigidity_signs.md) hold under their stated completeness and regularity hypotheses. The reductions at nonfree orbits, including reflections, survive the checks below. I found one scope distinction in invoking the older discrete lower bound, which assumes bounded representatives. Section 5 proves the extension when all measured products are absolutely integrable.

There are also two strengthenings of the smooth result. For a proposed identification, two scalar linear contractions of the pair of fourth tensors suffice for the **unmarked** conclusion, without a separate third tensor. When \(\ell\ge4\) and the observed parities of weight at most \(\ell-2\) span \(W\), the third tensor **alone** suffices. The latter applies to every sign group by \(\ell\ge N+2\). These conclusions about existence of a correct identification preserve the distinction in RS between the unmarked law and the given band isometry.

## 1. The recovered quotient and its local lifts

The algebra in RQ1 is a hypothesis on the entire recovered smooth algebra, including its uniform norm, integration and marked action. The half-word range reduces the smooth heat step by self-adjointness. Since a heat step after multiplication preserves that range, injectivity of the step on the orthogonal complement gives invariance under multiplication. Real observed multipliers are self-adjoint. On the common smooth domain the double commutator gives the true gradient product, also for weighted generators. The resulting operators are bounded there in the ambient Hilbert norm, and the derived range multipliers agree with the true smooth multipliers. This is the reduction used in [Theorem S](../dimensions_20261227/intrinsic_reverse.md).

The cyclicity and multiplier hypotheses are important in passing from the derived operators to all of \(C^\infty(X)^G\). A countable collection of derived functions suffices by starting with a finite real basis and rational linear combinations of the iterated operations. Its generated von Neumann algebra acts by bounded Borel functions of the collection, modulo the joint law. Equal joint laws on the two sides make the pullback well defined on these classes. The images of the smooth invariant functions are smooth by spectral intertwining. Consequently product and Laplace identities hold pointwise, and compactness with full support makes the joint image of a countable uniformly dense family equal on both sides. This supplies the continuous onto map into \(X/G\).

I checked four potentially delicate steps of the local lifting argument.

1. For the pullback of squared normal distance, the Hessian at a zero satisfies \(A^2=2A\) by two derivatives of \(|dS|^2=4S\). The drift vanishes at the critical point, so its trace is \(2r\). The implicit manifold \(F_0\) obtained from \(r\) gradient components has tangent space \(\ker A\) there. On \(F_0\), the annihilated coordinate directions remain a complement to \(TF_0\) locally, giving \(|dS|\le C |d(S|_{F_0})|\). The restriction \(a\) has arbitrarily small Hessian on a small chart. The step \(-Da/\epsilon\) used in RQ stays in the larger chart on a concentric ball of less than half its radius since \(Da(0)=0\). The inequality \(|Da|^2\le2\epsilon a\) forces \(F_0=F\) locally. Integrating the unit gradient of \(\sqrt S\) off \(F\) and following its negative gradient to \(F\) then identifies \(S\) with squared normal distance. The chart can be shrunk so the segment of length \(\sqrt S\) stays inside.
2. Gauss's lemma on the normal tube gives the exact normal Euler identity, so the pullback of a degree-\(k\) invariant homogeneous polynomial is itself homogeneous. Smoothness at the zero section makes it equal to its degree-\(k\) Taylor polynomial with smooth dependence on the fiber base. Tangential derivatives preserve normal degree. A normal derivative lowers it by one, and the normal cometric is Euclidean at the zero section. Thus the gradient and Laplace identities have exactly the leading terms in RQ4. Smooth drift costs only one derivative. The target remainders can be pulled back before there is a lift because the two radial norms agree.
3. It would be unsafe to infer a regular direction in each normal fiber merely from an almost-everywhere statement. The product \(q=\prod_{1\ne h\in H}|v-hv|^2\) resolves this issue at each base point. The effective isometric isotropy acts faithfully on the tangent space. For degree \(2m\), the positive Gaussian integral of \(q\) is \(\Delta_{\mathrm{Eucl}}^m q/(2^m m!)\), using the ordinary sum of second derivatives. Iterated RQ4 therefore ensures a regular direction on every fiber. On a regular chart the pullback is smooth using local invariant extensions. Invariant polynomial differentials span there by finite first-jet interpolation. The gradient identity gives a square orthogonal differential in the normal variable. Local Euclidean isometries are affine and norm preservation removes translation. Smooth dependence follows by differentiating on a common regular neighborhood. Polynomial identity and separation of finite orbits extend the formula to every direction.
4. The constructed submersion gives a dense open regular preimage on the tube. Two smooth lifts there differ locally by one group element. Taking limits gives an element matching both maps and their derivatives at the center. Surjectivity of the differential and faithful isotropy make it unique. Finiteness excludes every other element in a small neighborhood. In particular there can be no change of branches across a mirror that preserves the derivative. This verifies the germ covering, including the freeness on germs even when the action on the base has fixed points.

## 2. The covering, bundle and dimension tests

The lift-germ covering has a transitive action on each fiber. For one connected component \(C\), lifting paths in \(Y\) shows it maps onto \(Y\). Two of its points above the same point are related by an element in its component stabilizer \(K\). Thus \(C/K=Y\). The proper submersion \(C\to X\) is onto by openness and compactness. Its local horizontal trivializations show that the finite sets of connected components of the compact fibers form a finite cover \(X'\to X\). This cover is connected as the image of \(C\). The action of \(K\) descends to isometries of the pulled-back metric on \(X'\), with the lifted density.

Completeness of the observed cutoff is needed twice. All \(K\)-invariant low modes on \(X'\) descend after pullback, giving RQ2, and every nonbasic invariant low mode on \(C\) must be absent. The basic subspace is reducing because its lifted eigenvectors span it. In equal dimension the connected fibers consist of points, and equality of the ordinary and weighted generators forces \(d\log\rho'=0\). At one higher dimension the connected fibers are circles. Conversely the invariant angular bundle construction gives volume factor \(\epsilon\rho'\), angular-independent horizontal coefficients and the correct weighted divergence. The mean-zero vertical Rayleigh bound is \(1/(\epsilon\max\rho')^2\). For the free surface action the area factor is \(\epsilon^2\rho\), and the vertical bound is \(\lambda_1(F)/(\epsilon^2\max\rho)\). Both exclude the unwanted cutoff at one fixed sufficiently small positive radius parameter. Any finite group occurs as deck group of a connected surface cover by the explicit generators and trivial partner generators in RQ.

The averaging formula for the circle-bundle action also has the correct sign. With
\(a_{kl}(x)=a_k(lx)+\chi(k)a_l(x)\),
the mean \(h=|K|^{-1}\sum_l\chi(l)a_l\) satisfies
\(h(kx)=\chi(k)h(x)-a_k(x)\).
Thus the changed angular coordinate \(t+h(x)\) gives the constant action. Simple connectivity is used for orienting the bundle and lifting the angular functions. Vanishing of \(H^2\) trivializes the oriented circle bundle. The sphere \(S^2\) requires the separate tangent-bundle argument.

For independence of presentations, applying the local lift first in one direction and then the other gives equality of regular dimensions. The resulting common connected cover is a local isometry on both sides and the lifted drift gradients agree. When the bases are simply connected the covers are trivial, and the comparison isometry conjugates the two group actions by uniqueness of germs and connectedness. No identification of arbitrary larger-dimensional smooth competitors is implied.

## 3. Finite smooth reconstruction and a compression of RS6

For the remainder use the notation \(N=r+1\), \(q_i=x_i^2\), \(m_a\), \(W,H,\mathcal P\) and \(\lambda_k=k(k+N-2)\) of RS. Identify the complete bands of the reference and smooth competitor by a proposed unital isometry intertwining the restricted step. The generator on the band is known by the positive logarithmic spectral parameter. Denote the positive competitor Laplacian and heat by \(L,K=e^{-\tau L}\). Inverting only the outer band waits in the two fourth tensors gives
\[
            B_j(uv,wz)=\langle uv,K^j(wz)\rangle,\qquad j=1,2.
\]
In this notation a product is a formal pair of arguments. A single band function in a slot denotes its pair with \(1\). For every band \(d_0\), the cubic moment \(\langle uv,d_0\rangle\) is \(B_1(uv,K^{-1}d_0)\) with the inverse only on the band. Thus these measurements use distinct times even for the unit entries.

### The spectral penalty

Take a product \(w\) and a known band vector \(u\). Write \(v=w-u\), without assuming \(u\) is the true projection of \(w\). For \(E>c\) put \(h=E-c\), \(t(z)=e^{-\tau(z-E)}\). Then
\[
 \begin{split}
   F_{E,c}(z)
     &=z-c-(2h+\tau^{-1})t(z)+(h+\tau^{-1})t(z)^2\\
     &=(h+\tau^{-1})(t(z)-1)^2
                +\tau^{-1}(t(z)-1-\log t(z)).
 \end{split}
\]
This is nonnegative with its unique zero at \(E\). The scalar
\[
 \begin{split}
   \mathscr S(w,u;E,c)={}&
       A_c(w)-2\langle w,(L-c)u\rangle+\langle u,(L-c)u\rangle\\
    &-(2h+\tau^{-1}) e^{\tau E} B_1(v,v)
             +(h+\tau^{-1}) e^{2\tau E} B_2(v,v)                   \tag{A}
 \end{split}
\]
equals \(\langle v,F_{E,c}(L)v\rangle\) whenever \(A_c(w)=\langle w,(L-c)w\rangle\). It then vanishes exactly when \(Lv=Ev\), including \(v=0\). More quantitatively, for every \(\delta>0\),
\[
 \big\|{\bf1}_{\{|L-E|\ge\delta\}}v\big\|_2^2
 \le\frac{\mathscr S(w,u;E,c)}
           {(h+\tau^{-1})(1-e^{-\tau\delta})^2}.                 \tag{B}
\]
This is a spectral concentration estimate. It gives no geometric stability assertion for approximate quotient maps.

If \(u\) is the prescribed orthogonal subtraction and RS6 holds, the first line of (A) is just \(hb\). This gives an independent proof of the key spectral implication of RS, including residuals with unknown norm or possible mass below \(E\). For smaller data, the form (A) avoids needing the orthogonality in advance.

**Proposition RA.** Besides the unit, inner product, restricted step and complete cutoff, two scalar linear contractions of \((B_1,B_2)\) per proposed identification suffice to recover the unmarked smooth law in RS. The two target values are zero in the normalization (A). A known additive constant can equally be written as that constant times the unit entry \(B_1(1,1)=1\).

*First contraction.* Take a basis of the centered coordinate-square space and its pairwise sums. For each such reference eigenfunction \(f\), put \(w=F^2\) with \(F\) its competitor image. Take \(u\) to be the image of the reference projection of \(f^2\) to degrees 0 and 2, known on the reference sphere. Its degree-two part is in the centered square space by sign symmetry. Use \(c=4\lambda_2/3\), \(E=\lambda_4\) and \(A_c(w)=0\). Integration by parts for the smooth eigenfunction \(F\) gives the last identity exactly, since
\[
      \langle F^2,L F^2\rangle
          =4\int F^2|dF|^2=\tfrac43\lambda_2\int F^4 .
\]
Take the sum of (A) over these finitely many tests. It is nonnegative. If it is zero every residual has energy \(\lambda_4\). By polarization this gives the reference action on all quadratic products of the \(Q_i\), including the linear terms from centering. In particular
\[
    L(Q_iQ_j)=\lambda_4 Q_iQ_j-2(Q_i+Q_j)-8\delta_{ij}Q_i,
\]
and RS7 follows. This step forces \(0\le Q_i\le1\).

*Second contraction.* Choose any basis of \(W\) drawn from \(\mathcal P\). For its members \(a\), put \(k=|a|\) and use for each \(i\)
\[
    w=Q_iF_a,\qquad
    u=\frac{2+4a_i}{\lambda_{k+2}-\lambda_k}F_a,\qquad
    E=\lambda_{k+2},\qquad c=\lambda_k-4 .
\]
After the first test has passed, RS7 and one integration by parts give
\[
        A_c(w)=4\langle w,F_a\rangle .
\]
Indeed subtracting \(\lambda_k\|Q_iF_a\|^2\) from the energy leaves \(\int F_a^2\Gamma(Q_i,Q_i)\). Again (A) is available as a linear combination of the two fourth tensors and known constants. Take its sum over these pairs. If \(W=0\) this second test is empty. Otherwise vanishing forces each residual to have energy \(E\), giving RS8 for the selected basis. The second score has the stated positivity conditional on passing the first one.

The smooth signed-root construction of RS now gives \(Z:C\to S^r\) for a connected finite cover with deck group \(J\). The proof is checked just below. Each selected \(F_a\) is a constant sign times \(m_a(Z)\), forcing \(J\) to annihilate the chosen basis of \(W\), hence \(J\le H\). All \(J\)-invariant harmonics through \(\ell\) descend to the competitor. Their dimension is at least that of the reference \(H\)-band and at most the complete band dimension of the competitor. Equality gives RS3. Pullback by \(Z\) therefore supplies a possibly different band isometry that reproduces all words. Conversely an isometry giving the full law passes both contractions. This proves RA.

The scalar counts are for a fixed proposed identification of band vectors. Searching over all identifications from a generic input can still require full tensors. The reduced data do not force the particular supplied identification to have the parity form RS9 on every remaining band vector. That assertion in RS uses the full third tensor.

**Proposition RB.** Suppose \(\ell\ge4\) and \(W\) is spanned by the observed parities of weight at most \(\ell-2\). Then the third tensor alone, in addition to the common baseline band data, suffices for the same unmarked smooth conclusion.

Indeed all reference powers \(f^2\) from the first contraction belong to the band. The third tensor, after removing the two outer waits, determines the orthogonal projection of \(w=F^2\) onto the competitor band as the image \(w_0\) of the reference product. Since \(w_0\) has the reference energy form and norm, both \(w\) and \(w_0\) have energy form equal to \(c=4\lambda_2/3\) times their own squared norms. Their orthogonal remainder therefore has Rayleigh quotient \(c\) if nonzero. This contradicts the complete cutoff since \(c<\lambda_4\le\Lambda\). Thus \(w=w_0\) and RS7 follows.

Take the basis for the second contraction from the stipulated short parities. Every reference \(q_i m_a\) is now in the band. The same projection argument applies with \(c=\lambda_k-4<\Lambda\). The extra term \(4\langle w,F_a\rangle\) is identical for \(w\) and \(w_0\) by orthogonality to the band. The exterior remainder would again have Rayleigh quotient \(c\), which is impossible. This proves RS8 on enough parities, and the rest of RA applies. In particular the short-parity assumption always holds for \(\ell\ge N+2\).

## 4. Signed roots, the dimension table and the identification

At \(Q_i=0\) the function \((\arcsin\sqrt{Q_i})^2\) is smooth by its power series, with leading term \(Q_i\). The Laplacian there is \(-2\) and its gradient norm squared is four times the function. Section 1 of this review therefore makes it squared signed distance to a local hypersurface. Its two smooth signed roots for \(Q_i\) are the two signs of the sine of that distance. Switching sign across the hypersurface would fail differentiability. This proves the simultaneous germ covering without assuming transversality in advance. Off the zero hypersurfaces differentiating \(Z_i^2=Q_i\) gives the tangent projector \(I-ZZ^\top\) as the gradient matrix and \(\Delta Z_i=(N-1)Z_i\). Continuity extends them to every point. The coordinate chain rule makes the map onto the sphere a Riemannian submersion with the required Laplace action on all basic functions. The normalized volume pushes to round probability by the smooth Poisson equation on the sphere.

For any tested \(a\), RS8 vanishes on the left at \(Z_i=0\) since \(dQ_i=0\) there. Hence \(F_a\) vanishes there for \(a_i=1\). Coordinate hyperplanes now meet transversely by submersion. Repeated smooth division by these coordinates gives \(F_a=b\,m_a(Z)\). Each division preserves vanishing on the other hyperplanes, first away from the earlier intersections and then by continuity. By RS8, \(db\) annihilates every horizontal vector off the zero set, hence everywhere. The product equation gives \(m_a(Z)\Delta b=0\). Thus \(b\) is constant by connectedness and equals a sign by normalization.

In the unreduced RS protocol the same argument works for all observed parities. The third tensor fixes each multiplication by \(Q_i\) staying inside the cutoff, giving RS9. In a word the net sign is determined by the parities occurring an odd number of times. For the converse test, the lowering terms of the negative spherical Laplacian on monomials have nonnegative coefficients. Solving the finite triangular system on formal monomials and then restricting to the sphere keeps a positive coefficient on the original monomial. A product word of total parity zero therefore has strictly positive integral for the chosen square-free representatives at every positive wait. This verifies the exact \(R_m^\perp\) test. For the two cycles and matching rungs, a cut splitting both cycles has at least four horizontal crossing edges. Splitting just one leaves at most one differing rung at weight at most three, so only stars occur. Connectivity leaves precisely the total-sum relation. This gives the announced late failure for a marked isometry.

For the dimension table, the zero and equality classes of the coordinate characters of any admissible \(J\le H\) persist on \(H\) by the first two degrees. Their distinct nonzero characters span \(H^*\) after restriction from the ambient coordinates, proving RS4. A free action on the base allows only identity and antipode. For \(r\ge3\) the circle criterion sends each nonzero element with fixed points to the unique rotation of order two. Two distinct such elements must sum to the antipode. Thus only rank one or rank two containing the antipode can add a case, and RS4 forces \(J=H\) there. In rank two on \(S^2\), the additional possibility has no zero coordinate character and no antipode. The three characters must be the three distinct nonzero ones, giving the even subgroup. The tangent circle bundle supplies its free action. The full group at degree two has the same short invariant parities, while degree three exposes \(111\). A rank-three group cannot itself act freely on that bundle because an axis stabilizer is noncyclic. This proves exactly the two stated exceptions.

As a separate finite check, I enumerated subspaces by reduced row echelon bases over \(\mathbb F_2\), solved the half-turn equations by binary elimination, and included the separate \(S^2\) possibility. For each \(\ell=2,\ldots,N+1\) I grouped by equal sets of short invariant parities and minimized over all subgroups with that set. The resulting dimension increments agreed with the table.

| \(N\) | Subgroups | Distinct pairs of cutoff degree and short parity set | Increment 0 | Increment 1 | Increment 2 |
|---|---:|---:|---:|---:|---:|
| 3 | 16 | 47 | 6 | 30 | 11 |
| 4 | 67 | 252 | 8 | 84 | 160 |
| 5 | 374 | 1,677 | 10 | 225 | 1,442 |
| 6 | 2,825 | 14,610 | 12 | 558 | 14,040 |

I also checked the algebraic factorization of \(F_{E,c}\) and the harmonic eigenvalue differences symbolically. These checks test the finite arithmetic only.

## 5. The discrete comparison and the bounded-mark qualification

The coordinate squares on the sphere give the subrecord in [SF1](../equivalence_20261227b/singular_filter.md) with \(r\) independent coordinates, affine leading layer and quadratic lowering as in RS7. The obstruction applies to this restricted list even if other modes lie below the full cutoff. For the upper bound the nested real spherical basis has sign parity on every coordinate and at most two choices per tuple of successive degrees. At each nesting the angular integral with a degree-\(\ell\) polynomial vanishes for degree displacement exceeding \(\ell\), using orthogonality on one side and then the other. Retaining invariant members preserves these bounds. The averaged heat kernel is continuous and strictly positive on the compact quotient at the fixed step. The summable sup-norm tails persist under taking a subfamily. These are exactly the geometric inputs to [the conditional construction D](../dimensions_20261227/duality_max.md), as in [the compact simplex application DS](../equivalence_20261227b/singular_simplex.md). Neither proof requires the affine subrecord to exhaust the full cutoff.

**Extension to unbounded marks.** The statement of SF assumes bounded marks. The following verification suffices if the discrete comparison merely has all measured products absolutely integrable. It extends [the scalar row argument](../equivalence_20261227b/review_line_article.md) to a finite family. Positive separation and bounded jumps ensure finite neighbor sets. Let \(g_i\) be the possibly unbounded finite real marks of a stationary reversible positive-mass chain. For any labeled word with offsets \(0=d_1<\cdots<d_m\), put
\[
  v(x)=\mathbb E_x\prod_j g_{i_j}(X_{1+d_j}),\qquad
  b(x)=\mathbb E_x\prod_j |g_{i_j}(X_{1+d_j})|.
\]
Conditional independence of past and future and reversibility give
\[
   \sum_x\pi_x b(x)^2
    =\mathbb E_\pi\prod_j
           |g_{i_j}(X_{-1-d_j})\,g_{i_j}(X_{1+d_j})|<\infty.
\]
All the displayed times are distinct. The same concatenation of two different delayed words gives their signed Gram inner product. Allowing unit letters pads extra waits. Thus the correspondence on the delayed smooth word orbit is an isometry \(U\) extending by closure. For every row \(h_x=U^*(\mathbf1_x/\pi_x)\), the two recurrences on that orbit extend by continuity to yield
\[
 K h_x=\sum_yP_{xy}h_y,\qquad
 M_fK h_x=\sum_yP_{xy}g_f(y)h_y .
\]
Indeed each right side is a finite sum and the smooth operators on the left are bounded. No global unbounded multiplication is applied to the Hilbert-space range. The coefficient of \(1\) in every row is one. These are the only microscopic facts used in the localization, schedule and merger parts of SF. The lower bound \(n\ge r+1\) therefore holds under this weaker integrability convention too. No analogous claim follows from just the finite smooth tests in Section 3.
