# Cubic singular-value dispersion and common spatial subspaces for time coefficients

The reversible heat equation constrains the entire coefficient matrix of a local Laurent presentation even if every row uses every available label. Its nonzero singular values occupy at most \(C e(L+W^{1/3})\) places in \(L\) logarithmic intervals of total width \(W\), where \(e\) is the inner boundary size. This holds in counting coordinates, under any change of the transverse coefficient norm for which the time shift is unitary up to a common scalar. At the putative critical dimension 13 on the four-torus this forces condition numbers of order at least \(\exp(cR^3)\) on large test balls. There is also a **single physical subspace** of controlled dimension which captures the temporal evaluations of all the local presentations at once, with exponentially small relative error. The same subspace captures the actual smooth heat columns in the selected spectral range.

The argument uses [ED](extended_dispersion.md) and the rank form of the reversible identities in [SC](focus_collapse.md). No upper bounds on Laurent support, lower bounds on the transition probabilities, or conditioning assumptions enter the results. In particular the statements apply to the simultaneous representatives of [FD](focus_torus_algebra_denominator.md) and [FC](focus_torus_lower_coordinates.md). They impose a further restriction on the amplitudes but do not exclude arbitrarily ill-conditioned charts.

## 1. A common finite-dimensional space

Let \(S\) be any finite set in a reversible system with positive masses \(\pi_y\). Write \(e=e_1(S)\) for its inner boundary size and \(P_S\) for its Hermitian principal matrix in counting coordinates. Use the original stochastic entries \(P(y,z)\) in the row equations. A local Laurent presentation is a family \(a_y\) of finite twisted Laurent polynomials, possibly with any finite number of components, such that at every site \(y\) in the interior of \(S\)
\[
    U a_y=\sum_z P(y,z)a_z,\qquad
    T_{\pm\nu} U a_y=\sum_z P(y,z) g_{\pm\nu}(z)a_z,
                  \qquad g_{-\nu}=\overline{g_\nu}.             \tag{NC1}
\]
Here \(U,X,T\) have the conventions of [KF](../dimensions_20261227/kernel_freedom.md), and act on the polynomials by left multiplication. One pair of opposite directions suffices in (NC1). Let
\[
                 L e_y=\sqrt{\pi_y}\,a_y                         \tag{NC2}
\]
on the standard basis of \(\mathbb C^S\). For actual comparisons also use \(H=J^*|_{\mathbb C^S}\) in counting coordinates, with \(K\) the diagonal continuum heat. The freedom allowed in (NC1) includes maps with kernels and arbitrary right denominators cleared inside a test.

Let \(F\subseteq\mathbb C^S\) be the span of the adjoint ranges of all maps (NC2), together with that of \(H\) if present. Equivalently it is the orthogonal complement of their common kernel. The definition is independent of coefficient norms. A finite subfamily realizes the same span, since \(|S|\) is finite. We can also restrict the whole argument to any prescribed subfamily, including a single nonzero presentation. Write \(E_F\) for orthogonal projection, \(D=\dim F\), and
\[
              B=E_F P_S|_F,\qquad
              Z=E_F\operatorname{span}\{e_y:y\in\partial_{\rm in} S\}.
\]
Thus \(\dim Z\le e\). Put \(M=\operatorname{diag}(g_\nu)\).

**Common compression.** The Hermitian \(B\) obeys
\[
 \dim\ker B\le e,\qquad
 \#\{\lambda\in\sigma(B)\setminus\{0\}:
          \log|\lambda|\in I\}\le C e\,(l+\sqrt{|I|})           \tag{NC3}
\]
for any union \(I\) of \(l\ge1\) finite intervals, counting multiplicity. Here and below constants may depend on \(Q(\nu)>0\).

