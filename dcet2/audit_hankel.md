# Audit of the energy-row Hankel obstruction

This review checks the finite-energy step, the noncommutative determinant, the symbol calculation and the angular-torus conclusion of [the record theorem](duality_record.md). Section 4 gives an alternative proof of the almost-everywhere conclusion by bounding the rank of a block operator directly. The subsequent dynamical argument about \(q(F)=d\) is outside this review.

## 1. What the projected rows must supply

Use a closed \(d\)-manifold, the positive Laplacian \(L\) on functions, and a smooth multiplier \(M_f\), allowing complexification. Denote the spectral projection at \(\lambda\) by \(E_\lambda\). The exact input needed for the determinant argument is a Parseval frame \(u_{x,\lambda}\) in each eigenspace and a fixed \(K\) such that
\[
              \#\{\mu:E_\mu M_f u_{x,\lambda}\ne0\}\le K
                   \qquad\text{for every }x,\lambda.              \tag{AH1}
\]
Zero frame vectors can be discarded. Neither eigenspace simplicity nor a lower bound on the norm of a frame element is needed. For an isometry \(J\) of the entire continuum space into the atomic space, take \(u_{x,\lambda}=E_\lambda J^*e_x\) with \(e_x\) an orthonormal site coordinate in counting normalization. Then \(\sum_x|\langle u_{x,\lambda},v\rangle|^2=\|v\|^2\) on that eigenspace. The same argument applies on a reducing subspace if it contains every vector to be tested. The phase-space conclusion on the entire cotangent bundle uses the full eigenspaces.

Here is the passage from rowwise finite-energy support to (AH1) when the available identities are propagated multiplications and one unweighted step. Suppose \(h_x=J^*e_x\) has at most \(B\) distinct energies, uniformly in \(x\). Fix one heat \(K_t\). Since the numbers \(e^{-t\lambda}\) on the support are positive and distinct, interpolation gives \(E_\lambda h_x=p_{x,\lambda}(K_t)h_x\) with \(\deg p_{x,\lambda}\le B\) and \(p_{x,\lambda}(0)=0\). Thus only the observed forward expressions \(M_f K_t^j h_x\) with \(1\le j\le B\) enter. Their support is in the span of rows at graph distance \(O(B)\) from the site, by the adjoint propagation equations with the conjugate observed character. The union of those rows' energy sets has bounded size by bounded degree. The coefficients of the interpolation can be arbitrarily large. No estimate on them enters (AH1). Row counts here concern distinct energies, even in highly multiple eigenspaces.

## 2. The ordered operator determinant

Write \(T_0=M_f\) and \(T_{j+1}=[L,T_j]\). For \(u=u_{x,\lambda}\) one has the exact formula
\[
         T_j u=(L-\lambda)^j M_f u
                =\sum_\mu (\mu-\lambda)^j E_\mu M_f u .
\]
Each sum is finite by (AH1). Take \(h=(1+\lambda)^{-1/2}\). The polynomial vanishing on the at most \(K\) nodes \(h(\mu-\lambda)\) can be of degree less than \(K\), padded by zero higher coefficients. Normalize its coefficient vector \(c_0,\ldots,c_K\) by \(\max |c_j|=1\). Thus for every \(r\ge0\)
\[
                         \sum_{j=0}^K c_j h^{r+j} T_{r+j}u=0.       \tag{AH2}
\]
The coefficients are common to all rows of the Hankel matrix at this **one** input vector. They need not be common to distinct frame elements.

For arbitrary nonnegative integers \(r_0,\ldots,r_K\), define the differential operator
\[
 Z=\sum_{\pi\in S_{K+1}}\operatorname{sgn}(\pi)
       T_{r_0+\pi(0)}\cdots T_{r_K+\pi(K)},\qquad
                        m=\sum_{i=0}^K (r_i+i).
\]
The product order is fixed by the row index. Every summand has order at most \(m\), as \(T_j\) has order at most \(j\). Exchanging adjacent factors of orders at most \(a,b\) costs a commutator of order at most \(a+b-1\), since these are scalar differential operators. Terms with \(a=b=0\) commute. After scaling each factor \(T_j\) by \(h^j\), the product of all scale factors remains \(h^m\), and the error of each exchange applied to \(u\) is bounded by \(C h\|u\|\). This follows from the spectral Sobolev estimate for eigenvectors and the order drop of one.

Choose \(j_*\) with \(|c_{j_*}|=1\). In each summand move the factor belonging to column \(j_*\) to the far right. Apply (AH2) there and **restore its original position after replacement**, still using the rescaled factors. Each replacement column \(l\ne j_*\) changes the total nominal order to \(m+l-j_*\) and the total scale to \(h^{m+l-j_*}\). They still match, so reversing the exchanges costs \(O(h)\|u\|\), uniformly in \(x,\lambda\). After restoration each replacement sum has two identical columns, hence cancels exactly by interchanging their column indices in the permutation. This last cancellation uses identical *ordered* products and requires no determinant identities for noncommuting entries. Consequently
\[
             \|Z u_{x,\lambda}\|\le C(1+\lambda)^{(m-1)/2}
                                                 \|u_{x,\lambda}\|.
\]
The zero-order degeneracy can instead be handled by \(f=0\) if (AH1) holds with \(K=0\). Take \(K\ge1\) otherwise.

Parseval, first within a single finite eigenspace, gives
\[
     \|Z E_\lambda\|_{\mathrm{HS}}^2
       =\sum_x\|Z u_{x,\lambda}\|^2
       \le C(1+\lambda)^{m-1}\dim E_\lambda .
\]
There is no summation of unweighted errors over infinitely many sites. With
\(\Pi_\hbar=\mathbf1_{[0,E\hbar^{-2}]}(L)\) and any fixed \(E>0\), the ordinary Weyl upper bound now yields
\[
            \|\hbar^m Z\Pi_\hbar\|_{\mathrm{HS}}^2
                                     =O(\hbar^{2-d}).              \tag{AH3}
\]
The parameter \(\hbar\) is a high-frequency test on the given manifold. It has no effect on the microscopic separation.

Equivalently, the draft's order of operations is valid. Replace the column by its whole coefficient combination **first**. Multilinearity at fixed row order discards all duplicate-column terms at that point. Move the new column to the right in the expansion of each surviving permutation. The recurrence kills it on \(u\), and the same scaled commutator bound controls the errors. In this version there is no need to restore the original order afterwards.

## 3. Principal symbols and the Bessel test

Using the convention \(\partial_j\mapsto\xi_j\) of DR, write \(p(x,\xi)=g^{ab}(x)\xi_a\xi_b\) and \(X=H_{p/2}\), with \(H_p A=p_\xi A_x-p_x A_\xi\). The symbol of \(L\) is \(-p\). In \([L,T_j]\) the two terms of order \(j+2\) and the products involving one subprincipal coefficient cancel. The terms of order \(j+1\) come from one derivative falling on the other leading coefficient. Thus the homogeneous degree-\(j\) symbol of \(T_j\) is
\[
                             (-2)^j X^j f.
\]
In the convention \(-\mathrm i\partial_j\mapsto\xi_j\) it is \(\mathrm i^{-j}H_p^j f\). The difference is just the row and column factors in the Hankel matrix. The latter convention gives the degree-\(m\) term on oscillatory exponentials. In either convention its nonvanishing is the same. The projection of the \(p/2\) flow is the geodesic with initial velocity \(g^{-1}\xi\).