To check the applicability of ED, stack the selected finite family into \(\mathscr H\), and write \(K_0\) for the direct sum of the Laurent \(U\) actions and the smooth \(K\) if present. Use \(T\) for the corresponding sum of shifts. The restriction of \(\mathscr H\) to \(F\) is injective. On the interior coordinate vectors,
\[
       \mathscr H P_S=K_0\mathscr H,\quad
       \mathscr H M P_S=T K_0\mathscr H,\quad
       \mathscr H M^* P_S=T^{-1} K_0\mathscr H .
\]
Indeed the factor \(\sqrt{\pi_y}\) in (NC2) converts the adjoint column mixing to the original row equation by reversibility. For the actual summand these identities are the adjoints of the propagated identities, choosing the corresponding sign. All errors are supported on the same \(e\) input columns, regardless of the number of stacked maps.

Since \(\mathscr H\) annihilates \(F^\perp\), the first equation gives \(\operatorname{rank}(E_F P_S|_{F^\perp})\le e\), and the opposite block has the same bound by Hermiticity. Also \(\mathscr H B=K_0\mathscr H|_F\) up to rank \(e\), and \(K_0\) is injective. This proves the kernel bound. With \(A=E_F M|_F\), the other two identities give \(\mathscr H A B=T K_0\mathscr H|_F\) and its opposite-sign version with \(A^*\), up to rank \(2e\). Subtract the first equation after multiplying by \(T\) or \(T^{-1}\), then use the kernel bound of \(B\). It follows that \(\mathscr H A=T\mathscr H|_F\) and \(\mathscr H A^*=T^{-1}\mathscr H|_F\) up to rank \(4e\). Thus \(A^* A-I\) has rank at most \(8e\) by injectivity. As in SC extend the isometric restriction to a unitary \(V\) changing at most \(8e\) ranks.

The translates of \(K_0\) by \(T^{\pm1}\) commute with it and each other. Their product equals \(e^{-2Q(\nu)}K_0^2\) on every summand, including the Laurent algebra itself. Telescoping through \(\mathscr H\) gives exactly the finite rank hypotheses (ED3), so ED §§2–4 prove (NC3). Those sections require the finite \(B\) to be Hermitian. They do not require \(K_0\) to be self-adjoint on the target of the intertwiner. The computation on Laurent polynomials is algebraic, and no unbounded shift is applied outside its domain.

## 2. Singular values on a cubic logarithmic scale

**Theorem NC.** Suppose \(L_0:F\to\mathscr K\) is a map into a Hilbert space such that
\[
        \operatorname{rank}(L_0 B-A_0 L_0)\le c_0 e,\qquad
         \|A_0\|\le \rho e^\delta,\qquad
         \|A_0^{-1}\|\le\rho^{-1} e^\delta                     \tag{NC4}
\]
for some invertible \(A_0\), \(\rho>0\), \(\delta\ge0\). The norm conditions need only hold on the target invariant space actually used. For any union \(I\) of \(l\ge1\) logarithmic windows of finite total width \(W\),
\[
 \#\{j:s_j(L_0)>0,\ \log s_j(L_0)\in I\}
                     \le C_{c_0} e\,(l+\sqrt\delta+W^{1/3}).    \tag{NC5}
\]
This includes every Laurent map (NC2) with \(\delta=0\), simultaneously for every \(\rho\) and every transverse inner product in
\[
     \left\|\sum_b U^b C_b\right\|^2
                       =\sum_b\rho^{2b}\|C_b\|_{\rm tr}^2.      \tag{NC6}
\]
Here \(C_b\) contains all transverse labels and components, with the time power on the left. Its common inner product can mix all those labels. Left \(U\) is a bilateral shift of norm \(\rho\) with inverse norm \(\rho^{-1}\) on the completion. Neither the inner product nor \(\rho\) needs to be fixed as the test changes. Any stack with common \(\rho\) still has rank error at most \(e\) by the common input boundary. Restriction to \(F\) retains every nonzero singular value.