The fixed-cutoff plane waves in DR are a valid Bessel test even though they are not eigenfunctions. If \(w(x)\,dx\) is normalized volume on the chosen coordinate patch and
\[
          u_k=(2\pi)^{-d/2}w^{-1/2}\chi(x)e^{\mathrm i k\cdot x},
\]
Fourier Parseval on \((-\pi,\pi)^d\) after extension by zero gives
\[
                 \sum_k |\langle v,u_k\rangle|^2
                                      \le\|\chi\|_\infty^2\|v\|^2 .
\]
For \(k/R\) in the fixed frequency box where the symbol is bounded below on \(\operatorname{supp}\chi\), the difference between applying \(Z\) and its principal oscillatory term has norm \(O(R^{m-1})\). The top term has norm at least \(cR^m\). For \(P_R=\mathbf1_{[0,A R^2]}(L)\), the elliptic norm bound gives
\[
 \|Z(I-P_R)u_k\|
 \le C (A R^2)^{-1}\|(1+L)^{m/2+1}u_k\|
 \le C' A^{-1} R^m .
\]
The last estimate follows by differentiation for even \(m\), the case \(r_i=i\) used in DR. For arbitrary row sets one can use any integer \(s>m/2\) and the factor \((A R^2)^{m/2-s}\) before \(\|(1+L)^s u_k\|\). An \(L^2\)-only bound on the discarded input would not suffice. Choosing \(A\) large and fixed, then sending \(R\to\infty\), gives
\[
 cR^{d+2m}\le \sum_{k\in RB}\|ZP_R u_k\|^2
              \le \|\chi\|_\infty^2\|ZP_R\|_{\mathrm{HS}}^2
              =O_A(R^{d+2m-2})
\]
if the top symbol is nonzero anywhere. This contradiction proves its vanishing everywhere. It also proves vanishing of every minor with arbitrary rows and the first \(K+1\) columns if one uses the extension in Section 2. In that stronger variant the first \(K+1\) scalar columns are dependent at each phase point, and the successive derivatives obey a numerical recurrence there.

The consecutive determinant in DR suffices by itself because it vanishes **at all times of every geodesic**. For a nonzero \(a=f\circ\gamma\), take the largest leading block of size \(k\) invertible somewhere. On a component where it is invertible, solve for \(c_j\) in \(a^{(i+k)}=\sum_{j<k}c_j a^{(i+j)}\) for \(0\le i<k\). The \(i=k\) equation follows by the next determinant. Differentiation and subtraction of the shifted equations gives the same invertible matrix on \(c'_j\) with zero right side. The Wronskian \(W_k\) now satisfies \(W_k'=c_{k-1}W_k\). Its nonvanishing component has no finite endpoint, so one constant-coefficient equation holds on the entire real line. This avoids a false inference of linear dependence for arbitrary smooth functions from a vanishing Wronskian. Compactness and completeness give boundedness in both time directions. A maximal real exponent of positive sign, or a nonconstant polynomial multiplying a purely imaginary exponent, would after normalization give a nonzero trigonometric sum tending to zero at one end. Its mean squared modulus tends to the positive sum of squared amplitudes, a contradiction. Considering the other end excludes negative real exponents. This proves (DR1).

## 4. Independent block-rank proof of the almost-everywhere conclusion

A second argument needs only spanning families satisfying (AH1), without a Parseval assumption. It yields finite symbol Hankel rank almost everywhere, sufficient for the angular-torus obstruction by the jet argument in Section 5. It does not replace the stronger all-geodesic conclusion of DR.

At fixed \(N\), use the \(-\mathrm i\partial\) convention and put
\[
 A_N=(\mathrm i^{-(j+l)} H_p^{j+l} f)_{0\le j,l\le N},\qquad
 \mathscr T_{N,\hbar}=(\hbar^{j+l}T_{j+l})_{0\le j,l\le N}.
\]
Select any basis of each eigenspace among its spanning family. For a basis vector \(u\) of energy \(\lambda\), the outputs of the \(N+1\) different input columns associated with \(u\) lie in the span of the at most \(K\) vectors
\[
             \left((\hbar(\mu-\lambda))^j E_\mu M_f u\right)_{j=0}^N .
\]
No orthogonality or conditioning of the selected basis is required. Thus
\[
          \operatorname{rank}(\mathscr T_{N,\hbar}\Pi_\hbar^{\oplus(N+1)})
                              \le K\,\operatorname{rank}\Pi_\hbar
                              \le C_E K\hbar^{-d}                \tag{AH4}
\]
independently of \(N\).

For a local lower bound fix a closed rectangular phase box \(U\times V\) on which \(\sup p<E\). Take disjoint cubes of side \(b=\sqrt\hbar\) in \(U\), on a regular mesh with lower corners \(x_\nu\). Choose \(a\in C_c^\infty((0,1)^d)\) of Euclidean \(L^2\) norm one. For \(\xi_k=2\pi b k\) in \(V\), \(k\in\mathbb Z^d\), use
\[
 u_{\nu k}(x)=w(x)^{-1/2} b^{-d/2}
      a((x-x_\nu)/b)\exp\big(\mathrm i \xi_k\cdot(x-x_\nu)/\hbar\big).
\]
These are unit vectors with Bessel bound \(\|a\|_\infty^2\) by Fourier Parseval in the rescaled unit cube and disjoint spatial support. At each packet center take the left singular vectors of the numerical \(A_N\) for singular values greater than \(\eta>0\). Use the scalar packet times each such vector. This larger family still has Bessel bound \(\|a\|_\infty^2\), without any factor \(N+1\). First sum over the orthonormal singular vectors at a given center by the finite-dimensional Bessel inequality, then apply the scalar bound to each coordinate of the test vector.

For fixed \(N\), the error in replacing each scaled operator on a packet by its symbol at the center is \(O_N(b)\) uniformly on the box. A derivative on the amplitude in \(\hbar D_x\) costs \(O(\hbar/b)=O(b)\), and variation of the top coefficients costs \(O(b)\). For every fixed integer \(s\ge0\), expanding the following operator in just this way gives
\[
 \big\|(1+\hbar^2 L)^s (\hbar^2 L-p(x_\nu,\xi_k))u_{\nu k}\big\|=O_s(b),
\]
since its leading semiclassical polynomial vanishes at the center. The spectral theorem and \(E-\sup p>0\) bound \(\|(1+\hbar^2L)^s(I-\Pi_\hbar)u_{\nu k}\|\) by \(O_s(b)\). A fixed differential operator of order \(j\), multiplied by \(\hbar^j\), maps this norm into \(L^2\) uniformly in \(\hbar\le1\) when \(2s\ge j\), by the ordinary elliptic Sobolev bound. Consequently the \(O_N(b)\) packet approximation holds after spectral projection of the input.

Each left-singular packet is therefore within \(O_N(b/\eta)\) of the range in (AH4), by using the right singular packet divided by its singular value as input. Orthogonal projection onto that range retains squared norm at least \(1-O_N(b^2/\eta^2)\) of each selected packet. The sum of squared norms is at most \(\|a\|_\infty^2\) times the rank in (AH4). The packet count times \(\hbar^d\) gives in the lower limit at least the integral of the singular-value counts divided by \((2\pi)^d\), using the mesh sizes and openness of the strict inequalities. One can approximate the indicators of the open conditions from below by compactly supported continuous functions. Let \(\hbar\to0\) first and then \(\eta\downarrow0\). Monotone convergence gives
\[
       \int_{U\times V}\operatorname{rank} A_N(x,\xi)\,dx\,d\xi
                                       \le C'_E K
\]
with a constant independent of \(N\). Increasing \(N\) proves finite rank almost everywhere on each such box, and a countable exhaustion suffices. This order of limits avoids any lower bound on the nonzero symbol singular values uniform in \(N\).

## 5. Torus classification and independent jet check

If every \(\cos\theta_j,\sin\theta_j\) belongs to the observed band, each character \(f=e^{\mathrm i\theta_j}\) is covered by complex linear combination in DR. After combining equal frequencies, a finite trigonometric sum of modulus one can have only one nonzero term. Otherwise the extreme frequency difference has a unique nonzero contribution in its squared modulus. Thus every lifted \(\theta_j\) is affine along each geodesic. Equivalently \(\operatorname{Hess}\theta_j(v,v)=0\) for every initial velocity \(v\). Polarization gives every Hessian entry, which in the angular chart is \(-\Gamma^j_{ab}\). Metric compatibility now gives all first derivatives of the metric equal to zero in these coordinates. The conclusion is constancy in the specified angular coordinates, stronger than flatness after an arbitrary smooth reparametrization.