**Proof.** Add the kernel projection to \(B\) temporarily. This costs at most \(e\) in (NC3) and (NC4). For \(C=B/\rho\), \(D_0=A_0/\rho\), both equations
\[
                       L_0 C^{\pm 2}=D_0^{\pm2} L_0
\]
hold on a single subspace \(G\subset F\) of codimension at most \(4(c_0+1)e\). Use the inverse equation first by multiplying by the two inverses, then telescope the powers. In particular
\[
                \|L_0(C^2+C^{-2})x\|\le 2e^{2\delta}\|L_0x\|
                             \qquad(x\in G).                   \tag{NC7}
\]
This is a two-sided use of the temporal equation, with inverse powers only on regularized matrices.

Let \(E\) be the spectral subspace of \(|L_0|\) in any singular-value interval \([\sigma,\sigma e^w]\), \(\sigma>0,\ w\ge1\), or a subset of that interval. For a unit vector \(x\in E\cap G\), positivity of \(C^2+C^{-2}\) and orthogonal singular directions give
\[
 \begin{split}
  0\le\langle(C^2+C^{-2})x,x\rangle
   &\le\|\Pi_E(C^2+C^{-2})x\|\\
   &\le \sigma^{-1}\|L_0(C^2+C^{-2})x\|
    \le 2e^{2\delta+w}.
 \end{split}
\]
Here \(\sigma\|\Pi_E y\|\le\|L_0 y\|\) holds for every \(y\). Outside the common projection
\[
        \Pi=\mathbf1_{\{|\log|B|-\log\rho|\le
                                  \delta+w/2+\log2\}},
\]
the positive operator is at least \(4e^{2\delta+w}\). Thus \(\|\Pi x\|^2\ge1/2\), and
\[
       \dim E\le 4(c_0+1)e+2\operatorname{tr}(\Pi_E\Pi).
\]
Split the tested union into at most \(l+W/w\) disjoint subintervals of length at most \(w\), assigning shared endpoints just once. The projections \(\Pi_E\) are mutually orthogonal. The second term therefore costs at most \(2\operatorname{rank}\Pi\) **once** in the sum. By (NC3) the total is at most
\[
             C_{c_0}e\big(l+W/w+1+\sqrt{\delta+w}\big).
\]
Choosing \(w=\max(1,W^{2/3})\) proves (NC5). \(\square\)

For a nonzero Laurent map write \(r=\operatorname{rank}L\), and let \(s_r\) denote the smallest positive singular value. Consequences valid in every norm (NC6) include
\[
 \begin{split}
     &s_j/s_1\le \exp[-c(j/e)^3]\qquad(j\ge C e,\ j\le r),\\
     &\|L\|_{\rm HS}^2\le C e\,\|L\|^2,\qquad
       \log(s_1/s_r)\ge c(r/e)^3\quad(r\ge C e).
 \end{split}                                                    \tag{NC8}
\]
The first bound follows by putting the first \(j\) singular values in one window and solving for its width. Summation gives the second. More generally the logarithmic singular-value measures normalized by \(r\), centered anywhere and scaled by \((r/e)^3\), have only absolutely continuous vague limits when \(r/e\to\infty\). Their densities are uniformly bounded in weak \(L^{3/2}\), since (NC5) gives limiting mass at most \(C|I|^{1/3}\) on each finite open union. The same argument as ED §4 extends this to Borel sets. No tightness is assumed.

## 3. Spatial concentration common to all temporal currents

There is a simultaneous version which controls physical directions, not just singular values of one coefficient choice. For \(I\) a union of \(l\) finite intervals of total length \(W\) in the logarithm of a modulus, consider all vectors \(\xi\in F\) such that
\[
               (B-z)\xi\in Z,\qquad z\ne0,\qquad
                                      \log|z|\in I .            \tag{NC9}
\]
They include the following families.

* For every local presentation, apply any scalar linear functional \(\lambda\) on the transverse coefficients to the \(C_{y,b}\) of \(a_y\) in (NC6). At any \(z\ne0\), the vector with entries \(\sqrt{\pi_y}\sum_b z^b\lambda(C_{y,b})\) has its complex conjugate in \(F\) and satisfies (NC9) after conjugating \(z\). This follows by evaluating (NC1) at the time variable \(z\), using reversibility and projecting onto \(F\).
* The physical columns \(\mathbf1_S J\chi_p\) in counting coordinates belong to \(F\) and obey (NC9) for \(z=e^{-Q(p)}\). Indeed the error of the principal compression on such a column is supported on the inner boundary.

**Proposition NC2.** For each \(t\ge1\) there is a subspace \(W_*\subset F\), common to all the vectors in (NC9), satisfying
\[
 \begin{split}
      \dim W_*&\le C e\big(l+\sqrt W+l\,t^{1/3}\big),\\
      \operatorname{dist}(\xi,W_*)&\le e^{-t}\|\xi\| .
 \end{split}                                                    \tag{NC10}
\]
For a singleton \(I\), the dimension cost is \(O(e t^{1/3})\) for the continuum of all arguments of \(z\) simultaneously. There is no bound on the number of different presentations.

**Proof.** Enlarge each interval of \(I\) by \(h=t^{2/3}\) at both ends. Include the whole nonzero absolute spectral subspace of \(B\) in the enlarged union. This costs \(C e(l+\sqrt{W+2lh})\) by (NC3). For an original component \([a,b]\), let \(\Pi_-\) select \(|B|<e^{a-h}\), including zero, and \(\Pi_+\) select \(|B|>e^{b+h}\). With \(k=\lceil t^{1/3}\rceil\), include also
\[
       \sum_{j=0}^{k-1} B^j\Pi_- Z
                     +\sum_{j=1}^k B^{-j}\Pi_+ Z
\]
for each component. Here inverse powers act just on the high spectral space. This costs at most \(2lke\). For a vector in (NC9) with log modulus in that component, iterate \(\xi=z^{-1} B\xi-z^{-1}(B-z)\xi\) on the low part and \(\xi=z B^{-1}\xi+B^{-1}(B-z)\xi\) on the high part. The errors after \(k\) terms are bounded by \(e^{-kh}\|\Pi_-\xi\|\) and \(e^{-kh}\|\Pi_+\xi\|\), respectively. They are orthogonal, and the remaining spectral part was included exactly. These bounds prove (NC10), also for other endpoint conventions. \(\square\)

In particular there is an unconditional estimate on the true reached isometry:
\[
           \sum_{p:\,-Q(p)\in I}\|\mathbf1_S J\chi_p\|_{\ell^2(\pi)}^2
                                   \le C e(l+\sqrt W).          \tag{NC11}
\]
Indeed use (NC10) at \(t=1\). The total squared norm projected into \(W_*\) is at most \(\dim W_*\) by isometry, and this projection captures at least \(1-e^{-2}\) of each squared norm. For any orthonormal family of physical vectors as in (NC9) the same argument bounds its cardinality. Thus a positive-density family of mutually orthogonal spatial packets cannot all arise at a bounded number of narrow temporal moduli on critical balls, irrespective of how many labels each packet uses.

## 4. The critical geometric consequence

Consider an ordinary finite ball containing a radius-\(R\) ball about a nonzero Laurent row, with (NC1) on its interior, now for all signed basis letters. The rank of (NC2) is at least \(c_d R^m\) by the independent forward products in [CE §2](compact_equality.md). Indeed those translates of a nonzero Laurent polynomial are independent by the ordered leading monomial, and (NC1) generates them in the row span. In dimension \(m\) there is some surrounding radius \(s\in[R,2R]\) with \(e_1(B_s)\le C R^{m-1}\) by packing and disjoint shells, assuming the equations up to that radius. On this ball every such presentation, measured in **any** norm (NC6), satisfies
\[
     \log(s_1/s_r)\ge cR^3,\qquad
     \|L\|_{\rm HS}^2/\|L\|^2\le C R^{m-1} .
\]
For a fixed temporal modulus and any \(0<\eta<1\), one common spatial subspace of dimension at most \(\eta R^m\) therefore approximates every evaluated vector in §3 with relative error at most \(\exp(-c_\eta R^3)\) for large \(R\). This last statement follows directly from NC2 and includes simultaneous changes of all Laurent coefficients allowed by the equations. In general if critical-size rank \(r\gtrsim R^m\) can be achieved with \(\log(s_1/s_r)\le f(R)\) on every surrounding ball, (NC5) forces
\[
             |B_{2R+1}|\gtrsim
                     R^{m+1}/(1+f(R)^{1/3})
\]
by summing the disjoint inner shells. In particular subcubic logarithmic conditioning is impossible at \(n=m\).