As an independent check, the almost-everywhere conclusion from Section 4 also suffices for this application. At each phase point of finite rank the scalar derivative sequence \(a_j\) of \(f\circ\gamma\) has a constant linear recurrence. Indeed the first dependent column of its infinite Hankel matrix is a combination of its predecessors. A companion matrix \(C\) then gives a scalar entire function \(F(z)=\ell e^{z C}v_0\) matching the infinite jet, with \(|F(z)|\le C_1 e^{C_2|z|}\). There is no analyticity assumption on the geodesic or the original function. The modulus-one jet identity gives \(F(z)\overline{F(\overline z)}=1\) by Taylor expansion of this entire product. Hence \(F\) is nowhere zero and \(F^{-1}\) has the same bound. Its entire logarithm \(g\) satisfies \(|\Re g(z)|\le C(1+|z|)\). The second coefficient of \(g\) about any center is zero, by taking the second Fourier coefficient of \(\Re g\) on a circle about that center, dividing by the square of the radius and sending the radius to infinity. Thus \(F\) is one exponential and \(a_0 a_2-a_1^2=0\). For the angular character this is precisely \(\mathrm i f^2\operatorname{Hess}\theta_j(\dot\gamma,\dot\gamma)=0\). Continuity extends the conclusion from almost every phase point to every one. This argument uses only the jet, without claiming that an arbitrary smooth function agrees with an entire function sharing that jet.

For the lower dimension at a full-rank chart, one also needs the rooted obstruction, not just the word count. Each evaluation row has unit coefficient one. Positive interpolation therefore puts the unit in the local row span at every center. Multiplication by a chosen coordinate costs a bounded further radius. The degree-\(r\) monomials in \(d\) independent observed coordinates thus give a **common** space of dimension \(\binom{r+d}{d}\) in the \(O(r)\)-ball at every center. This is precisely the common-space hypothesis in [S4](lead_spectral.md), including its last observation about dropping the multiplicity and detection assumptions. The summability conclusion fails at \(n=d\), and packing excludes \(n<d\).

The converse for a constant angular metric follows from [D](../dimensions_20261227/duality_max.md), which provides dimension \(d+1\) at prescribed spacing for the entire chosen compact positive interval with one bounded jump cap, including the exact full cutoffs. The infinite-time necessity requires infinitely many distinct listed times with a common jump bound. For a prescribed finite list of rational rank \(r\) the necessity applies only to candidates \(n<r\). In particular an infinite minimum in the high-rank sense does not by itself give an impossibility theorem at every dimension for a short fixed list.

For the four-dimensional shear examples in DR, the fourth row of the cometric is constant and its determinant is \(1-\rho^2\). This gives normalized Haar volume and the displayed divergence-free Laplacian. Its mixed derivative terms vanish on individual angular characters, and the remaining spectral block has Rayleigh bound \(2(1-\rho)>1\), so the band really is the entire nine-dimensional cutoff. For \(\rho>0\), nonconstant \(C,S\) violate constancy of the angular metric. When \(\rho=0\) the metric is constant regardless of their parametrization. The high-rank classification thus makes the distinction at a common cutoff without any test involving an additional microscopic multiplication law.

The ordered determinant, Bessel estimate and classification above pass the audit. The two auxiliary arguments in Sections 4 and 5 are independent checks. The proof of \(q(F)\le d\) from the geodesic conclusion and the general frequency-parameter dynamics are separate from the scope of this note.

## 6. Quantitative extension for smooth angular tori

The block-rank argument gives an independent obstruction in finite spectral windows. No analyticity, comparison map, or choice of preferred eigenbasis is required for this assertion.