For the localized comparisons, FD or FC produces polynomial lists in the pointed setting over the complex ultrapower. Each fixed finite nonzero list with its scalar equations, finite supports and positive reversing masses is represented by ordinary such lists on ultrafilter-large sets of indices. All the finite estimates above have constants independent of the coefficients, mass ratios and support radii. Consequently they apply there by finite transfer, for example as bounds by the ordinary numbers \(\exp(-c_\eta R^3)\) for each fixed integer \(R\). This does not require taking standard parts of nonzero polynomial coefficients.

## 5. Where the mass of a broad Laurent polynomial can actually be

There is a different obstruction directly on the individual coefficients, using positivity, reversibility and the bound on the phase labels. It does not require (NC3). It resolves the central variables more sharply for presentations of controlled radius, including the linear-radius charts at dimension \(m\).

Write \(Q(\nu)=a_\nu\), \(D_Q\) for its polarization, and
\[
 a_y=\sum_{b,v,w} c_y(b,v,w)\,U^b X^w T_v,\qquad
 E(A)=\sum_{y\in A}\pi_y\sum_{b,v,w}\|c_y(b,v,w)\|^2 .
\]
The coefficients may be vectors, in any one fixed Hilbert norm on the component index. All monomials are orthogonal for this section. Equations (NC1) are assumed for all signed basis letters. Let \(G\ge1\) bound all \(|g_\nu|\). For an arbitrary set of sites \(A\), write \(A_j\) for the \(j\)-step neighborhood. Assume the rows exist on \(A_R\) and the equations hold on \(A_{R-1}\). The following exact estimate holds for each \(1\le k\le R\):
\[
 \sum_{y\in A}\pi_y\sum_{b,v,w}
   \exp\!\left(4k|D_Q(\nu,w)|
                   -2 a_\nu \big(b k^2+\sum_{j=1}^k j^2\big)\right)
                        \|c_y(b,v,w)\|^2
                    \le 2G^{2k} E(A_k).                      \tag{NC12}
\]
In fact, at the \(j\)-th repeated application of \(T_\nu U\), before the step the time is \(b+j-1\) and the central coordinate is \(w+((j-1)b+j(j-1)/2)\nu\). The log scalar of that step equals
\[
       -2D_Q(\nu,w)-a_\nu\big((2j-1)b+j^2\big).
\]
Sum these terms. Distinct initial labels remain distinct, so squaring the coefficient norm adds their contributions exactly. On the physical side the \(k\)-step calculation is \((P M_{g_\nu})^k\) on the site index, restricted to \(A\) after extending the data on \(A_k\) by zero. Stochasticity and stationarity imply contraction of \(P\) in the weighted Hilbert norm by Jensen's inequality. The physical norm is thus at most \(G^k E(A_k)^{1/2}\). Adding the estimates for the two signs proves (NC12). There are no absolute-value estimates on a sum of signed paths at the Laurent endpoint, since the repeated monomial action is injective on the labels.

**Theorem NC3.** Suppose the chart lies in a group ball of radius \(O(R)\) about the identity, so
\[
                 |b|,\|v\|_\infty\le C_0 R,\qquad
                            \|w\|_\infty\le C_0 R^2 .
\]
There are fixed \(c,C>0\) such that for every \(CR\le M\le C_0R^2\),
\[
       \sum_{y\in A}\pi_y
                 \sum_{\|w\|_\infty\ge M}\|c_y(b,v,w)\|^2
                       \le C e^{-c M^2/R} E(A_R).              \tag{NC13}
\]
Here the inner sum runs over all \(b,v\) as well. For \(M\) beyond the displayed upper range the left side is zero. In particular, for every fixed \(\epsilon>0\), the portion with \(\|w\|_\infty\ge\epsilon R^2\) has squared mass at most \(C\exp(-c_\epsilon R^3)E(A_R)\) for large \(R\). The same bound applies to the portion with \(b\le-\epsilon R\).

Indeed \(\max_i|D_Q(e_i,w)|\ge c_Q\|w\|_\infty\) by invertibility of the cometric. On each of these \(d\) possible maximizing groups choose \(k=\lfloor c_1 M/R\rfloor\), with \(c_1>0\) sufficiently small in terms of \(C_0,Q\). Increasing \(C\) in the threshold ensures \(c_1M/(2R)\le k\le R\). In (NC12) the costs \(O(R k^2+k^3)+2k\log G\) are then at most \(2c_Q kM\) for large \(R\). The remaining gain is at least \(2c_Q k M\). This proves (NC13) by summation. For \(b\le-\epsilon R\), choose \(k=\lfloor c_\epsilon' R\rfloor\) small enough that \(\sum_{j=1}^k j^2\le \epsilon R k^2/2\). Discard the favorable absolute central term to get the last assertion.

For a scalar chart let \(L_A\) be (NC2) restricted to inputs in \(A\). In the ordinary coefficient norm it consequently has, for every \(t\ge1\), a rank
\[
                O\!\left(R^{d+1}(R+\sqrt{Rt})^d\right)         \tag{NC14}
\]
approximation in Hilbert–Schmidt norm with error at most \(e^{-t}\|L_{A_R}\|_{\rm HS}\). Truncate at \(M=C'(R+\sqrt{Rt})\) for a sufficiently large \(C'\) and count the remaining monomials. For a stack of \(k_0\) scalar charts multiply the rank bound by \(k_0\). In particular on the four-torus with boundedly many charts, for \(t=R\) and \(t=R^2\) respectively the ranks in (NC14) are \(O(R^9)\) and \(O(R^{11})\), even though the exact rank on a radius-\(R\) inner ball with a nonzero center is at least \(cR^{13}\).

This estimate tests every chart with the indicated radius bound, regardless of its number of coefficients. Such a chart exists on the critical pointed balls by FC or FD. The location of the group ball in (NC13) matters since a right monomial change alters the coefficient norm. A translated ball can first be recentered by a common right monomial and the estimate applied in the new norm. All coefficients, not just those with selected support, enter (NC12).

There is also a support-independent consequence for each fixed angular tilt. Choose an arbitrary vector \(\zeta\in\mathbb R^d\) and replace the coefficient norm by weighting \(c_y(b,v,w)\) by \(e^{2D_Q(\zeta,v)}\). Then the same calculation gives (NC12) with \(|D_Q(\nu,w)|\) replaced by \(|D_Q(\nu,w-\zeta)|\), and with the tilted coefficient masses on both sides. Indeed a repeated letter changes \(v\) by \(k\nu\). In (NC13) one can therefore center the central window at **any** \(\zeta\) while using this tilt, with the same constants for \(CR\le M\le C_0R^2\). No upper bound on \(\|w-\zeta\|\) is used in that range. These tests can be made after the presentation is chosen.

## 6. Remaining limitation

The estimates separate two features forced on critical charts. The exact support must spread in each central direction by [FS](focus_torus_lower_central.md), whereas its weighted mass away from the central region is extremely small relative to the larger ball by (NC13). Equation (NC5) controls all nonzero singular directions simultaneously. Neither estimate bounds the condition numbers from above, and (NC13) uses the outer mass, which can be much larger than the mass on the inner ball. Positivity and the phase bound thus force restrictions even with completely broad support, but the Laurent coordinate maps need not be isometries. The unrestricted Euclidean minimum on the four-torus is not settled by these results.