**Theorem AH.** Let \(g\) be any smooth metric on an angular \(d\)-torus, and set
\[
 \rho_g=\frac{\operatorname{Vol}_g\{x:\ \partial_k g_{ij}(x)\ne0
                            \text{ for some }i,j,k\}}
                      {\operatorname{Vol}_g(M)} .
\]
Use the angular letters \(f_j=e^{\mathrm i\theta_j}\), \(1\le j\le d\), and fix \(0\le A<B<\infty\). For \(I_R=[A R^2,B R^2]\) let \(\mathcal B_R\) be the union of arbitrary linear bases of the eigenspaces in \(I_R\). The bases need not be orthogonal. For \(u\in\mathcal B_R\) put
\[
 s_R(u)=\#\left\{\mu\in I_R:\ E_\mu M_{f_j}u\ne0
                          \text{ for at least one }j\right\}.
\]
Then for every fixed positive integer \(K\),
\[
 \boxed{\displaystyle
  \liminf_{R\to\infty}\ \inf_{\mathcal B_R}
     \frac{\#\{u\in\mathcal B_R:s_R(u)>K\}}{|\mathcal B_R|}
                        \ \ge\ \rho_g .}                         \tag{AH5}
\]
The same lower bound holds if the list of angular letters is replaced by all their real and imaginary parts, or any spanning list containing them in its complex span. For one specified character \(e^{\mathrm i\theta_j}\) the corresponding right side is the volume fraction where \(\operatorname{Hess}\theta_j\ne0\). The angle Hessians are defined by local lifts, independently of adding multiples of \(2\pi\).

In particular \(\rho_g>0\) for a nonconstant metric. For a nonconstant metric analytic in these angle coordinates, \(\rho_g=1\), so the proportion tends to one for every fixed \(K\). Indeed a nonzero real analytic entry derivative has a null zero set, as also follows from the density-point argument below. For the trigonometric shear \(C(t)=\cos t,\ S(t)=\sin t\) with nonzero shear parameter the metric derivative is nonzero everywhere. Both the input and the counted output frequencies in (AH5) are in the same shell. The onset can depend on \(K,A,B\).

### 6.1. Full symbol rank off the zero-Hessian region

For a single character \(f=e^{\mathrm i\theta}\) consider the numerical \(m\times m\) Hankel matrix of geodesic derivatives, indexed from zero. On the open phase region
\[
              \operatorname{Hess}\theta(g^{-1}\xi,g^{-1}\xi)\ne0
\]
its determinant is nonzero almost everywhere, for **every fixed** \(m\ge1\).

Suppose otherwise. At a density point of its zero set in that region all derivatives of the smooth determinant vanish. Indeed a first nonzero homogeneous Taylor part would give a truncated open cone of fixed positive relative volume on which the function never vanishes near the point. In particular every derivative of the determinant along the geodesic flow is zero at that phase point. Write \(F(t)\) for the formal Taylor series of \(f\circ\gamma\) there. The Wronskian of \(F,F',\ldots,F^{(m-1)}\) vanishes in \(\mathbb C[[t]]\).

In this formal series ring, a zero Wronskian implies linear dependence over \(\mathbb C\). Otherwise by constant invertible column operations one obtains series of distinct increasing initial orders \(n_1,\ldots,n_m\), by successively eliminating the lowest coefficient on the remaining span. The Wronskian coefficient at degree \(\sum n_i-m(m-1)/2\) is the product of the leading coefficients times the Vandermonde determinant of the \(n_i\), since the falling factorials of orders \(0,\ldots,m-1\) are monic polynomials of those degrees. This coefficient is nonzero. The resulting dependence gives a constant-coefficient differential equation for \(F\) as a formal series. Since \(F(0)\ne0\), it has a nonzero highest derivative of positive order in this relation or the relation is impossible already at order zero. The companion-matrix argument of Section 5 makes the jet that of a single exponential by the modulus identity. It forces \(\operatorname{Hess}\theta(\dot\gamma,\dot\gamma)=0\), a contradiction.

Stack the \(m\times m\) matrix symbols for all \(d\) characters **vertically**, keeping the common \(m\) input columns. This stacked symbol has rank \(m\) almost everywhere in the phase shell above the set defining \(\rho_g\). Indeed a nonzero angle Hessian at a point evaluates nontrivially on almost every direction there, by the zero-set bound for a nonzero quadratic polynomial. Fubini and the preceding argument apply to each of finitely many characters. Vanishing of all angle Hessians at a point is equivalent to vanishing of all the Christoffel symbols and, by metric compatibility and the Christoffel formula, to vanishing of every \(\partial_k g_{ij}\) at that point.

### 6.2. Rank count with the sharp volume factor

With \(\hbar=R^{-1}\) use the same vertical stacking of the operators of Section 4 with \(N=m-1\). Project every input and output channel onto \(I_R\). Denote the resulting matrix by \(Z_{m,R}\). For a basis vector \(u\) at energy \(\lambda\), the \(m\) corresponding input columns have outputs lying in the span of the vectors
\[
        \big((\hbar(\mu-\lambda))^a E_\mu M_{f_j}u\big)_{
                                    1\le j\le d,\ 0\le a<m}
                                      \quad(\mu\text{ counted in }s_R(u)).
\]
Thus uniformly in the bases,
\[
                \operatorname{rank} Z_{m,R}
                           \le \sum_{u\in\mathcal B_R}\min(m,s_R(u)).
                                                                 \tag{AH6}
\]

For the opposite estimate apply Section 4 in the angular coordinate cube, omitting its boundary of measure zero. On compact boxes inside \(A<p<B\) the projection estimate holds for the complement of \(I_R\) by the positive gap to both shell boundaries. It holds also for the output projection, since the approximate output is a constant channel vector times the same scalar packet. In the vector-valued Bessel estimate now use orthonormal left singular vectors in \(\mathbb C^{dm}\). The bound remains exactly \(\|a\|_\infty^2\) for the unit-norm bump \(a\). For a finite union of boxes use a common spatial and frequency mesh, taking each pair of indices just once. The same bound holds on any subfamily.

After the spectral and singular-value limits at each fixed \(m\), exhaust the phase shell by finite unions of such boxes. Take unit-norm smooth interior bumps in \((0,1)^d\) approaching the constant one with suprema tending to one, by normalizing cutoffs equal to one off shrinking boundary strips. The errors depending on the bump were removed in the limit \(R\to\infty\) for each fixed bump. The packet cell volume is \((2\pi)^d R^{-d}\). This proves
\[
 \liminf_{R\to\infty} R^{-d}\operatorname{rank} Z_{m,R}
   \ \ge\ (2\pi)^{-d}m\!
       \int_{\substack{A<p(x,\xi)<B\\x\ \mathrm{in\ the\ varying\ region}}}
                                                 dx\,d\xi .
\]
The fiber volume of the annulus at \(x\) equals
\(\omega_d(B^{d/2}-A^{d/2})\sqrt{\det g(x)}\), with \(\omega_d\) the Euclidean unit ball volume. The ordinary shell Weyl asymptotic gives the corresponding integral over the entire base as the leading coefficient of \( |\mathcal B_R|\), with the same \((2\pi)^{-d}\) factor. Inclusion of the endpoints does not change it, by squeezing with slightly larger and smaller shells. Consequently
\[
       \liminf_{R\to\infty}
         \frac{\operatorname{rank}Z_{m,R}}{m|\mathcal B_R|}
                                                    \ge\rho_g .
\]
For every \(m>K\), (AH6) bounds this rank ratio from above by \(K/m\) plus the fraction on the left of (AH5). The rank is independent of the chosen bases. Taking the infimum over bases, then the lower limit in \(R\) and finally \(m\to\infty\), proves (AH5). \(\square\)

A uniform frame support bound for the angular letters would allow a basis chosen from those common projected rows at every eigenvalue, giving \(s_R(u)\) bounded by the sum of the finitely many letter bounds. Formula (AH5) therefore supplies an independent proof of the necessity in the torus classification. It additionally quantifies how spectral sparsity fails in every eigenbasis. No choice of frequency resolution inside a repeated eigenspace is fixed in advance.
